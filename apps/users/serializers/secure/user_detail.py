from rest_framework import serializers
from apps.users.models import User

class UserSecureSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'is_active']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request')

        if request and hasattr(request, 'user') and request.user.role != 'admin':
            restricted_fields = ['role', 'is_active']
            for field in restricted_fields:
                data.pop(field, None)
        return data
