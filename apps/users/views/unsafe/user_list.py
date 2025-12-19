from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from apps.users.models import User
from apps.users.serializers.unsafe.user_list import UserUnsafeListSerializer

@extend_schema(
    tags=["Unsafe Users"],
    operation_id="unsafe_user_list",
    summary="List all users without access control",
    description=(
        "UNSAFE endpoint. Any user (or even unauthenticated attacker) "
        "can list all users. Demonstrates information disclosure."
    )
)
class UserListUnsafeView(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserUnsafeListSerializer(users, many=True)
        return Response(serializer.data)
