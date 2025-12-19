from django.urls import path

from apps.users.views.secure.user_detail import UserDetailSecureView
from apps.users.views.secure.user_list import UserListSecureView
from apps.users.views.secure.user_create import UserCreateSecureView
from apps.users.views.secure.user_update import UserUpdateSecureView
from apps.users.views.secure.user_delete import UserDeleteSecureView

urlpatterns = [
    path('users/', UserListSecureView.as_view(), name='secure_user_list'),
    path('users/create/', UserCreateSecureView.as_view(), name='secure_user_create'),
    path('users/<int:user_id>/', UserDetailSecureView.as_view(), name='secure_user_detail'),
    path('users/<int:user_id>/update/', UserUpdateSecureView.as_view(), name='secure_user_update'),
    path('users/<int:user_id>/delete/', UserDeleteSecureView.as_view(), name='secure_user_delete'),
]
