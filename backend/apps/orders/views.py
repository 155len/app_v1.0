from django.utils import timezone

from rest_framework import generics, permissions, status,views
from rest_framework.response import Response
from django.db.models import Q
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderCreateSerializer

class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderCreateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        
        return Response({
            'message': '订单创建成功',
            'order': OrderSerializer(order).data
        }, status=status.HTTP_201_CREATED)

class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        # 显示自己和伴侣的订单
        if user.partner:
            return Order.objects.filter(
                Q(user=user) | Q(user=user.partner)
            ).select_related('user').prefetch_related('items')
        return Order.objects.filter(user=user).select_related('user').prefetch_related('items')

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.partner:
            return Order.objects.filter(
                Q(user=user) | Q(user=user.partner)
            )
        return Order.objects.filter(user=user)

class OrderCompleteView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def put(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
            if order.user != request.user and order.user != request.user.partner:
                return Response({'error': '无权操作'}, status=status.HTTP_403_FORBIDDEN)
            
            if order.status == 'completed':
                return Response({'error': '订单已完成'}, status=status.HTTP_400_BAD_REQUEST)
            
            order.status = 'completed'
            order.complete_time = timezone.now()
            order.save()
            
            return Response({
                'message': '订单已完成',
                'order': OrderSerializer(order).data
            })
        except Order.DoesNotExist:
            return Response({'error': '订单不存在'}, status=status.HTTP_404_NOT_FOUND)
