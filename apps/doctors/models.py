from django.db import models
from django.conf import settings


class Doctor(models.Model):
    """
    Doctor model with one-to-one relationship to User.
    Stores doctor-specific professional information.
    """
    
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='doctor_profile',
        help_text="Associated user account"
    )
    
    specialty = models.ForeignKey(
        'specialties.Specialty',
        on_delete=models.PROTECT,
        related_name='doctors',
        help_text="Doctor's medical specialty"
    )
    
    license_number = models.CharField(
        max_length=50,
        unique=True,
        help_text="Medical license number"
    )
    
    phone_number = models.CharField(
        max_length=15,
        help_text="Contact phone number"
    )
    
    qualification = models.CharField(
        max_length=200,
        help_text="Academic qualifications (e.g., MD, MBBS, PhD)"
    )
    
    experience_years = models.PositiveIntegerField(
        default=0,
        help_text="Years of professional experience"
    )
    
    consultation_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        help_text="Consultation fee amount"
    )
    
    is_available = models.BooleanField(
        default=True,
        help_text="Whether doctor is currently accepting appointments"
    )
    
    bio = models.TextField(
        blank=True,
        help_text="Professional biography"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'doctors'
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
        ordering = ['user__first_name', 'user__last_name']
        indexes = [
            models.Index(fields=['specialty', 'is_available']),
        ]
    
    def __str__(self):
        return f"Dr. {self.user.get_full_name()} - {self.specialty.name}"
    
    @property
    def full_name(self):
        return f"Dr. {self.user.get_full_name()}" if self.user.get_full_name() else f"Dr. {self.user.username}"
