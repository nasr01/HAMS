from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    Supports role-based access control for HAMS.
    """
    
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrator'
        RECEPTIONIST = 'RECEPTIONIST', 'Receptionist'
        DOCTOR = 'DOCTOR', 'Doctor'
        PATIENT = 'PATIENT', 'Patient'
    
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.PATIENT,
        help_text="User role in the system"
    )
    
    phone_number = models.CharField(
        max_length=15,
        blank=True,
        help_text="Contact phone number"
    )
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN
    
    @property
    def is_receptionist(self):
        return self.role == self.Role.RECEPTIONIST
    
    @property
    def is_doctor(self):
        return self.role == self.Role.DOCTOR
    
    @property
    def is_patient(self):
        return self.role == self.Role.PATIENT
    
    @property
    def doctor(self):
        """Convenience property to access doctor_profile"""
        try:
            return self.doctor_profile
        except:
            return None
    
    @property
    def patient(self):
        """Convenience property to access patient_profile"""
        try:
            return self.patient_profile
        except:
            return None
