import logging
from rest_framework import status, views, permissions,views
from rest_framework.response import Response
from django.db import transaction
from .models import User
from .serializers import UserSerializer, BindPartnerSerializer
from .authentication import WeChatAuthService

logger = logging.getLogger(__name__)

class WeChatLoginView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        print('收到登录请求:', request.data)  # 调试

        code = request.data.get('code')
        nickname = request.data.get('nickname', '')
        avatar_url = request.data.get('avatar_url', '')

        if not code:
            return Response({'error': '缺少 code'}, status=status.HTTP_400_BAD_REQUEST)

        auth_service = WeChatAuthService()
        session_info = auth_service.code_to_session(code)

        if not session_info:
            return Response({'error': '微信登录失败'}, status=status.HTTP_400_BAD_REQUEST)

        openid = session_info.get('openid')
        user, created = auth_service.get_or_create_user(openid, nickname, avatar_url)

        # ✅ 确保返回的用户有认证属性
        user.is_authenticated = True
        user.is_active = True

        # 返回响应
        return Response({
            'token': openid,
            'user': UserSerializer(user).data,
            'invite_code': openid,
            'is_new_user': created
        })

class UserProfileView(views.APIView):
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

class BindPartnerView(views.APIView):
    @transaction.atomic
    def post(self, request):
        serializer = BindPartnerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        invite_code = serializer.validated_data['invite_code']
        partner = User.objects.get(openid=invite_code)
        
        if request.user.partner:
            return Response({'error': '您已经配对'}, status=status.HTTP_400_BAD_REQUEST)
        
        if partner.partner:
            return Response({'error': '对方已经配对'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 双向绑定
        request.user.partner = partner
        partner.partner = request.user
        
        request.user.save()
        partner.save()
        
        return Response({
            'message': '配对成功',
            'partner': UserSerializer(partner).data
        })

class UnbindPartnerView(views.APIView):
    @transaction.atomic
    def post(self, request):
        partner = request.user.partner
        if not partner:
            return Response({'error': '未配对'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 解除双向绑定
        partner.partner = None
        partner.save()
        
        request.user.partner = None
        request.user.save()
        
        return Response({'message': '解除配对成功'})
