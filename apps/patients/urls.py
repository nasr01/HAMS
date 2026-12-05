"""
URL patterns for patients app
"""
from django.urls import path
from .views import (
    PatientDashboardView,
    PatientAppointmentsListView,
    PatientBookAppointmentView,
    PatientAppointmentDetailView,
    cancel_appointment_view
)

app_name = 'patients'

urlpatterns = [
    path('dashboard/', PatientDashboardView.as_view(), name='dashboard'),
    path('appointments/', PatientAppointmentsListView.as_view(), name='appointments_list'),
    path('appointments/book/', PatientBookAppointmentView.as_view(), name='book_appointment'),
    path('appointments/<int:pk>/', PatientAppointmentDetailView.as_view(), name='appointment_detail'),
    path('appointments/<int:appointment_id>/cancel/', cancel_appointment_view, name='cancel_appointment'),
]
