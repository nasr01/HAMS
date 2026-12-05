"""
Permission mixins for role-based access control
"""
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """
    Base mixin for role-based access control.
    Subclasses should override allowed_roles.
    """
    allowed_roles = []
    
    def test_func(self):
        """Check if user has one of the allowed roles"""
        if not self.request.user.is_authenticated:
            return False
        
        # CRITICAL FIX: Force reload user from database to get fresh role data
        # This prevents stale cached user data from causing permission issues
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            fresh_user = User.objects.get(pk=self.request.user.pk)
            # Check role from fresh database query
            return fresh_user.role in self.allowed_roles
        except User.DoesNotExist:
            return False
    
    def handle_no_permission(self):
        """Redirect to appropriate dashboard or show error"""
        if self.request.user.is_authenticated:
            raise PermissionDenied("You do not have permission to access this page.")
        return super().handle_no_permission()


class AdminRequiredMixin(RoleRequiredMixin):
    """Require admin role"""
    allowed_roles = ['ADMIN']


class ReceptionistRequiredMixin(RoleRequiredMixin):
    """Require receptionist role"""
    allowed_roles = ['RECEPTIONIST']


class DoctorRequiredMixin(RoleRequiredMixin):
    """Require doctor role"""
    allowed_roles = ['DOCTOR']


class PatientRequiredMixin(RoleRequiredMixin):
    """Require patient role"""
    allowed_roles = ['PATIENT']


class AdminOrReceptionistRequiredMixin(RoleRequiredMixin):
    """Require admin or receptionist role"""
    allowed_roles = ['ADMIN', 'RECEPTIONIST']


class StaffRequiredMixin(RoleRequiredMixin):
    """Require any staff role (Admin, Receptionist, or Doctor)"""
    allowed_roles = ['ADMIN', 'RECEPTIONIST', 'DOCTOR']
