from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from apps.users.models import User
from apps.users.serializers.secure.user_detail import UserSecureSerializer

@extend_schema(
    tags=["Secure Users"],
    operation_id="secure_user_detail",
    summary="Retrieve user details with proper access control",
    description=(
        "This endpoint demonstrates proper access control. "
        "Only an admin or the user themselves can access this resource. "
        "Shows how to prevent Broken Access Control (IDOR / Horizontal Privilege Escalation)."
    )
)
class UserDetailSecureView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, user_id):
        user = User.objects.get(id=user_id)
        if request.user.role != 'admin' and request.user.id != user.id:
            return Response({"detail": "Access denied"}, status=403)
        serializer = UserSecureSerializer(user)
        return Response(serializer.data)
