"""
Forms for appointment management
"""
from django import forms
from django.core.exceptions import ValidationError
from .models import Appointment
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty
from apps.patients.models import Patient
from datetime import date, timedelta


class PatientAppointmentBookingForm(forms.Form):
    """Multi-step appointment booking form for patients"""
    
    specialty = forms.ModelChoiceField(
        queryset=Specialty.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Select Specialty",
        empty_label="Choose a specialty"
    )
    
    doctor = forms.ModelChoiceField(
        queryset=Doctor.objects.none(),  # Will be populated dynamically
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Select Doctor",
        empty_label="Choose a doctor"
    )
    
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="Select Date"
    )
    
    appointment_time = forms.TimeField(
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Select Time Slot"
    )
    
    notes = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Any special notes or reason for visit (optional)'
        }),
        required=False,
        label="Notes"
    )
    
    def __init__(self, *args, **kwargs):
        specialty_id = kwargs.pop('specialty_id', None)
        doctor_id = kwargs.pop('doctor_id', None)
        appointment_date = kwargs.pop('appointment_date', None)
        available_slots = kwargs.pop('available_slots', [])
        
        super().__init__(*args, **kwargs)
        
        # Update doctor queryset based on specialty
        if specialty_id:
            self.fields['doctor'].queryset = Doctor.objects.filter(
                specialty_id=specialty_id,
                is_available=True
            ).select_related('user', 'specialty')
        
        # Update time slot choices based on available slots
        if available_slots:
            self.fields['appointment_time'].widget = forms.Select(
                choices=[(slot, slot.strftime('%I:%M %p')) for slot in available_slots],
                attrs={'class': 'form-control'}
            )
    
    def clean_appointment_date(self):
        """Validate appointment date is in the future"""
        appointment_date = self.cleaned_data.get('appointment_date')
        if appointment_date and appointment_date < date.today():
            raise ValidationError("Cannot book appointment in the past")
        
        # Optionally, limit how far in advance appointments can be booked
        max_advance_days = 90
        if appointment_date and appointment_date > date.today() + timedelta(days=max_advance_days):
            raise ValidationError(f"Cannot book appointments more than {max_advance_days} days in advance")
        
        return appointment_date


class ReceptionistAppointmentForm(forms.ModelForm):
    """Form for receptionist to create appointments"""
    
    patient = forms.ModelChoiceField(
        queryset=Patient.objects.select_related('user').all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Patient",
        empty_label="Choose a patient"
    )
    
    doctor = forms.ModelChoiceField(
        queryset=Doctor.objects.select_related('user', 'specialty').filter(is_available=True),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Doctor",
        empty_label="Choose a doctor"
    )
    
    appointment_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="Appointment Date"
    )
    
    appointment_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
        label="Appointment Time"
    )
    
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'status', 'notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Additional notes'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        available_slots = kwargs.pop('available_slots', None)
        super().__init__(*args, **kwargs)
        
        if available_slots:
            self.fields['appointment_time'].widget = forms.Select(
                choices=[(slot, slot.strftime('%I:%M %p')) for slot in available_slots],
                attrs={'class': 'form-control'}
            )


class AppointmentStatusUpdateForm(forms.ModelForm):
    """Form for updating appointment status"""
    
    class Meta:
        model = Appointment
        fields = ['status', 'notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }
