from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime, time


class Appointment(models.Model):
    """
    Appointment model representing a scheduled patient-doctor meeting.
    Includes database-level constraints to prevent double booking.
    """
    
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'
    
    patient = models.ForeignKey(
        'patients.Patient',
        on_delete=models.CASCADE,
        related_name='appointments',
        help_text="Patient for this appointment"
    )
    
    doctor = models.ForeignKey(
        'doctors.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
        help_text="Doctor for this appointment"
    )
    
    appointment_date = models.DateField(
        help_text="Date of appointment"
    )
    
    appointment_time = models.TimeField(
        help_text="Time of appointment"
    )
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text="Current status of appointment"
    )
    
    notes = models.TextField(
        blank=True,
        help_text="Additional notes or reason for visit"
    )
    
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_appointments',
        help_text="User who created this appointment (receptionist or patient)"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'appointments'
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ['-appointment_date', '-appointment_time']
        
        # Prevent double booking: doctor cannot have two appointments at same time
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date', 'appointment_time'],
                name='unique_doctor_appointment_slot'
            )
        ]
        
        indexes = [
            models.Index(fields=['doctor', 'appointment_date', 'status']),
            models.Index(fields=['patient', 'appointment_date']),
            models.Index(fields=['appointment_date', 'status']),
        ]
    
    def __str__(self):
        return f"{self.patient.full_name} with {self.doctor.full_name} on {self.appointment_date} at {self.appointment_time}"
    
    def clean(self):
        """Validate appointment data"""
        super().clean()
        
        # Validate appointment is in the future
        if self.appointment_date and self.appointment_time:
            appointment_datetime = datetime.combine(self.appointment_date, self.appointment_time)
            if timezone.make_aware(appointment_datetime) < timezone.now():
                raise ValidationError("Cannot create appointment in the past")
    
    def save(self, *args, **kwargs):
        """Override save to run validation"""
        # Skip validation if force_insert is True (for sample data)
        if not kwargs.get('force_insert', False):
            self.full_clean()
        super().save(*args, **kwargs)
    
    @property
    def is_upcoming(self):
        """Check if appointment is in the future"""
        appointment_datetime = datetime.combine(self.appointment_date, self.appointment_time)
        return timezone.make_aware(appointment_datetime) > timezone.now()
    
    @property
    def is_today(self):
        """Check if appointment is today"""
        return self.appointment_date == timezone.now().date()
    
    @property
    def can_be_cancelled(self):
        """
        Determine if appointment can be cancelled.
        Only pending or confirmed future appointments can be cancelled.
        """
        return (
            self.status in [self.Status.PENDING, self.Status.CONFIRMED] and
            self.is_upcoming
        )
