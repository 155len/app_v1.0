import logging
from rest_framework import authentication, exceptions
from wechatpy import WeChatClient
from django.conf import settings
from django.core.cache import cache
from .models import User

logger = logging.getLogger(__name__)


class WeChatAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        token = request.headers.get('Authorization')
        if not token or not token.startswith('Bearer '):
            return None

        openid = token.replace('Bearer ', '')
        try:
            user = User.objects.get(openid=openid)

            # ✅ 添加 DRF 兼容属性
            user.is_authenticated = True
            user.is_active = True

            return (user, None)
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed('用户不存在')


class WeChatAuthService:
    def __init__(self):
        self.client = WeChatClient(
            settings.WECHAT_APPID,
            settings.WECHAT_SECRET
        )

    def code_to_session(self, code):
        """微信code换取session"""
        try:
            result = self.client.wxa.code_to_session(code)
            return result
        except Exception as e:
            logger.error(f"WeChat auth error: {e}")
            return None

    def get_or_create_user(self, openid, nickname, avatar_url):
        """获取或创建用户"""
        user, created = User.objects.get_or_create(
            openid=openid,
            defaults={
                'nickname': nickname or '微信用户',
                'avatar_url': avatar_url or ''
            }
        )

        if not created and (nickname != user.nickname or avatar_url != user.avatar_url):
            user.nickname = nickname
            user.avatar_url = avatar_url
            user.save()

        # ✅ 确保新创建的用户也有这些属性
        user.is_authenticated = True
        user.is_active = True

        return user, created