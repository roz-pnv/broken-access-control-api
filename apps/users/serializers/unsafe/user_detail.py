from rest_framework import serializers
from apps.users.models import User

class UserUnsafeSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'is_staff', 'password']
        extra_kwargs = {'password': {'write_only': True}}
