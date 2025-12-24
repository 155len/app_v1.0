from rest_framework import generics, permissions, filters, views, status
from django.db.models import Q
from .models import Dish
from rest_framework.response import Response
from .serializers import DishSerializer, DishUploadSerializer
import logging

logger = logging.getLogger(__name__)

class DishListView(generics.ListAPIView):
    serializer_class = DishSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'category']
    ordering_fields = ['create_time', 'price']
    ordering = ['-create_time']

    def get_queryset(self):
        user = self.request.user
        # 显示自己添加的和对方添加的菜品
        if user.partner:
            return Dish.objects.filter(
                Q(add_by=user) | Q(add_by=user.partner)
            ).distinct()
        return Dish.objects.filter(add_by=user)

    def get(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        # 分类筛选
        category = request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class DishUploadView(generics.CreateAPIView):
    serializer_class = DishUploadSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        logger.info(f'收到菜品上传请求: {request.data}')
        logger.info(f'收到的文件: {request.FILES}')

        # 验证 category 是否为字符串
        category = request.data.get('category')
        if category and category not in ['chinese', 'western', 'drink', 'snack', 'dessert', 'other']:
            logger.error(f'无效的 category: {category}')
            return Response({'error': f'无效的 category: {category}'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            logger.error(f'验证失败: {serializer.errors}')
            return Response({
                'error': '数据验证失败',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def perform_create(self, serializer):
        serializer.save(add_by=self.request.user)


class DishUpdateView(generics.UpdateAPIView):
    serializer_class = DishSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Dish.objects.filter(add_by=self.request.user)

class DishDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Dish.objects.filter(add_by=self.request.user, is_custom=True)

class CategoryListView(views.APIView):
    def get(self, request):
        categories = [
            {'value': 'chinese', 'label': '中餐'},
            {'value': 'western', 'label': '西餐'},
            {'value': 'drink', 'label': '饮品'},
            {'value': 'snack', 'label': '小吃'},
            {'value': 'dessert', 'label': '甜品'},
            {'value': 'other', 'label': '其他'},
        ]
        return Response(categories)
