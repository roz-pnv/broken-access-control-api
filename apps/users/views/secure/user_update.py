from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from apps.users.models import User
from apps.users.serializers.secure.user_update import UserUpdateSerializer

@extend_schema(
    tags=["Secure Users"],
    operation_id="secure_user_update",
    summary="Update user information",
    description="Admins can update any user. Users can update only their own information."
)
class UserUpdateSecureView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, user_id):
        user = User.objects.get(id=user_id)
        if request.user.role != 'admin' and request.user.id != user.id:
            return Response({"detail": "Access denied"}, status=403)
        serializer = UserUpdateSerializer(user, data=request.data, partial=False)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
