from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import TemplateView, ListView, DetailView
from django.utils import timezone
from django.http import JsonResponse
from apps.accounts.permissions import PatientRequiredMixin
from apps.appointments.models import Appointment
from apps.appointments.services import AppointmentService
from apps.appointments.forms import PatientAppointmentBookingForm
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty
from .models import Patient


class PatientDashboardView(PatientRequiredMixin, TemplateView):
    """Patient dashboard showing upcoming appointments and quick stats"""
    template_name = 'patients/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get patient profile
        patient = get_object_or_404(Patient, user=self.request.user)
        
        # Get next upcoming appointment
        next_appointment = Appointment.objects.filter(
            patient=patient,
            appointment_date__gte=timezone.now().date(),
            status__in=[Appointment.Status.PENDING, Appointment.Status.CONFIRMED]
        ).select_related('doctor', 'doctor__specialty').order_by('appointment_date', 'appointment_time').first()
        
        # Get recent appointments (last 5)
        recent_appointments = Appointment.objects.filter(
            patient=patient
        ).select_related('doctor', 'doctor__specialty').order_by('-appointment_date', '-appointment_time')[:5]
        
        context.update({
            'patient': patient,
            'next_appointment': next_appointment,
            'recent_appointments': recent_appointments,
            'today': timezone.now(),
        })
        
        return context


class PatientAppointmentsListView(PatientRequiredMixin, ListView):
    """List all appointments for the logged-in patient"""
    template_name = 'patients/appointments_list.html'
    context_object_name = 'appointments'
    paginate_by = 10
    
    def get_queryset(self):
        patient = get_object_or_404(Patient, user=self.request.user)
        return Appointment.objects.filter(
            patient=patient
        ).select_related('doctor', 'doctor__specialty', 'doctor__user').order_by('-appointment_date', '-appointment_time')


class PatientBookAppointmentView(PatientRequiredMixin, TemplateView):
    """Multi-step appointment booking view for patients"""
    template_name = 'patients/book_appointment.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        step = self.request.GET.get('step', '1')
        specialty_id = self.request.GET.get('specialty')
        doctor_id = self.request.GET.get('doctor')
        appointment_date = self.request.GET.get('date')
        
        context['step'] = step
        context['specialties'] = Specialty.objects.all()
        
        if specialty_id:
            context['selected_specialty'] = get_object_or_404(Specialty, pk=specialty_id)
            context['doctors'] = Doctor.objects.filter(
                specialty_id=specialty_id,
                is_available=True
            ).select_related('user', 'specialty')
        
        if doctor_id:
            context['selected_doctor'] = get_object_or_404(Doctor, pk=doctor_id)
        
        if appointment_date and doctor_id:
            from datetime import datetime
            date_obj = datetime.strptime(appointment_date, '%Y-%m-%d').date()
            doctor = get_object_or_404(Doctor, pk=doctor_id)
            available_slots = AppointmentService.get_available_time_slots(doctor, date_obj)
            # Convert time objects to dict with both display and value formats
            slots_data = []
            for slot in available_slots:
                slots_data.append({
                    'value': slot.strftime('%H:%M:%S'),
                    'display': slot.strftime('%I:%M %p')
                })
            context['available_slots'] = slots_data
            context['selected_date'] = date_obj
        
        return context
    
    def post(self, request, *args, **kwargs):
        """Handle appointment booking submission"""
        patient = get_object_or_404(Patient, user=request.user)
        
        doctor_id = request.POST.get('doctor')
        appointment_date = request.POST.get('appointment_date')
        appointment_time = request.POST.get('appointment_time')
        notes = request.POST.get('notes', '')
        
        if not all([doctor_id, appointment_date, appointment_time]):
            messages.error(request, "All fields are required")
            return redirect('patients:book_appointment')
        
        from datetime import datetime
        doctor = get_object_or_404(Doctor, pk=doctor_id)
        date_obj = datetime.strptime(appointment_date, '%Y-%m-%d').date()
        time_obj = datetime.strptime(appointment_time, '%H:%M:%S').time()
        
        # Create appointment using service
        appointment, error = AppointmentService.create_appointment(
            patient=patient,
            doctor=doctor,
            appointment_date=date_obj,
            appointment_time=time_obj,
            created_by=request.user,
            notes=notes,
            status=Appointment.Status.PENDING
        )
        
        if appointment:
            messages.success(request, f"Appointment booked successfully with {doctor.full_name} on {date_obj}")
            return redirect('patients:appointments_list')
        else:
            messages.error(request, f"Failed to book appointment: {error}")
            return redirect('patients:book_appointment')


@login_required
def cancel_appointment_view(request, appointment_id):
    """Cancel an appointment"""
    if not request.user.is_patient:
        messages.error(request, "Only patients can cancel appointments")
        return redirect('accounts:dashboard_redirect')
    
    patient = get_object_or_404(Patient, user=request.user)
    appointment = get_object_or_404(Appointment, pk=appointment_id, patient=patient)
    
    if request.method == 'POST':
        success, error = AppointmentService.cancel_appointment(appointment, cancelled_by=request.user)
        
        if success:
            messages.success(request, "Appointment cancelled successfully")
        else:
            messages.error(request, f"Cannot cancel appointment: {error}")
        
        return redirect('patients:appointments_list')
    
    return render(request, 'patients/cancel_appointment.html', {'appointment': appointment})



class PatientAppointmentDetailView(PatientRequiredMixin, DetailView):
    """View appointment details - patients can only view their own appointments"""
    model = Appointment
    template_name = 'patients/appointment_detail.html'
    context_object_name = 'appointment'
    
    def get_queryset(self):
        """Ensure patient can only access their own appointments"""
        patient = get_object_or_404(Patient, user=self.request.user)
        return Appointment.objects.filter(patient=patient).select_related(
            'doctor', 'doctor__user', 'doctor__specialty'
        )
