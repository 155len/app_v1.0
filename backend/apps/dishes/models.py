from django.db import models
from apps.users.models import User

class Dish(models.Model):
    CATEGORY_CHOICES = [
        ('chinese', '中餐'),
        ('western', '西餐'),
        ('drink', '饮品'),
        ('snack', '小吃'),
        ('dessert', '甜品'),
        ('other', '其他'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='菜品名称')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='分类')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='价格')
    image = models.ImageField(upload_to='dishes/', null=True, blank=True, verbose_name='图片')
    add_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='添加人')
    is_custom = models.BooleanField(default=True, verbose_name='是否自定义')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'dishes'
        verbose_name = '菜品'
        verbose_name_plural = '菜品'

    @property
    def image_url(self):
        """获取图片完整URL"""
        from django.conf import settings
        if self.image:
            return f"{settings.MEDIA_URL}{self.image}"
        return ""
