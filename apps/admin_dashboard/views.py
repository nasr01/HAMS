"""
Views for admin dashboard
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy, reverse
from django.db.models import Q, Count
from django.utils import timezone

from apps.accounts.permissions import AdminRequiredMixin
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty
from apps.patients.models import Patient
from apps.appointments.models import Appointment
from .forms import DoctorForm, SpecialtyForm, UserEditForm, UserCreateForm

User = get_user_model()


class AdminDashboardView(AdminRequiredMixin, TemplateView):
    """Admin dashboard showing statistics and recent appointments"""
    template_name = 'admin_dashboard/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get statistics
        stats = {
            'total_doctors': Doctor.objects.count(),
            'total_patients': Patient.objects.count(),
            'total_appointments': Appointment.objects.count(),
            'today_appointments': Appointment.objects.filter(
                appointment_date=timezone.now().date()
            ).count(),
        }
        
        # Get recent appointments
        recent_appointments = Appointment.objects.select_related(
            'patient', 'patient__user', 'doctor', 'doctor__user', 'doctor__specialty'
        ).order_by('-created_at')[:6]
        
        context.update({
            'stats': stats,
            'recent_appointments': recent_appointments,
            'today': timezone.now(),
        })
        
        return context


# Doctor Management Views

class AdminDoctorsListView(AdminRequiredMixin, ListView):
    """List all doctors"""
    model = Doctor
    template_name = 'admin_dashboard/doctors_list.html'
    context_object_name = 'doctors'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Doctor.objects.select_related('user', 'specialty').order_by('user__last_name', 'user__first_name')
        
        # Search functionality
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(user__first_name__icontains=search_query) |
                Q(user__last_name__icontains=search_query) |
                Q(user__username__icontains=search_query) |
                Q(specialty__name__icontains=search_query) |
                Q(license_number__icontains=search_query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context


class AdminDoctorCreateView(AdminRequiredMixin, CreateView):
    """Create new doctor"""
    model = Doctor
    form_class = DoctorForm
    template_name = 'admin_dashboard/doctor_form.html'
    success_url = reverse_lazy('admin_dashboard:doctors_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Doctor created successfully')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below')
        return super().form_invalid(form)


class AdminDoctorUpdateView(AdminRequiredMixin, UpdateView):
    """Update doctor information"""
    model = Doctor
    form_class = DoctorForm
    template_name = 'admin_dashboard/doctor_form.html'
    success_url = reverse_lazy('admin_dashboard:doctors_list')
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance_user'] = self.object.user
        return kwargs
    
    def form_valid(self, form):
        messages.success(self.request, 'Doctor updated successfully')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below')
        return super().form_invalid(form)


class AdminDoctorDetailView(AdminRequiredMixin, DetailView):
    """View doctor details"""
    model = Doctor
    template_name = 'admin_dashboard/doctor_detail.html'
    context_object_name = 'doctor'
    
    def get_queryset(self):
        return Doctor.objects.select_related('user', 'specialty')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Get doctor's appointments count
        context['appointments_count'] = Appointment.objects.filter(doctor=self.object).count()
        context['upcoming_appointments'] = Appointment.objects.filter(
            doctor=self.object,
            appointment_date__gte=timezone.now().date()
        ).count()
        return context


class AdminDoctorDeleteView(AdminRequiredMixin, DeleteView):
    """Delete or deactivate doctor"""
    model = Doctor
    template_name = 'admin_dashboard/doctor_confirm_delete.html'
    success_url = reverse_lazy('admin_dashboard:doctors_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Check if doctor has appointments
        context['has_appointments'] = Appointment.objects.filter(doctor=self.object).exists()
        context['appointments_count'] = Appointment.objects.filter(doctor=self.object).count()
        return context
    
    def post(self, request, *args, **kwargs):
        """Override post to handle the delete logic"""
        return self.delete(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        
        # Check if doctor has appointments
        has_appointments = Appointment.objects.filter(doctor=self.object).exists()
        
        if has_appointments:
            # Instead of deleting, deactivate
            self.object.is_available = False
            self.object.user.is_active = False
            self.object.user.save()
            self.object.save()
            messages.warning(request, f'Doctor {self.object.full_name} has been deactivated (has existing appointments)')
            return redirect(self.success_url)
        else:
            # Safe to delete
            doctor_name = self.object.full_name
            user = self.object.user
            # Delete user (will cascade to doctor via OneToOne)
            user.delete()
            messages.success(request, f'Doctor {doctor_name} deleted successfully')
            return redirect(self.success_url)


# Specialty Management Views

class AdminSpecialtiesListView(AdminRequiredMixin, ListView):
    """List all specialties"""
    model = Specialty
    template_name = 'admin_dashboard/specialties_list.html'
    context_object_name = 'specialties'
    paginate_by = 20
    
    def get_queryset(self):
        return Specialty.objects.annotate(doctors_count=Count('doctors')).order_by('name')


class AdminSpecialtyCreateView(AdminRequiredMixin, CreateView):
    """Create new specialty"""
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'admin_dashboard/specialty_form.html'
    success_url = reverse_lazy('admin_dashboard:specialties_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Specialty created successfully')
        return super().form_valid(form)


class AdminSpecialtyUpdateView(AdminRequiredMixin, UpdateView):
    """Update specialty information"""
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'admin_dashboard/specialty_form.html'
    success_url = reverse_lazy('admin_dashboard:specialties_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Specialty updated successfully')
        return super().form_valid(form)


class AdminSpecialtyDeleteView(AdminRequiredMixin, DeleteView):
    """Delete specialty"""
    model = Specialty
    template_name = 'admin_dashboard/specialty_confirm_delete.html'
    success_url = reverse_lazy('admin_dashboard:specialties_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        doctors = Doctor.objects.filter(specialty=self.object)
        context['has_doctors'] = doctors.exists()
        context['doctor_count'] = doctors.count()
        context['doctors'] = doctors
        return context
    
    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        
        # Check if specialty has doctors
        if Doctor.objects.filter(specialty=self.object).exists():
            messages.error(request, f'Cannot delete specialty "{self.object.name}" - it has assigned doctors')
            return redirect(self.success_url)
        
        specialty_name = self.object.name
        self.object.delete()
        messages.success(request, f'Specialty "{specialty_name}" deleted successfully')
        return redirect(self.success_url)


# User Management Views

class AdminUsersListView(AdminRequiredMixin, ListView):
    """List all users with filtering options"""
    model = User
    template_name = 'admin_dashboard/users_list.html'
    context_object_name = 'users'
    paginate_by = 20
    
    def get_queryset(self):
        """Get users with filtering and search"""
        queryset = User.objects.all().order_by('role', 'last_name', 'first_name')
        
        # Filter by role
        role_filter = self.request.GET.get('role', '')
        if role_filter:
            queryset = queryset.filter(role=role_filter)
        
        # Filter by status (active/inactive)
        status_filter = self.request.GET.get('status', '')
        if status_filter == 'active':
            queryset = queryset.filter(is_active=True)
        elif status_filter == 'inactive':
            queryset = queryset.filter(is_active=False)
        
        # Search by name, email, or username
        search_query = self.request.GET.get('search', '').strip()
        if search_query:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(username__icontains=search_query) |
                Q(email__icontains=search_query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['role_filter'] = self.request.GET.get('role', '')
        context['status_filter'] = self.request.GET.get('status', '')
        context['roles'] = User.Role.choices
        
        # Statistics
        context['total_users'] = User.objects.count()
        context['active_users'] = User.objects.filter(is_active=True).count()
        context['inactive_users'] = User.objects.filter(is_active=False).count()
        
        return context


class AdminUserCreateView(AdminRequiredMixin, CreateView):
    """Create new user"""
    model = User
    form_class = UserCreateForm
    template_name = 'admin_dashboard/user_create.html'
    success_url = reverse_lazy('admin_dashboard:users_list')
    
    def form_valid(self, form):
        """Save new user"""
        user = form.save()
        messages.success(
            self.request, 
            f'User "{user.username}" created successfully as {user.get_role_display()}'
        )
        return HttpResponseRedirect(self.success_url)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below')
        return super().form_invalid(form)


class AdminUserUpdateView(AdminRequiredMixin, UpdateView):
    """Update existing user information"""
    model = User
    form_class = UserEditForm
    template_name = 'admin_dashboard/user_edit.html'
    success_url = reverse_lazy('admin_dashboard:users_list')

    def get_form_kwargs(self):
        """Pass current admin user to form"""
        kwargs = super().get_form_kwargs()
        kwargs['request_user'] = self.request.user
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_self_edit'] = self.object.pk == self.request.user.pk
        return context

    def form_valid(self, form):
        """
        Save the edited user and redirect the admin back to the users list.

        Key points:
        - We capture the admin's PK BEFORE saving anything.
        - We call form.save() which only touches the *edited* user's row.
        - We never touch request.user, the session, or the auth hash.
        - We return an explicit HttpResponseRedirect so Django never calls
          super().form_valid(), which would call self.get_success_url() and
          could trigger unexpected session behaviour on some Django versions.
        """
        admin_pk = self.request.user.pk   # remember who the real admin is
        is_self_edit = self.object.pk == admin_pk

        # Save only the target user – does NOT affect request.user
        edited_user = form.save()

        if is_self_edit:
            # Admin edited their own profile; keep their session alive
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(self.request, edited_user)
            messages.success(self.request, 'Your account updated successfully')
        else:
            messages.success(
                self.request,
                f'User "{edited_user.username}" updated successfully'
            )

        # Always land back on the admin users list, never on the edited user's dashboard
        return HttpResponseRedirect(reverse('admin_dashboard:users_list'))


class AdminUserDetailView(AdminRequiredMixin, DetailView):
    """View detailed user information"""
    model = User
    template_name = 'admin_dashboard/user_detail.html'
    context_object_name = 'user_obj'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.object
        
        # Get related data based on role
        if user.is_patient and hasattr(user, 'patient_profile'):
            context['patient_profile'] = user.patient_profile
            context['appointments'] = Appointment.objects.filter(
                patient=user.patient_profile
            ).select_related('doctor', 'doctor__user', 'doctor__specialty').order_by('-appointment_date')[:10]
        
        elif user.is_doctor and hasattr(user, 'doctor_profile'):
            context['doctor_profile'] = user.doctor_profile
            context['appointments'] = Appointment.objects.filter(
                doctor=user.doctor_profile
            ).select_related('patient', 'patient__user').order_by('-appointment_date')[:10]
        
        return context


# Appointments Management (reuse receptionist views with admin permissions)

class AdminAppointmentsListView(AdminRequiredMixin, ListView):
    """List all appointments"""
    model = Appointment
    template_name = 'admin_dashboard/appointments_list.html'
    context_object_name = 'appointments'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = Appointment.objects.select_related(
            'patient', 'patient__user', 'doctor', 'doctor__user', 'doctor__specialty'
        ).order_by('-appointment_date', '-appointment_time')
        
        # Filter by status
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        # Filter by doctor
        doctor_id = self.request.GET.get('doctor')
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        
        # Filter by date
        date_filter = self.request.GET.get('date')
        if date_filter == 'today':
            queryset = queryset.filter(appointment_date=timezone.now().date())
        elif date_filter == 'week':
            today = timezone.now().date()
            week_end = today + timezone.timedelta(days=7)
            queryset = queryset.filter(appointment_date__range=[today, week_end])
        elif date_filter == 'month':
            today = timezone.now().date()
            queryset = queryset.filter(appointment_date__year=today.year, appointment_date__month=today.month)
        
        # Search by patient name
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(
                Q(patient__user__first_name__icontains=search_query) |
                Q(patient__user__last_name__icontains=search_query)
            )
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['doctors'] = Doctor.objects.select_related('user').filter(is_available=True)
        context['statuses'] = Appointment.Status.choices
        return context
