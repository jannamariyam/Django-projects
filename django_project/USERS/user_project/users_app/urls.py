from django.urls import path
from .views import (
    AdminCreateView, AdminLoginView,
    UsersCreateView, UsersListView, UsersUpdateView, UsersDeleteView,
    AdminUserDetailAPI
)

urlpatterns = [
    path('admin-create/', AdminCreateView.as_view(), name='admin-create'),
    path('admin-login/', AdminLoginView.as_view(), name='admin-login'),
    path('user-create/', UsersCreateView.as_view(), name='user-create'),
    path('admin-user-list-api/', UsersListView.as_view(), name='admin-user-list-api'),
    path('admin-user-update-api/<int:id>/', UsersUpdateView.as_view(), name='admin-user-update-api'),
    path('admin-user-delete-api/<int:id>/', UsersDeleteView.as_view(), name='admin-user-delete-api'),
    path('admin-user-detail-api/<int:pk>/', AdminUserDetailAPI.as_view(), name='admin-user-detail-api'),
]




