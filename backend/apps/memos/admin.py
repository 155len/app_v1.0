from django.contrib import admin
from .models import Memo, MemoReminder

@admin.register(Memo)
class MemoAdmin(admin.ModelAdmin):
    list_display = ['user', 'content', 'category', 'priority', 'is_completed', 'reminder_time', 'create_time']
    list_filter = ['category', 'priority', 'is_completed', 'create_time']
    search_fields = ['content', 'user__nickname']

@admin.register(MemoReminder)
class MemoReminderAdmin(admin.ModelAdmin):
    list_display = ['memo', 'reminder_time', 'is_sent', 'sent_time']
    list_filter = ['is_sent', 'sent_time']
