from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import user_login

app_name = 'users'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path("login/", views.user_login, name="login"),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('orders/', views.order_history, name='order_history'),
  
    # Password Change
    path('change-password/', auth_views.PasswordChangeView.as_view(template_name='users/password_change.html', success_url='/users/password-change/done/'), name='change_password'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='users/password_change_done.html'), name='password_change_done'),

]
