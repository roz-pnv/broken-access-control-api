from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from apps.users.models import User
from apps.users.serializers.unsafe.user_detail import UserUnsafeSerializer

@extend_schema(
    tags=["Unsafe Users"],
    operation_id="unsafe_user_create",
    summary="Create user without authorization",
    description="UNSAFE endpoint. Anyone can create a new user."
)
class UserCreateUnsafeView(APIView):
    def post(self, request):
        serializer = UserUnsafeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=201)
