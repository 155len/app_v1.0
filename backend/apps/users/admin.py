from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'nickname', 'openid', 'partner', 'create_time']
    search_fields = ['nickname', 'openid']
    list_filter = ['create_time']
