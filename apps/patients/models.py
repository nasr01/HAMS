from django.db import models
from django.conf import settings


class Patient(models.Model):
    """
    Patient model with one-to-one relationship to User.
    Stores patient-specific medical information.
    """
    
    class Gender(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'
        OTHER = 'O', 'Other'
    
    class BloodGroup(models.TextChoices):
        A_POSITIVE = 'A+', 'A+'
        A_NEGATIVE = 'A-', 'A-'
        B_POSITIVE = 'B+', 'B+'
        B_NEGATIVE = 'B-', 'B-'
        AB_POSITIVE = 'AB+', 'AB+'
        AB_NEGATIVE = 'AB-', 'AB-'
        O_POSITIVE = 'O+', 'O+'
        O_NEGATIVE = 'O-', 'O-'
    
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='patient_profile',
        help_text="Associated user account"
    )
    
    date_of_birth = models.DateField(
        help_text="Patient's date of birth"
    )
    
    gender = models.CharField(
        max_length=1,
        choices=Gender.choices,
        help_text="Patient's gender"
    )
    
    phone_number = models.CharField(
        max_length=15,
        help_text="Contact phone number"
    )
    
    address = models.TextField(
        help_text="Residential address"
    )
    
    blood_group = models.CharField(
        max_length=3,
        choices=BloodGroup.choices,
        blank=True,
        help_text="Blood group"
    )
    
    medical_history = models.TextField(
        blank=True,
        help_text="Relevant medical history"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'patients'
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - Patient"
    
    @property
    def full_name(self):
        return self.user.get_full_name() or self.user.username
    
    @property
    def age(self):
        """Calculate patient's age"""
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )
