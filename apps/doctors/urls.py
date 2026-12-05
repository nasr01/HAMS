"""
URL patterns for doctors app
"""
from django.urls import path
from .views import (
    DoctorDashboardView,
    DoctorScheduleView,
    DoctorAppointmentDetailView,
    DoctorAppointmentUpdateView,
)

app_name = 'doctors'

urlpatterns = [
    path('dashboard/', DoctorDashboardView.as_view(), name='dashboard'),
    path('schedule/', DoctorScheduleView.as_view(), name='schedule'),
    path('appointments/<int:pk>/', DoctorAppointmentDetailView.as_view(), name='appointment_detail'),
    path('appointments/<int:pk>/update/', DoctorAppointmentUpdateView.as_view(), name='appointment_update'),
]
