from django.urls import path
from apps.users.views.auth.token_auth import TokenObtainPairWithSchemaView
from apps.users.views.auth.token_auth import TokenRefreshWithSchemaView

urlpatterns = [
    path('token/', TokenObtainPairWithSchemaView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshWithSchemaView.as_view(), name='token_refresh'),
]