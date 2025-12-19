from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.utils import extend_schema

@extend_schema(
    tags=["Auth"],
    operation_id="token_obtain_pair",
    summary="Obtain JWT access and refresh tokens",
    description=(
        "Authenticate with username and password to receive JWT tokens. "
        "Used for accessing protected endpoints."
    )
)
class TokenObtainPairWithSchemaView(TokenObtainPairView):
    pass


@extend_schema(
    tags=["Auth"],
    operation_id="token_refresh",
    summary="Refresh JWT access token",
    description=(
        "Provide a valid refresh token to obtain a new access token. "
        "Demonstrates secure token handling in APIs."
    )
)
class TokenRefreshWithSchemaView(TokenRefreshView):
    pass
