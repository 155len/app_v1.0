from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from django.db.models.functions import Coalesce
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Cart
from .serializers import CartSerializer, CartAddSerializer


class CartListView(generics.ListAPIView):
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user).select_related('dish')

    def get(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        # ✅ 修复：正确计算总价
        total_data = queryset.aggregate(
            total_price=Coalesce(
                Sum(
                    ExpressionWrapper(
                        F('dish__price') * F('quantity'),
                        output_field=DecimalField()
                    )
                ),
                0,
                output_field=DecimalField()
            )
        )

        return Response({
            'items': serializer.data,
            'total_count': queryset.count(),
            'total_price': total_data['total_price']
        })


class CartAddView(generics.CreateAPIView):
    serializer_class = CartAddSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CartUpdateView(generics.UpdateAPIView):
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)


class CartDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)


class CartClearView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        Cart.objects.filter(user=request.user).delete()
        return Response({'message': '购物车已清空'})