from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from apps.users.models import User
from apps.users.serializers.unsafe.user_detail import UserUnsafeSerializer

@extend_schema(
    tags=["Unsafe Users"],
    operation_id="unsafe_user_update",
    summary="Update any user by ID (Privilege Escalation)",
    description=(
        "UNSAFE endpoint. Any user can modify any account, "
        "including role or admin flags."
    )
)
class UserUpdateUnsafeView(APIView):
    def put(self, request, user_id):
        user = User.objects.get(id=user_id)
        serializer = UserUnsafeSerializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
