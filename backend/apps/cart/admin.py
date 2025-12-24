from django.contrib import admin
from .models import Cart

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'dish', 'quantity', 'add_time']
    search_fields = ['user__nickname', 'dish__name']
