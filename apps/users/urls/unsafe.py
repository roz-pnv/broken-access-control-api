from django.urls import path

from apps.users.views.unsafe.user_list import UserListUnsafeView
from apps.users.views.unsafe.user_detail import UserDetailUnsafeView
from apps.users.views.unsafe.user_create import UserCreateUnsafeView
from apps.users.views.unsafe.user_update import UserUpdateUnsafeView
from apps.users.views.unsafe.user_delete import UserDeleteUnsafeView

urlpatterns = [
    path('users/', UserListUnsafeView.as_view()),
    path('users/create/', UserCreateUnsafeView.as_view()),
    path('users/<int:user_id>/', UserDetailUnsafeView.as_view()),
    path('users/<int:user_id>/update/', UserUpdateUnsafeView.as_view()),
    path('users/<int:user_id>/delete/', UserDeleteUnsafeView.as_view()),
]
