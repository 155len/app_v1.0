import uuid
from django.db import models
from apps.users.models import User
from apps.dishes.models import Dish

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', '待完成'),
        ('completed', '已完成'),
    ]
    
    order_no = models.CharField(max_length=32, unique=True, verbose_name='订单号')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='下单人')
    partner = models.ForeignKey(
        User, 
        related_name='partner_orders', 
        on_delete=models.SET_NULL, 
        null=True, 
        verbose_name='配对对象'
    )
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总金额')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    complete_time = models.DateTimeField(null=True, blank=True, verbose_name='完成时间')
    
    class Meta:
        db_table = 'orders'
        verbose_name = '订单'
        verbose_name_plural = '订单'
        ordering = ['-create_time']
    
    def __str__(self):
        return f"订单{self.order_no}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE, verbose_name='订单')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, verbose_name='菜品')
    quantity = models.IntegerField(verbose_name='数量')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='单价')
    note = models.TextField(blank=True, verbose_name='备注')
    
    class Meta:
        db_table = 'order_items'
        verbose_name = '订单明细'
        verbose_name_plural = '订单明细'
    
    def __str__(self):
        return f"{self.order.order_no} - {self.dish.name}"
