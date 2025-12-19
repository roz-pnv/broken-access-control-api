from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from apps.users.models import User

@extend_schema(
    tags=["Secure Users"],
    operation_id="secure_user_delete",
    summary="Delete a user",
    description="Admins can delete any user. Users cannot delete themselves or others."
)
class UserDeleteSecureView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, user_id):
        if request.user.role != 'admin':
            return Response({"detail": "Access denied"}, status=403)
        user = User.objects.get(id=user_id)
        user.delete()
        return Response({"detail": "User deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
