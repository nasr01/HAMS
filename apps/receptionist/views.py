"""
Views for receptionist functionality
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import TemplateView, ListView, DetailView, CreateView
from django.utils import timezone
from django.db.models import Q
from datetime import datetime

from apps.accounts.permissions import ReceptionistRequiredMixin, AdminOrReceptionistRequiredMixin
from apps.appointments.models import Appointment
from apps.appointments.services import AppointmentService
from apps.appointments.forms import ReceptionistAppointmentForm
from apps.patients.models import Patient
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty


class ReceptionistDashboardView(ReceptionistRequiredMixin, TemplateView):
    """Receptionist dashboard showing today's appointments and statistics"""
    template_name = 'receptionist/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        today = timezone.now().date()
        
        # Get today's appointments
        today_appointments = Appointment.objects.filter(
            appointment_date=today
        ).select_related('patient', 'patient__user', 'doctor', 'doctor__user', 'doctor__specialty').order_by('appointment_time')
        
        # Get statistics
        stats = {
            'today_count': today_appointments.count(),
            'pending_count': Appointment.objects.filter(status=Appointment.Status.PENDING).count(),
            'total_patients': Patient.objects.count(),
        }
        
        context.update({
            'today_appointments': today_appointments,
            'stats': stats,
            'today': timezone.now(),
        })
        
        return context


class ReceptionistAppointmentsListView(AdminOrReceptionistRequiredMixin, ListView):
    """List all appointments with filtering options"""
    template_name = 'receptionist/appointments_list.html'
    context_object_name = 'appointments'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Appointment.objects.select_related(
            'patient', 'patient__user', 'doctor', 'doctor__user', 'doctor__specialty'
        ).order_by('-appointment_date', '-appointment_time')
        
        # Filter by date
        date_filter = self.request.GET.get('date')
        if date_filter:
            try:
                filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
                queryset = queryset.filter(appointment_date=filter_date)
            except ValueError:
                pass
        
        # Filter by doctor
        doctor_id = self.request.GET.get('doctor')
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        
        # Filter by status
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['doctors'] = Doctor.objects.select_related('user', 'specialty').filter(is_available=True)
        context['statuses'] = Appointment.Status.choices
        context['selected_date'] = self.request.GET.get('date', '')
        context['selected_doctor'] = self.request.GET.get('doctor', '')
        context['selected_status'] = self.request.GET.get('status', '')
        return context


class ReceptionistCreateAppointmentView(ReceptionistRequiredMixin, TemplateView):
    """Create appointment for a patient"""
    template_name = 'receptionist/create_appointment.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        patient_id = self.request.GET.get('patient')
        specialty_id = self.request.GET.get('specialty')
        doctor_id = self.request.GET.get('doctor')
        appointment_date = self.request.GET.get('date')
        
        context['patients'] = Patient.objects.select_related('user').all().order_by('user__last_name', 'user__first_name')
        context['specialties'] = Specialty.objects.all()
        context['statuses'] = Appointment.Status.choices
        
        if patient_id:
            try:
                context['selected_patient_id'] = int(patient_id)
            except ValueError:
                pass
        
        if specialty_id:
            context['selected_specialty'] = get_object_or_404(Specialty, pk=specialty_id)
            context['doctors'] = Doctor.objects.filter(
                specialty_id=specialty_id,
                is_available=True
            ).select_related('user', 'specialty')
        
        if doctor_id:
            context['selected_doctor'] = get_object_or_404(Doctor, pk=doctor_id)
        
        if appointment_date and doctor_id:
            try:
                date_obj = datetime.strptime(appointment_date, '%Y-%m-%d').date()
                doctor = get_object_or_404(Doctor, pk=doctor_id)
                available_slots = AppointmentService.get_available_time_slots(doctor, date_obj)
                context['available_slots'] = available_slots
                context['selected_date'] = date_obj
            except ValueError:
                pass
        
        return context
    
    def post(self, request, *args, **kwargs):
        """Handle appointment creation"""
        patient_id = request.POST.get('patient')
        doctor_id = request.POST.get('doctor')
        appointment_date = request.POST.get('appointment_date')
        appointment_time = request.POST.get('appointment_time')
        status = request.POST.get('status', Appointment.Status.PENDING)
        notes = request.POST.get('notes', '')
        
        if not all([patient_id, doctor_id, appointment_date, appointment_time]):
            messages.error(request, "All fields are required")
            return redirect('receptionist:create_appointment')
        
        try:
            patient = get_object_or_404(Patient, pk=patient_id)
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
                status=status
            )
            
            if appointment:
                messages.success(request, f"Appointment created successfully for {patient.full_name} with {doctor.full_name}")
                return redirect('receptionist:dashboard')
            else:
                messages.error(request, f"Failed to create appointment: {error}")
                return redirect('receptionist:create_appointment')
        
        except Exception as e:
            messages.error(request, f"Error creating appointment: {str(e)}")
            return redirect('receptionist:create_appointment')


class ReceptionistPatientsListView(AdminOrReceptionistRequiredMixin, ListView):
    """List all patients with search functionality"""
    template_name = 'receptionist/patients_list.html'
    context_object_name = 'patients'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Patient.objects.select_related('user').order_by('user__last_name', 'user__first_name')
        
        # Search functionality
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search_query) |
                Q(user__last_name__icontains=search_query) |
                Q(user__username__icontains=search_query) |
                Q(user__email__icontains=search_query) |
                Q(phone_number__icontains=search_query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class ReceptionistPatientDetailView(AdminOrReceptionistRequiredMixin, DetailView):
    """View patient details and appointment history"""
    model = Patient
    template_name = 'receptionist/patient_detail.html'
    context_object_name = 'patient'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get patient's appointments
        appointments = Appointment.objects.filter(
            patient=self.object
        ).select_related('doctor', 'doctor__user', 'doctor__specialty').order_by('-appointment_date', '-appointment_time')
        
        context['appointments'] = appointments
        return context


class ReceptionistAppointmentDetailView(AdminOrReceptionistRequiredMixin, DetailView):
    """View and update appointment details"""
    model = Appointment
    template_name = 'receptionist/appointment_detail.html'
    context_object_name = 'appointment'
    
    def get_queryset(self):
        return Appointment.objects.select_related(
            'patient', 'patient__user', 'doctor', 'doctor__user', 'doctor__specialty', 'created_by'
        )


@login_required
def update_appointment_status(request, appointment_id):
    """Update appointment status"""
    if not (request.user.is_receptionist or request.user.is_admin):
        messages.error(request, "You don't have permission to perform this action")
        return redirect('accounts:dashboard_redirect')
    
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        notes = request.POST.get('notes', appointment.notes)
        
        if new_status in dict(Appointment.Status.choices):
            appointment.status = new_status
            appointment.notes = notes
            appointment.save()
            messages.success(request, f"Appointment status updated to {appointment.get_status_display()}")
        else:
            messages.error(request, "Invalid status")
        
        return redirect('receptionist:appointment_detail', pk=appointment_id)
    
    return redirect('receptionist:appointments_list')
