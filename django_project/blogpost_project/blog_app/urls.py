from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Role selection page (new!)
    path('', views.select_role, name='select_role'),

    # Correcting the names to match views
    path('admin-redirect/', views.admin_redirect, name='admin_redirect'),
    path('user-redirect/', views.user_redirect, name='user_redirect'),

    # Landing page after choosing "User"
    path('landing-page/', views.landing_page, name='landing_page'),

    # Home & Profile
    path('home/', views.home, name='home'),
    path('profile/', views.view_profile, name='view_profile'),  # View the logged-in user's profile
    path('profile/edit/', views.edit_profile, name='update_profile'),  # Edit profile

    # View other users' profiles
    path('profile/<str:username>/', views.view_user_profile, name='view_profile'),
    path('add-bio/', views.add_bio, name='add_bio'),

    # Blog Posts
    path('create-post/', views.create_post, name='create_post'),
    path('posts/', views.view_posts, name='view_posts'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('post/<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'),

    # Comments
    path('post/<int:post_id>/comment/', views.add_comment, name='add_comment'),
    path('comment/<int:comment_id>/edit/', views.edit_comment, name='edit_comment'),
    path('comment/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),

    # Search
    path('search/', views.search_view, name='search'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='landing_page'), name='logout'),
    path('register/', views.register, name='register'),

    # Forgot Password Flow
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)