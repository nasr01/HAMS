from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import UserLoginForm, PatientRegistrationForm
from .models import User


class UserLoginView(LoginView):
    """Custom login view"""
    form_class = UserLoginForm
    template_name = 'accounts/login.html'
    
    def get_success_url(self):
        """Redirect based on user role"""
        user = self.request.user
        if user.is_admin:
            return reverse_lazy('admin_dashboard:dashboard')
        elif user.is_receptionist:
            return reverse_lazy('receptionist:dashboard')
        elif user.is_doctor:
            return reverse_lazy('doctors:dashboard')
        elif user.is_patient:
            return reverse_lazy('patients:dashboard')
        return reverse_lazy('home')


class PatientRegistrationView(CreateView):
    """Patient registration view"""
    form_class = PatientRegistrationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('accounts:login')
    
    def form_valid(self, form):
        """Auto-login after registration"""
        response = super().form_valid(form)
        messages.success(self.request, 'Registration successful! Please log in.')
        return response


@login_required
def dashboard_redirect(request):
    """Redirect to appropriate dashboard based on user role"""
    user = request.user
    if user.is_admin:
        return redirect('admin_dashboard:dashboard')
    elif user.is_receptionist:
        return redirect('receptionist:dashboard')
    elif user.is_doctor:
        return redirect('doctors:dashboard')
    elif user.is_patient:
        return redirect('patients:dashboard')
    return redirect('accounts:login')


@login_required
def user_logout(request):
    """Logout view"""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('accounts:login')
