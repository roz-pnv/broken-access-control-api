from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema
from apps.users.models import User
from apps.users.serializers.unsafe.user_detail import UserUnsafeSerializer

@extend_schema(
    tags=['Unsafe Users'],
    operation_id="unsafe_user_detail",
    summary="Retrieve user details without access control",
    description=(
        "This endpoint intentionally lacks access control, "
        "allowing any authenticated user to access any other user's data. "
        "Demonstrates Broken Access Control, IDOR, and parameter tampering vulnerabilities."
    )
)
class UserDetailUnsafeView(APIView):
    def get(self, request, user_id):
        user = User.objects.get(id=user_id)
        serializer = UserUnsafeSerializer(user)
        return Response(serializer.data)
