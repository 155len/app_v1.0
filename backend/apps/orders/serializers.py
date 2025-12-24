from rest_framework import serializers
from .models import Order, OrderItem
from apps.dishes.serializers import DishSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    dish_info = DishSerializer(source='dish', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'dish', 'dish_info', 'quantity', 'price', 'note']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    status_text = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'order_no', 'user', 'partner', 'total_amount', 'status', 
                 'status_text', 'create_time', 'complete_time', 'items']
        read_only_fields = ['id', 'order_no', 'user', 'partner', 'total_amount', 
                           'create_time', 'complete_time']

class OrderCreateSerializer(serializers.Serializer):
    cart_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        help_text="购物车ID列表"
    )
    
    def validate_cart_ids(self, value):
        from apps.cart.models import Cart
        user = self.context['request'].user
        
        carts = Cart.objects.filter(id__in=value, user=user)
        if not carts.exists():
            raise serializers.ValidationError('购物车为空或数据错误')
        
        return value
    
    def create(self, validated_data):
        from apps.cart.models import Cart
        from django.db import transaction
        import uuid
        
        user = self.context['request'].user
        cart_ids = validated_data['cart_ids']
        
        with transaction.atomic():
            carts = Cart.objects.filter(id__in=cart_ids, user=user)
            
            # 计算总金额
            total_amount = sum(cart.dish.price * cart.quantity for cart in carts)
            
            # 创建订单
            order = Order.objects.create(
                order_no=uuid.uuid4().hex[:16],
                user=user,
                partner=user.partner,
                total_amount=total_amount,
                status='pending'
            )
            
            # 创建订单明细
            order_items = []
            for cart in carts:
                order_items.append(OrderItem(
                    order=order,
                    dish=cart.dish,
                    quantity=cart.quantity,
                    price=cart.dish.price,
                    note=cart.note
                ))
            
            OrderItem.objects.bulk_create(order_items)
            
            # 清空购物车
            carts.delete()
            
            return order
