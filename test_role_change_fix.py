"""
Manual test script to verify admin role change fix
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import Client, RequestFactory
from django.contrib.auth import get_user_model
from apps.accounts.permissions import AdminRequiredMixin

User = get_user_model()

def test_permission_check_with_fresh_user():
    """Test that permission check always uses fresh user data from database"""
    
    # Create test users
    admin = User.objects.create_user(
        username='test_admin',
        password='testpass123',
        email='admin@test.com',
        role='ADMIN',
        first_name='Admin',
        last_name='User'
    )
    
    patient = User.objects.create_user(
        username='test_patient',
        password='testpass123',
        email='patient@test.com',
        role='PATIENT',
        first_name='Patient',
        last_name='User'
    )
    
    print(f"✓ Created admin: {admin.username} (role={admin.role})")
    print(f"✓ Created patient: {patient.username} (role={patient.role})")
    print()
    
    # Simulate admin login
    client = Client()
    login_success = client.login(username='test_admin', password='testpass123')
    print(f"{'✓' if login_success else '✗'} Admin login: {login_success}")
    
    # Check admin can access admin pages
    response = client.get('/admin_dashboard/users/')
    print(f"{'✓' if response.status_code == 200 else '✗'} Admin access to users list: {response.status_code}")
    print()
    
    # Simulate changing patient role to DOCTOR
    print(f"Changing {patient.username} role from {patient.role} to DOCTOR...")
    patient.role = 'DOCTOR'
    patient.save()
    patient.refresh_from_db()
    print(f"✓ Patient role changed to: {patient.role}")
    print()
    
    # Verify admin still has access (this was the bug)
    response = client.get('/admin_dashboard/users/')
    print(f"{'✓' if response.status_code == 200 else '✗'} Admin STILL has access to users list: {response.status_code}")
    
    # Verify admin role wasn't affected
    admin.refresh_from_db()
    print(f"✓ Admin role is still: {admin.role}")
    print()
    
    # Test the permission mixin directly
    factory = RequestFactory()
    request = factory.get('/admin_dashboard/users/')
    request.user = admin
    
    class TestView(AdminRequiredMixin):
        pass
    
    view = TestView()
    view.request = request
    
    # This should return True (admin has permission)
    has_permission = view.test_func()
    print(f"{'✓' if has_permission else '✗'} Direct permission check (before cache issue): {has_permission}")
    
    # Simulate cached user object (the bug scenario)
    # Create a stale user object with wrong role
    class StaleUser:
        def __init__(self, pk, role):
            self.pk = pk
            self.role = role
            self.is_authenticated = True
    
    stale_admin = StaleUser(admin.pk, 'DOCTOR')  # Simulate cached admin with wrong role
    request.user = stale_admin
    view.request = request
    
    # With the fix, this should STILL return True because test_func queries the database
    has_permission_with_fix = view.test_func()
    print(f"{'✓' if has_permission_with_fix else '✗'} Permission check with stale cache (should be True with fix): {has_permission_with_fix}")
    print()
    
    # Cleanup
    admin.delete()
    patient.delete()
    
    print("=" * 60)
    if has_permission_with_fix:
        print("✓ FIX VERIFIED: Permission check always uses fresh database query")
    else:
        print("✗ FIX FAILED: Permission check still uses cached user data")
    print("=" * 60)

if __name__ == '__main__':
    test_permission_check_with_fresh_user()
