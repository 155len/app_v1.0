from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    partner_info = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'nickname', 'avatar_url', 'partner', 'partner_info', 'create_time']
        read_only_fields = ['id', 'create_time']
    
    def get_partner_info(self, obj):
        if obj.partner:
            return {
                'id': obj.partner.id,
                'nickname': obj.partner.nickname,
                'avatar_url': obj.partner.avatar_url
            }
        return None

class BindPartnerSerializer(serializers.Serializer):
    invite_code = serializers.CharField(max_length=100, required=True)
    
    def validate_invite_code(self, value):
        try:
            partner = User.objects.get(openid=value)
            if partner.partner:
                raise serializers.ValidationError('该用户已配对')
            return value
        except User.DoesNotExist:
            raise serializers.ValidationError('邀请码无效')
