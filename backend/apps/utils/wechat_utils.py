import logging
from wechatpy import WeChatClient
from django.conf import settings

logger = logging.getLogger(__name__)

class WeChatMessageService:
    def __init__(self):
        self.client = WeChatClient(
            settings.WECHAT_APPID,
            settings.WECHAT_SECRET
        )
    
    def send_subscribe_message(self, openid, template_id, data, page=None):
        """
        发送订阅消息
        """
        try:
            result = self.client.wxa.send_subscribe_message(
                openid,
                template_id,
                data,
                page=page
            )
            return True, result
        except Exception as e:
            logger.error(f"发送订阅消息失败: {e}")
            return False, str(e)
