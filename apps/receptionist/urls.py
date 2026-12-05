"""
URL patterns for receptionist app
"""
from django.urls import path
from .views import (
    ReceptionistDashboardView,
    ReceptionistAppointmentsListView,
    ReceptionistCreateAppointmentView,
    ReceptionistPatientsListView,
    ReceptionistPatientDetailView,
    ReceptionistAppointmentDetailView,
    update_appointment_status
)

app_name = 'receptionist'

urlpatterns = [
    path('dashboard/', ReceptionistDashboardView.as_view(), name='dashboard'),
    path('appointments/', ReceptionistAppointmentsListView.as_view(), name='appointments_list'),
    path('appointments/create/', ReceptionistCreateAppointmentView.as_view(), name='create_appointment'),
    path('appointments/<int:pk>/', ReceptionistAppointmentDetailView.as_view(), name='appointment_detail'),
    path('appointments/<int:appointment_id>/update-status/', update_appointment_status, name='update_appointment_status'),
    path('patients/', ReceptionistPatientsListView.as_view(), name='patients_list'),
    path('patients/<int:pk>/', ReceptionistPatientDetailView.as_view(), name='patient_detail'),
]
