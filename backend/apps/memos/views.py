from rest_framework import generics, permissions, status, views
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Q
from .models import Memo, MemoReminder
from .serializers import MemoSerializer, MemoCreateSerializer, SubscribeReminderSerializer
import logging

logger = logging.getLogger(__name__)


class MemoListView(generics.ListAPIView):
    serializer_class = MemoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # 显示自己和伴侣的备忘录
        if user.partner:
            return Memo.objects.filter(
                Q(user=user) | Q(user=user.partner)
            ).select_related('user')
        return Memo.objects.filter(user=user).select_related('user')

    def get(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        # 筛选参数
        category = request.query_params.get('category')
        priority = request.query_params.get('priority')
        is_completed = request.query_params.get('is_completed')

        if category:
            queryset = queryset.filter(category=category)
        if priority:
            queryset = queryset.filter(priority=priority)
        if is_completed is not None:
            queryset = queryset.filter(is_completed=is_completed.lower() == 'true')

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class MemoCreateView(generics.CreateAPIView):
    serializer_class = MemoCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        logger.info(f'收到备忘录创建请求: {request.data}')
        logger.info(f'用户: {request.user}')

        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            logger.error(f'验证失败: {serializer.errors}')
            return Response({
                'error': '数据验证失败',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        logger.info(f'验证通过的数据: {serializer.validated_data}')

        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )


class MemoUpdateView(generics.UpdateAPIView):
    serializer_class = MemoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Memo.objects.filter(user=self.request.user)


class MemoDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Memo.objects.filter(user=self.request.user)


class MemoCompleteView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def put(self, request, pk):
        try:
            memo = Memo.objects.get(pk=pk)
            if memo.user != request.user and memo.user != request.user.partner:
                return Response({'error': '无权操作'}, status=status.HTTP_403_FORBIDDEN)

            is_completed = request.data.get('is_completed', not memo.is_completed)
            memo.is_completed = is_completed
            memo.complete_time = timezone.now() if is_completed else None
            memo.save()

            return Response({
                'message': '状态更新成功',
                'memo': MemoSerializer(memo).data
            })
        except Memo.DoesNotExist:
            return Response({'error': '备忘录不存在'}, status=status.HTTP_404_NOT_FOUND)


class SubscribeReminderView(views.APIView):
    """
    订阅提醒推送
    需要前端调用wx.requestSubscribeMessage获取用户授权
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = SubscribeReminderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        memo_id = serializer.validated_data['memo_id']
        template_id = serializer.validated_data['template_id']

        try:
            memo = Memo.objects.get(pk=memo_id, user=request.user)

            if not memo.reminder_time:
                return Response({'error': '该备忘录未设置提醒时间'}, status=status.HTTP_400_BAD_REQUEST)

            # ✅ 修复：确保时区一致性
            if memo.reminder_time < timezone.now():
                return Response({'error': '提醒时间不能是过去时间'}, status=status.HTTP_400_BAD_REQUEST)

            # ✅ 修复：确保 reminder_time 是带时区的
            reminder_time = timezone.make_aware(memo.reminder_time) if timezone.is_naive(
                memo.reminder_time) else memo.reminder_time

            # 创建提醒记录
            reminder, created = MemoReminder.objects.get_or_create(
                memo=memo,
                reminder_time=reminder_time,
                defaults={'is_sent': False}
            )

            return Response({
                'message': '订阅成功',
                'reminder_id': reminder.id,
                'reminder_time': reminder.reminder_time
            })

        except Memo.DoesNotExist:
            return Response({'error': '备忘录不存在'}, status=status.HTTP_404_NOT_FOUND)


class CategoryListView(views.APIView):
    def get(self, request):
        categories = [
            {'value': 'shopping', 'label': '采购清单'},
            {'value': 'restaurants', 'label': '餐厅备忘'},
            {'value': 'travel', 'label': '出行物品'},
            {'value': 'other', 'label': '其他'},
        ]
        return Response(categories)