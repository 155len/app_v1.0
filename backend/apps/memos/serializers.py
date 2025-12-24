from rest_framework import serializers
from .models import Memo, MemoReminder
from django.utils import timezone


class MemoSerializer(serializers.ModelSerializer):
    category_text = serializers.CharField(source='get_category_display', read_only=True)
    priority_text = serializers.CharField(source='get_priority_display', read_only=True)

    class Meta:
        model = Memo
        fields = [
            'id', 'content', 'category', 'category_text', 'priority',
            'priority_text', 'is_completed', 'reminder_time',
            'create_time', 'complete_time'
        ]
        read_only_fields = ['id', 'create_time', 'complete_time']


class MemoCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Memo
        fields = ['content', 'category', 'priority', 'reminder_time']

    def validate(self, data):
        """自定义验证逻辑"""
        # 检查 content 是否为空
        if not data.get('content', '').strip():
            raise serializers.ValidationError({'content': '备忘录内容不能为空'})

        # 检查 reminder_time 格式
        reminder_time = data.get('reminder_time')
        if reminder_time:
            if reminder_time < timezone.now():
                raise serializers.ValidationError({'reminder_time': '提醒时间不能是过去时间'})

        return data

    def validate_content(self, value):
        """验证 content 字段"""
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError('备忘录内容至少需要2个字符')
        if len(value) > 200:
            raise serializers.ValidationError('备忘录内容不能超过200个字符')
        return value

    def validate_reminder_time(self, value):
        """验证提醒时间"""
        if value and value < timezone.now():
            raise serializers.ValidationError('提醒时间不能是过去时间')
        return value

    def create(self, validated_data):
        """创建备忘录时自动设置用户"""
        validated_data['user'] = self.context['request'].user
        # 确保 reminder_time 是带时区的
        if validated_data.get('reminder_time') and timezone.is_naive(validated_data['reminder_time']):
            validated_data['reminder_time'] = timezone.make_aware(validated_data['reminder_time'])

        return super().create(validated_data)


class MemoReminderSerializer(serializers.ModelSerializer):
    memo_info = MemoSerializer(source='memo', read_only=True)

    class Meta:
        model = MemoReminder
        fields = ['id', 'memo', 'memo_info', 'reminder_time', 'is_sent', 'sent_time', 'result']


class SubscribeReminderSerializer(serializers.Serializer):
    memo_id = serializers.IntegerField(required=True)
    template_id = serializers.CharField(required=True)