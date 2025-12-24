from rest_framework import serializers
from .models import Cart
from apps.dishes.serializers import DishSerializer


class CartSerializer(serializers.ModelSerializer):
    dish_info = DishSerializer(source='dish', read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'dish', 'dish_info', 'quantity', 'note', 'add_time', 'total_price']
        read_only_fields = ['id', 'user', 'add_time']

    def get_total_price(self, obj):
        return obj.dish.price * obj.quantity


class CartAddSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ['dish', 'quantity', 'note']

    def validate(self, data):
        user = self.context['request'].user
        dish = data['dish']

        if Cart.objects.filter(user=user, dish=dish).exists():
            raise serializers.ValidationError('该商品已在购物车中')

        return data