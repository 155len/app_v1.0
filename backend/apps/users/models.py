from django.db import models

class User(models.Model):
    openid = models.CharField(max_length=100, unique=True, verbose_name='微信openid')
    nickname = models.CharField(max_length=50, verbose_name='微信昵称')
    avatar_url = models.URLField(verbose_name='头像地址')
    partner = models.ForeignKey(
        'self', 
        null=True, 
        blank=True, 
        on_delete=models.SET_NULL,
        verbose_name='配对对象'
    )
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    def __str__(self):
        return self.nickname
    
    class Meta:
        db_table = 'users'
        verbose_name = '用户'
        verbose_name_plural = '用户'

    def get_partner(self):
        """获取配对对象"""
        return self.partner
