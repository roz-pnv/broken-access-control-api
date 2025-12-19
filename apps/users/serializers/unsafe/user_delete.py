from rest_framework import serializers

class UserDeleteSerializer(serializers.Serializer):
    message = serializers.CharField(default="User deleted successfully")
