from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from apps.users.models import User

@extend_schema(
    tags=["Unsafe Users"],
    operation_id="unsafe_user_delete",
    summary="Delete any user by ID",
    description="UNSAFE endpoint. Any user can delete any account."
)
class UserDeleteUnsafeView(APIView):
    def delete(self, request, user_id):
        user = User.objects.get(id=user_id)
        user.delete()
        return Response({"detail": "User deleted"})
