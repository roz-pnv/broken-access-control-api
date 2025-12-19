from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from apps.users.models import User
from apps.users.serializers.secure.user_list import UserListSerializer

@extend_schema(
    tags=["Secure Users"],
    operation_id="secure_user_list",
    summary="List all users",
    description="Admins can list all users. Regular users cannot access this endpoint."
)
class UserListSecureView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role != 'admin':
            return Response({"detail": "Access denied"}, status=403)
        users = User.objects.all()
        serializer = UserListSerializer(users, many=True)
        return Response(serializer.data)
