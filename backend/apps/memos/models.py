from django.db import models
from apps.users.models import User

class Memo(models.Model):
    CATEGORY_CHOICES = [
        ('shopping', '采购清单'),
        ('restaurant', '餐厅备忘'),
        ('travel', '出行物品'),
        ('other', '其他'),
    ]
    
    PRIORITY_CHOICES = [
        ('high', '高优先级'),
        ('medium', '中优先级'),
        ('low', '低优先级'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    content = models.CharField(max_length=200, verbose_name='备忘内容')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='shopping', verbose_name='分类')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium', verbose_name='优先级')
    is_completed = models.BooleanField(default=False, verbose_name='是否完成')
    reminder_time = models.DateTimeField(null=True, blank=True, verbose_name='提醒时间')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    complete_time = models.DateTimeField(null=True, blank=True, verbose_name='完成时间')
    
    class Meta:
        db_table = 'memos'
        verbose_name = '备忘录'
        verbose_name_plural = '备忘录'
        ordering = ['-priority', '-create_time']
    
    def __str__(self):
        return f"{self.user.nickname} - {self.content[:20]}"

class MemoReminder(models.Model):
    """备忘提醒记录"""
    memo = models.ForeignKey(Memo, on_delete=models.CASCADE, verbose_name='备忘录')
    reminder_time = models.DateTimeField(verbose_name='提醒时间')
    is_sent = models.BooleanField(default=False, verbose_name='是否已发送')
    sent_time = models.DateTimeField(null=True, blank=True, verbose_name='发送时间')
    result = models.TextField(blank=True, verbose_name='发送结果')
    
    class Meta:
        db_table = 'memo_reminders'
        verbose_name = '备忘提醒记录'
        verbose_name_plural = '备忘提醒记录'
        ordering = ['reminder_time']
