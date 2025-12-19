from django.urls import path, include

urlpatterns = [
    path('unsafe/', include('apps.users.urls.unsafe')),
    path('secure/', include('apps.users.urls.secure')),
	path('auth/', include('apps.users.urls.auth')),
]
