"""
Manual test script to verify admin can edit user roles without being redirected
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.patients.models import Patient
from django.test import Client

User = get_user_model()

def test_admin_edit_user_role():
    """Test that admin stays on admin dashboard when editing user roles"""
    
    # Create test users
    admin = User.objects.create_user(
        username='test_admin',
        password='testpass123',
        email='admin@test.com',
        role='ADMIN'
    )
    
    patient = User.objects.create_user(
        username='test_patient',
        password='testpass123',
        email='patient@test.com',
        role='PATIENT',
        first_name='John',
        last_name='Doe'
    )
    
    # Create patient profile
    Patient.objects.create(
        user=patient,
        date_of_birth='1990-01-01',
        phone_number='1234567890'
    )
    
    # Login as admin
    client = Client(HTTP_HOST='testserver')
    client.login(username='test_admin', password='testpass123')
    
    print("=" * 60)
    print("TEST: Admin editing user role from PATIENT to DOCTOR")
    print("=" * 60)
    
    # Edit patient role to doctor
    response = client.post(
        f'/admin/users/{patient.id}/edit/',
        {
            'username': 'test_patient',
            'email': 'patient@test.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'role': 'DOCTOR',
            'is_active': True,
            'phone_number': '1234567890'
        },
        follow=False,  # Don't follow redirects
        HTTP_HOST='testserver'
    )
    
    print(f"\nResponse Status Code: {response.status_code}")
    print(f"Response URL (redirect): {response.url if hasattr(response, 'url') else 'No redirect'}")
    
    # Check if admin is redirected to users list (correct behavior)
    if response.status_code == 302:  # Redirect
        if '/admin/users/' in response.url and 'edit' not in response.url:
            print("✅ SUCCESS: Admin redirected to users list")
            print(f"   Redirect URL: {response.url}")
        elif '/doctors/dashboard' in response.url:
            print("❌ FAIL: Admin redirected to doctor dashboard (BUG!)")
            print(f"   Redirect URL: {response.url}")
        elif '/patients/dashboard' in response.url:
            print("❌ FAIL: Admin redirected to patient dashboard (BUG!)")
            print(f"   Redirect URL: {response.url}")
        else:
            print(f"⚠️  UNEXPECTED: Admin redirected to: {response.url}")
    else:
        print(f"⚠️  UNEXPECTED: Response code {response.status_code}")
    
    # Verify user role was actually changed
    patient.refresh_from_db()
    print(f"\nUser role after edit: {patient.role}")
    
    if patient.role == 'DOCTOR':
        print("✅ User role successfully changed to DOCTOR")
    else:
        print(f"❌ User role NOT changed (still {patient.role})")
    
    # Cleanup
    admin.delete()
    patient.delete()
    
    print("\n" + "=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)

if __name__ == '__main__':
    test_admin_edit_user_role()
