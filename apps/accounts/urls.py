"""
URL patterns for accounts app
"""
from django.urls import path
from .views import UserLoginView, PatientRegistrationView, dashboard_redirect, user_logout

app_name = 'accounts'

urlpatterns = [
    path('login/', UserLoginView.as_view(), name='login'),
    path('register/', PatientRegistrationView.as_view(), name='register'),
    path('logout/', user_logout, name='logout'),
    path('dashboard/', dashboard_redirect, name='dashboard_redirect'),
]
