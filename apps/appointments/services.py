"""
Business logic for appointment management
"""
from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, time, timedelta, date
from .models import Appointment
from apps.doctors.models import Doctor
from apps.patients.models import Patient


class AppointmentService:
    """Service class for appointment-related operations"""
    
    @staticmethod
    def get_available_time_slots(doctor, appointment_date):
        """
        Get available time slots for a doctor on a specific date.
        Returns list of time objects.
        """
        # Define working hours (9 AM to 5 PM with 30-minute slots)
        working_hours = []
        start_time = time(9, 0)  # 9:00 AM
        end_time = time(17, 0)   # 5:00 PM
        
        current_time = datetime.combine(date.today(), start_time)
        end_datetime = datetime.combine(date.today(), end_time)
        
        # Generate all possible time slots
        while current_time < end_datetime:
            working_hours.append(current_time.time())
            current_time += timedelta(minutes=30)
        
        # Get already booked slots for this doctor on this date
        booked_appointments = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            status__in=[
                Appointment.Status.PENDING,
                Appointment.Status.CONFIRMED
            ]
        ).values_list('appointment_time', flat=True)
        
        # Filter out booked slots
        available_slots = [
            slot for slot in working_hours 
            if slot not in booked_appointments
        ]
        
        return available_slots

    
    @staticmethod
    @transaction.atomic
    def create_appointment(patient, doctor, appointment_date, appointment_time, 
                          created_by=None, notes='', status=Appointment.Status.PENDING):
        """
        Create a new appointment with validation and transaction safety.
        Returns tuple: (appointment, error_message)
        """
        # Validate inputs
        if not all([patient, doctor, appointment_date, appointment_time]):
            return None, "All fields are required"
        
        # Check if slot is available
        existing = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            status__in=[Appointment.Status.PENDING, Appointment.Status.CONFIRMED]
        ).exists()
        
        if existing:
            return None, "This time slot is already booked"
        
        # Check if appointment is in the future
        appointment_datetime = datetime.combine(appointment_date, appointment_time)
        if timezone.make_aware(appointment_datetime) < timezone.now():
            return None, "Cannot create appointment in the past"
        
        # Check if doctor is available
        if not doctor.is_available:
            return None, "Doctor is currently not accepting appointments"
        
        try:
            appointment = Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                appointment_date=appointment_date,
                appointment_time=appointment_time,
                status=status,
                notes=notes,
                created_by=created_by
            )
            return appointment, None
        except Exception as e:
            return None, str(e)

    
    @staticmethod
    @transaction.atomic
    def cancel_appointment(appointment, cancelled_by=None):
        """
        Cancel an appointment with validation.
        Returns tuple: (success, error_message)
        """
        if not appointment.can_be_cancelled:
            return False, "This appointment cannot be cancelled"
        
        appointment.status = Appointment.Status.CANCELLED
        appointment.save()
        return True, None
    
    @staticmethod
    def get_patient_appointments(patient, upcoming_only=False):
        """Get appointments for a patient"""
        queryset = Appointment.objects.filter(patient=patient).select_related('doctor', 'doctor__specialty')
        
        if upcoming_only:
            queryset = queryset.filter(
                Q(appointment_date__gt=timezone.now().date()) |
                (Q(appointment_date=timezone.now().date()) & 
                 Q(appointment_time__gte=timezone.now().time()))
            )
        
        return queryset.order_by('appointment_date', 'appointment_time')
    
    @staticmethod
    def get_doctor_appointments(doctor, date_filter=None, upcoming_only=False):
        """Get appointments for a doctor"""
        queryset = Appointment.objects.filter(doctor=doctor).select_related('patient', 'patient__user')
        
        if date_filter:
            queryset = queryset.filter(appointment_date=date_filter)
        
        if upcoming_only:
            queryset = queryset.filter(
                appointment_date__gte=timezone.now().date()
            )
        
        return queryset.order_by('appointment_date', 'appointment_time')
    
    @staticmethod
    def get_today_appointments(doctor=None):
        """Get today's appointments, optionally filtered by doctor"""
        queryset = Appointment.objects.filter(
            appointment_date=timezone.now().date()
        ).select_related('patient', 'doctor', 'doctor__specialty')
        
        if doctor:
            queryset = queryset.filter(doctor=doctor)
        
        return queryset.order_by('appointment_time')

    
    @staticmethod
    def get_appointment_statistics():
        """Get overall appointment statistics"""
        today = timezone.now().date()
        
        return {
            'total_appointments': Appointment.objects.count(),
            'today_appointments': Appointment.objects.filter(appointment_date=today).count(),
            'pending_appointments': Appointment.objects.filter(status=Appointment.Status.PENDING).count(),
            'confirmed_appointments': Appointment.objects.filter(status=Appointment.Status.CONFIRMED).count(),
            'completed_appointments': Appointment.objects.filter(status=Appointment.Status.COMPLETED).count(),
            'cancelled_appointments': Appointment.objects.filter(status=Appointment.Status.CANCELLED).count(),
        }
