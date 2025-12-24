from django.urls import path
from .views import WeChatLoginView, UserProfileView, BindPartnerView, UnbindPartnerView

urlpatterns = [
    path('login/', WeChatLoginView.as_view(), name='wechat_login'),
    path('profile/', UserProfileView.as_view(), name='user_profile'),
    path('bind-partner/', BindPartnerView.as_view(), name='bind_partner'),
    path('unbind-partner/', UnbindPartnerView.as_view(), name='unbind_partner'),
]
