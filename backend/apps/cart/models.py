from django.db import models
from apps.users.models import User
from apps.dishes.models import Dish

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, verbose_name='菜品')
    quantity = models.IntegerField(default=1, verbose_name='数量')
    note = models.TextField(blank=True, verbose_name='备注')
    add_time = models.DateTimeField(auto_now_add=True, verbose_name='添加时间')
    
    class Meta:
        db_table = 'cart'
        verbose_name = '购物车'
        verbose_name_plural = '购物车'
        unique_together = ('user', 'dish')

    def __str__(self):
        return f"{self.user.nickname} - {self.dish.name} x{self.quantity}"
