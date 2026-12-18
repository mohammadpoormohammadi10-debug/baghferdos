from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('register/verify/', views.register_verify, name='register_verify'),
    path('register/resend/', views.resend_register_code, name='resend_register_code'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('otp/request/', views.otp_request, name='otp_request'),
    path('otp/verify/', views.otp_verify, name='otp_verify'),
    path('password-reset/', views.password_reset_request, name='password_reset'),
    path('password-reset/verify/', views.password_reset_verify, name='password_reset_verify'),
    path('password-reset/set/', views.password_reset_set, name='password_reset_set'),
]