from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView, UpdateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from django.db.models import Q, Count
from datetime import datetime, timedelta

from apps.accounts.permissions import DoctorRequiredMixin
from apps.appointments.models import Appointment
from apps.appointments.services import AppointmentService
from .models import Doctor


class DoctorDashboardView(DoctorRequiredMixin, TemplateView):
    """Doctor dashboard showing schedule and appointments"""
    template_name = 'doctors/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get doctor profile
        doctor = get_object_or_404(Doctor, user=self.request.user)
        
        # Get today's appointments
        today_appointments = AppointmentService.get_today_appointments(doctor=doctor)
        
        # Get upcoming appointments (next 7 days, excluding today)
        upcoming_appointments = Appointment.objects.filter(
            doctor=doctor,
            appointment_date__gt=timezone.now().date(),
            appointment_date__lte=timezone.now().date() + timedelta(days=7)
        ).select_related('patient', 'patient__user').order_by('appointment_date', 'appointment_time')[:5]
        
        # Count upcoming appointments (all future)
        upcoming_count = Appointment.objects.filter(
            doctor=doctor,
            appointment_date__gt=timezone.now().date()
        ).count()
        
        context.update({
            'doctor': doctor,
            'today_appointments': today_appointments,
            'today_count': today_appointments.count(),
            'upcoming_appointments': upcoming_appointments,
            'upcoming_count': upcoming_count,
            'today': timezone.now(),
        })
        
        return context


class DoctorScheduleView(DoctorRequiredMixin, ListView):
    """Doctor's complete schedule view"""
    model = Appointment
    template_name = 'doctors/schedule.html'
    context_object_name = 'appointments'
    paginate_by = 20
    
    def get_queryset(self):
        # Get doctor profile
        doctor = get_object_or_404(Doctor, user=self.request.user)
        
        queryset = Appointment.objects.filter(
            doctor=doctor
        ).select_related('patient', 'patient__user').order_by('-appointment_date', '-appointment_time')
        
        # Filter by status
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        # Filter by date range
        date_filter = self.request.GET.get('date')
        today = timezone.now().date()
        
        if date_filter == 'today':
            queryset = queryset.filter(appointment_date=today)
        elif date_filter == 'upcoming':
            queryset = queryset.filter(appointment_date__gte=today)
        elif date_filter == 'past':
            queryset = queryset.filter(appointment_date__lt=today)
        elif date_filter == 'week':
            week_end = today + timedelta(days=7)
            queryset = queryset.filter(appointment_date__range=[today, week_end])
        
        # Search by patient name
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(patient__user__first_name__icontains=search) |
                Q(patient__user__last_name__icontains=search)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctor = get_object_or_404(Doctor, user=self.request.user)
        
        # Statistics
        today = timezone.now().date()
        context['stats'] = {
            'total': Appointment.objects.filter(doctor=doctor).count(),
            'today': Appointment.objects.filter(doctor=doctor, appointment_date=today).count(),
            'upcoming': Appointment.objects.filter(doctor=doctor, appointment_date__gte=today).count(),
            'pending': Appointment.objects.filter(doctor=doctor, status='PENDING').count(),
            'confirmed': Appointment.objects.filter(doctor=doctor, status='CONFIRMED').count(),
        }
        
        context['doctor'] = doctor
        return context


class DoctorAppointmentDetailView(DoctorRequiredMixin, DetailView):
    """View appointment details"""
    model = Appointment
    template_name = 'doctors/appointment_detail.html'
    context_object_name = 'appointment'
    
    def get_queryset(self):
        # Only allow doctor to see their own appointments
        doctor = get_object_or_404(Doctor, user=self.request.user)
        return Appointment.objects.filter(doctor=doctor).select_related(
            'patient', 'patient__user'
        )


class DoctorAppointmentUpdateView(DoctorRequiredMixin, UpdateView):
    """Update appointment status and add notes"""
    model = Appointment
    template_name = 'doctors/appointment_update.html'
    fields = ['status', 'notes']
    
    def get_queryset(self):
        # Only allow doctor to update their own appointments
        doctor = get_object_or_404(Doctor, user=self.request.user)
        return Appointment.objects.filter(doctor=doctor)
    
    def form_valid(self, form):
        messages.success(self.request, 'Appointment updated successfully')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('doctors:appointment_detail', kwargs={'pk': self.object.pk})
