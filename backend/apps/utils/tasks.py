from celery import shared_task
from django.utils import timezone
from django.db.models import Q
from .models import Memo, MemoReminder
from apps.users.models import User
from apps.utils.wechat_utils import WeChatMessageService

@shared_task
def send_memo_reminders():
    """
    定时任务：扫描需要推送的备忘录并发送微信消息
    建议每5分钟执行一次
    """
    now = timezone.now()
    
    # 获取当前时间需要发送的提醒
    reminders = MemoReminder.objects.filter(
        reminder_time__lte=now,
        is_sent=False
    ).select_related('memo', 'memo__user')
    
    service = WeChatMessageService()
    sent_count = 0
    
    for reminder in reminders:
        memo = reminder.memo
        user = memo.user
        
        # 准备模板消息数据
        template_id = "your-template-id"  # 需要在微信后台申请
        data = {
            "thing1": {"value": memo.content[:20]},  # 备忘内容
            "date2": {"value": memo.reminder_time.strftime("%Y-%m-%d %H:%M")},  # 提醒时间
        }
        
        success, result = service.send_subscribe_message(
            openid=user.openid,
            template_id=template_id,
            data=data,
            page="pages/memos/memos"
        )
        
        if success:
            reminder.is_sent = True
            reminder.sent_time = timezone.now()
            reminder.result = "发送成功"
            reminder.save()
            sent_count += 1
        else:
            reminder.result = f"发送失败: {result}"
            reminder.save()
    
    return f"成功发送 {sent_count} 条提醒"
