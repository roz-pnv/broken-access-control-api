from rest_framework import serializers
from apps.users.models import User

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'is_active']
        extra_kwargs = {
            'role': {'required': False},
            'is_active': {'required': False},
        }
