from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.contrib.messages import success
from django.urls import path, reverse_lazy
from . import views

urlpatterns = [
    path(
        'login/',
        LoginView.as_view(template_name='accounts/login.html'),
        name='login',
    ),
    path(
        'logout/',
        LogoutView.as_view(),
        name='logout',
    ),
    path('register', views.register, name='register'),
    path('profile', views.profile, name='profile'),
    path('password/change',
         PasswordChangeView.as_view(
         template_name = 'accounts/password_change.html',
         success_url = reverse_lazy('profile')),
         name='password_change'
),

]