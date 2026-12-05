from django.urls import path
from . import views

app_name = 'admin_dashboard'

urlpatterns = [
    # Dashboard
    path('', views.AdminDashboardView.as_view(), name='dashboard'),
    
    # Doctor Management
    path('doctors/', views.AdminDoctorsListView.as_view(), name='doctors_list'),
    path('doctors/add/', views.AdminDoctorCreateView.as_view(), name='doctor_add'),
    path('doctors/<int:pk>/', views.AdminDoctorDetailView.as_view(), name='doctor_detail'),
    path('doctors/<int:pk>/edit/', views.AdminDoctorUpdateView.as_view(), name='doctor_edit'),
    path('doctors/<int:pk>/delete/', views.AdminDoctorDeleteView.as_view(), name='doctor_delete'),
    
    # Specialty Management
    path('specialties/', views.AdminSpecialtiesListView.as_view(), name='specialties_list'),
    path('specialties/add/', views.AdminSpecialtyCreateView.as_view(), name='specialty_add'),
    path('specialties/<int:pk>/edit/', views.AdminSpecialtyUpdateView.as_view(), name='specialty_edit'),
    path('specialties/<int:pk>/delete/', views.AdminSpecialtyDeleteView.as_view(), name='specialty_delete'),
    
    # User Management
    path('users/', views.AdminUsersListView.as_view(), name='users_list'),
    path('users/add/', views.AdminUserCreateView.as_view(), name='user_create'),
    path('users/<int:pk>/', views.AdminUserDetailView.as_view(), name='user_detail'),
    path('users/<int:pk>/edit/', views.AdminUserUpdateView.as_view(), name='user_edit'),
    
    # Appointments
    path('appointments/', views.AdminAppointmentsListView.as_view(), name='appointments_list'),
]
