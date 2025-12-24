from django.contrib import admin
from .models import Dish

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'price', 'add_by', 'is_custom', 'create_time']
    list_filter = ['category', 'is_custom', 'create_time']
    search_fields = ['name']
