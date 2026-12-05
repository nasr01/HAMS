"""
Tests for administrator dashboard functionality
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import date, time, timedelta

from apps.patients.models import Patient
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty
from apps.appointments.models import Appointment

User = get_user_model()


class AdminDashboardAccessTestCase(TestCase):
    """Test administrator dashboard access control"""
    
    def setUp(self):
        """Set up test data"""
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='admin.test',
            password='testpass123',
            first_name='Admin',
            last_name='User',
            email='admin@test.com',
            role=User.Role.ADMIN
        )
        
        # Create patient user
        self.patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            first_name='Patient',
            last_name='User',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        
        self.client = Client()
    
    def test_admin_can_access_dashboard(self):
        """Test that admin can access admin dashboard"""
        self.client.login(username='admin.test', password='testpass123')
        response = self.client.get(reverse('admin_dashboard:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Admin Dashboard')
    
    def test_non_admin_cannot_access_dashboard(self):
        """Test that non-admin users cannot access admin dashboard"""
        self.client.login(username='patient.test', password='testpass123')
        response = self.client.get(reverse('admin_dashboard:dashboard'))
        self.assertIn(response.status_code, [302, 403])
    
    def test_unauthenticated_redirected_to_login(self):
        """Test that unauthenticated users are redirected to login"""
        response = self.client.get(reverse('admin_dashboard:dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith('/accounts/login'))


class DoctorManagementTestCase(TestCase):
    """Test doctor CRUD operations"""
    
    def setUp(self):
        """Set up test data"""
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='admin.test',
            password='testpass123',
            first_name='Admin',
            last_name='User',
            email='admin@test.com',
            role=User.Role.ADMIN
        )
        
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        self.client = Client()
        self.client.login(username='admin.test', password='testpass123')
    
    def test_admin_can_view_doctors_list(self):
        """Test admin can view doctors list"""
        response = self.client.get(reverse('admin_dashboard:doctors_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_admin_can_add_doctor(self):
        """Test admin can add a new doctor"""
        response = self.client.post(reverse('admin_dashboard:doctor_add'), {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john.doe@test.com',
            'username': 'dr.johndoe',
            'password': 'securepass123',
            'phone_number': '555-0001',
            'specialty': self.specialty.id,
            'license_number': 'LIC001',
            'qualification': 'MD',
            'experience_years': 5,
            'consultation_fee': '150.00',
            'bio': 'Experienced cardiologist',
            'is_available': True
        })
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify doctor was created
        self.assertTrue(User.objects.filter(username='dr.johndoe').exists())
        doctor_user = User.objects.get(username='dr.johndoe')
        self.assertEqual(doctor_user.role, User.Role.DOCTOR)
        self.assertTrue(hasattr(doctor_user, 'doctor_profile'))
        self.assertEqual(doctor_user.doctor_profile.license_number, 'LIC001')
    
    def test_cannot_add_doctor_with_duplicate_email(self):
        """Test that duplicate email is prevented"""
        # Create first doctor
        User.objects.create_user(
            username='dr.test1',
            password='testpass123',
            email='duplicate@test.com',
            role=User.Role.DOCTOR
        )
        
        # Try to create second doctor with same email
        response = self.client.post(reverse('admin_dashboard:doctor_add'), {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'email': 'duplicate@test.com',
            'username': 'dr.janedoe',
            'password': 'securepass123',
            'phone_number': '555-0002',
            'specialty': self.specialty.id,
            'license_number': 'LIC002',
            'qualification': 'MD',
            'experience_years': 3,
            'consultation_fee': '100.00',
            'is_available': True
        })
        
        # Should not redirect (form has errors)
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'email', 'A user with this email already exists.')
    
    def test_cannot_add_doctor_with_duplicate_license(self):
        """Test that duplicate license number is prevented"""
        # Create doctor user
        doctor_user = User.objects.create_user(
            username='dr.existing',
            password='testpass123',
            email='existing@test.com',
            role=User.Role.DOCTOR
        )
        
        # Create doctor profile
        Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='DUPLIC123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=5,
            consultation_fee=150.00
        )
        
        # Try to create another doctor with same license
        response = self.client.post(reverse('admin_dashboard:doctor_add'), {
            'first_name': 'Jane',
            'last_name': 'Doe',
            'email': 'jane@test.com',
            'username': 'dr.jane',
            'password': 'securepass123',
            'phone_number': '555-0002',
            'specialty': self.specialty.id,
            'license_number': 'DUPLIC123',
            'qualification': 'MD',
            'experience_years': 3,
            'consultation_fee': '100.00',
            'is_available': True
        })
        
        # Should not redirect (form has errors)
        self.assertEqual(response.status_code, 200)
        self.assertTrue('license_number' in response.context['form'].errors)
    
    def test_admin_can_edit_doctor(self):
        """Test admin can edit doctor information"""
        # Create doctor
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            first_name='John',
            last_name='Doe',
            email='john@test.com',
            role=User.Role.DOCTOR
        )
        doctor = Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='LIC123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=5,
            consultation_fee=150.00
        )
        
        # Update doctor
        response = self.client.post(
            reverse('admin_dashboard:doctor_edit', args=[doctor.id]),
            {
                'username': 'dr.test',  # Must include when editing
                'first_name': 'John',
                'last_name': 'Smith',  # Changed
                'email': 'john@test.com',
                'phone_number': '555-9999',
                'specialty': self.specialty.id,
                'license_number': 'LIC123',
                'qualification': 'MD, PhD',  # Changed
                'experience_years': 10,  # Changed
                'consultation_fee': '200.00',  # Changed
                'bio': 'Updated bio',
                'is_available': False  # Changed
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify changes
        doctor_user.refresh_from_db()
        doctor.refresh_from_db()
        self.assertEqual(doctor_user.last_name, 'Smith')
        self.assertFalse(doctor.is_available)
        self.assertEqual(doctor.experience_years, 10)
    
    def test_admin_can_view_doctor_details(self):
        """Test admin can view doctor details"""
        # Create doctor
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            first_name='John',
            last_name='Doe',
            email='john@test.com',
            role=User.Role.DOCTOR
        )
        doctor = Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='LIC123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=5,
            consultation_fee=150.00
        )
        
        response = self.client.get(reverse('admin_dashboard:doctor_detail', args=[doctor.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dr. John Doe')
        self.assertContains(response, 'LIC123')
    
    def test_delete_doctor_without_appointments(self):
        """Test deleting a doctor without appointments actually deletes"""
        # Create doctor
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='john@test.com',
            role=User.Role.DOCTOR
        )
        doctor = Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='LIC123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=5,
            consultation_fee=150.00
        )
        
        # Delete doctor
        response = self.client.post(
            reverse('admin_dashboard:doctor_delete', args=[doctor.id])
        )
        
        # Should redirect
        self.assertEqual(response.status_code, 302)
        
        # User deletion cascades to doctor, so both should be deleted
        self.assertFalse(User.objects.filter(id=doctor_user.id).exists())
        self.assertFalse(Doctor.objects.filter(id=doctor.id).exists())
    
    def test_delete_doctor_with_appointments_deactivates(self):
        """Test deleting a doctor with appointments deactivates instead"""
        # Create doctor
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='john@test.com',
            role=User.Role.DOCTOR
        )
        doctor = Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='LIC123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=5,
            consultation_fee=150.00
        )
        
        # Create patient
        patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        patient = Patient.objects.create(
            user=patient_user,
            date_of_birth=date(1990, 1, 1),
            gender='M'
        )
        
        # Create appointment (use force_insert to skip validation)
        appointment = Appointment(
            patient=patient,
            doctor=doctor,
            appointment_date=date.today() + timedelta(days=1),
            appointment_time=time(10, 0),
            notes='Checkup'
        )
        appointment.save(force_insert=True)
        
        # Verify appointment exists
        self.assertTrue(Appointment.objects.filter(doctor=doctor).exists())
        
        # Try to delete doctor
        response = self.client.post(
            reverse('admin_dashboard:doctor_delete', args=[doctor.id])
        )
        
        # Should redirect
        self.assertEqual(response.status_code, 302)
        
        # Doctor should still exist but be deactivated
        self.assertTrue(Doctor.objects.filter(id=doctor.id).exists())
        doctor_user.refresh_from_db()
        self.assertFalse(doctor_user.is_active)


class SpecialtyManagementTestCase(TestCase):
    """Test specialty CRUD operations"""
    
    def setUp(self):
        """Set up test data"""
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='admin.test',
            password='testpass123',
            first_name='Admin',
            last_name='User',
            email='admin@test.com',
            role=User.Role.ADMIN
        )
        
        self.client = Client()
        self.client.login(username='admin.test', password='testpass123')
    
    def test_admin_can_view_specialties_list(self):
        """Test admin can view specialties list"""
        response = self.client.get(reverse('admin_dashboard:specialties_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_admin_can_add_specialty(self):
        """Test admin can add a new specialty"""
        response = self.client.post(reverse('admin_dashboard:specialty_add'), {
            'name': 'Neurology',
            'description': 'Brain and nervous system'
        })
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify specialty was created
        self.assertTrue(Specialty.objects.filter(name='Neurology').exists())
    
    def test_cannot_add_duplicate_specialty_name(self):
        """Test that duplicate specialty names are prevented"""
        # Create first specialty
        Specialty.objects.create(name='Cardiology', description='Heart care')
        
        # Try to create duplicate
        response = self.client.post(reverse('admin_dashboard:specialty_add'), {
            'name': 'Cardiology',
            'description': 'Different description'
        })
        
        # Should not redirect (form has errors)
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'name', 'A specialty with this name already exists.')
    
    def test_admin_can_edit_specialty(self):
        """Test admin can edit specialty"""
        specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        response = self.client.post(
            reverse('admin_dashboard:specialty_edit', args=[specialty.id]),
            {
                'name': 'Cardiology',
                'description': 'Updated description for heart and cardiovascular care'
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify changes
        specialty.refresh_from_db()
        self.assertEqual(specialty.description, 'Updated description for heart and cardiovascular care')
    
    def test_cannot_delete_specialty_with_doctors(self):
        """Test that specialty with assigned doctors cannot be deleted"""
        # Create specialty
        specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        # Create doctor with this specialty
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='doctor@test.com',
            role=User.Role.DOCTOR
        )
        Doctor.objects.create(
            user=doctor_user,
            specialty=specialty,
            license_number='LIC123'
        )
        
        # Try to delete specialty
        response = self.client.get(
            reverse('admin_dashboard:specialty_delete', args=[specialty.id])
        )
        
        # Should show warning page
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cannot Delete')
        
        # Specialty should still exist
        self.assertTrue(Specialty.objects.filter(id=specialty.id).exists())
    
    def test_can_delete_specialty_without_doctors(self):
        """Test that specialty without doctors can be deleted"""
        specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        response = self.client.post(
            reverse('admin_dashboard:specialty_delete', args=[specialty.id])
        )
        
        # Should redirect
        self.assertEqual(response.status_code, 302)
        
        # Specialty should be deleted
        self.assertFalse(Specialty.objects.filter(id=specialty.id).exists())


class UserManagementTestCase(TestCase):
    """Test user management operations"""
    
    def setUp(self):
        """Set up test data"""
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='admin.test',
            password='testpass123',
            first_name='Admin',
            last_name='User',
            email='admin@test.com',
            role=User.Role.ADMIN
        )
        
        # Create other users
        self.patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            first_name='Patient',
            last_name='User',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        
        self.client = Client()
        self.client.login(username='admin.test', password='testpass123')
    
    def test_admin_can_view_users_list(self):
        """Test admin can view users list"""
        response = self.client.get(reverse('admin_dashboard:users_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_admin_can_view_user_details(self):
        """Test admin can view user details"""
        response = self.client.get(
            reverse('admin_dashboard:user_detail', args=[self.patient_user.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.patient_user.get_full_name())
    
    def test_admin_can_edit_user(self):
        """Test admin can edit user information"""
        response = self.client.post(
            reverse('admin_dashboard:user_edit', args=[self.patient_user.id]),
            {
                'username': self.patient_user.username,  # Added
                'first_name': 'Updated',
                'last_name': 'Name',
                'email': self.patient_user.email,
                'phone_number': '555-1234',
                'role': User.Role.PATIENT,
                'is_active': True
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify changes
        self.patient_user.refresh_from_db()
        self.assertEqual(self.patient_user.first_name, 'Updated')
        self.assertEqual(self.patient_user.phone_number, '555-1234')
    
    def test_admin_can_change_user_role(self):
        """Test admin can change user role"""
        response = self.client.post(
            reverse('admin_dashboard:user_edit', args=[self.patient_user.id]),
            {
                'username': self.patient_user.username,
                'first_name': self.patient_user.first_name,
                'last_name': self.patient_user.last_name,
                'email': self.patient_user.email,
                'role': User.Role.RECEPTIONIST,  # Changed
                'is_active': True
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify role change
        self.patient_user.refresh_from_db()
        self.assertEqual(self.patient_user.role, User.Role.RECEPTIONIST)
    
    def test_admin_can_deactivate_user(self):
        """Test admin can deactivate user account"""
        response = self.client.post(
            reverse('admin_dashboard:user_edit', args=[self.patient_user.id]),
            {
                'username': self.patient_user.username,
                'first_name': self.patient_user.first_name,
                'last_name': self.patient_user.last_name,
                'email': self.patient_user.email,
                'role': self.patient_user.role,
                'is_active': False  # Deactivating
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify deactivation
        self.patient_user.refresh_from_db()
        self.assertFalse(self.patient_user.is_active)
    
    def test_admin_cannot_change_own_role(self):
        """Test that admin cannot change their own role"""
        response = self.client.post(
            reverse('admin_dashboard:user_edit', args=[self.admin_user.id]),
            {
                'first_name': self.admin_user.first_name,
                'last_name': self.admin_user.last_name,
                'email': self.admin_user.email,
                'role': User.Role.PATIENT,  # Trying to downgrade
                'is_active': True
            }
        )
        
        # Form should be shown with disabled fields
        self.assertEqual(response.status_code, 200)
        
        # Role should not have changed
        self.admin_user.refresh_from_db()
        self.assertEqual(self.admin_user.role, User.Role.ADMIN)
    
    def test_admin_cannot_deactivate_own_account(self):
        """Test that admin cannot deactivate their own account"""
        response = self.client.post(
            reverse('admin_dashboard:user_edit', args=[self.admin_user.id]),
            {
                'first_name': self.admin_user.first_name,
                'last_name': self.admin_user.last_name,
                'email': self.admin_user.email,
                'role': self.admin_user.role,
                'is_active': False  # Trying to deactivate
            }
        )
        
        # Form should be shown with disabled fields
        self.assertEqual(response.status_code, 200)
        
        # Account should still be active
        self.admin_user.refresh_from_db()
        self.assertTrue(self.admin_user.is_active)
    
    def test_users_list_filtering(self):
        """Test filtering users by role and status"""
        # Test filter by role
        response = self.client.get(
            reverse('admin_dashboard:users_list') + '?role=ADMIN'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.admin_user.get_full_name())
        
        # Test filter by status
        response = self.client.get(
            reverse('admin_dashboard:users_list') + '?status=active'
        )
        self.assertEqual(response.status_code, 200)


class AppointmentViewingTestCase(TestCase):
    """Test appointment viewing and filtering"""
    
    def setUp(self):
        """Set up test data"""
        # Create admin user
        self.admin_user = User.objects.create_user(
            username='admin.test',
            password='testpass123',
            first_name='Admin',
            last_name='User',
            email='admin@test.com',
            role=User.Role.ADMIN
        )
        
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        # Create doctor
        doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='doctor@test.com',
            role=User.Role.DOCTOR
        )
        self.doctor = Doctor.objects.create(
            user=doctor_user,
            specialty=self.specialty,
            license_number='LIC123'
        )
        
        # Create patient
        patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        self.patient = Patient.objects.create(
            user=patient_user,
            date_of_birth=date(1990, 1, 1),
            gender='M'
        )
        
        # Create appointments
        self.appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 0),
            notes='Checkup',
            status='PENDING'
        )
        
        self.client = Client()
        self.client.login(username='admin.test', password='testpass123')
    
    def test_admin_can_view_appointments_list(self):
        """Test admin can view all appointments"""
        response = self.client.get(reverse('admin_dashboard:appointments_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Checkup')
    
    def test_appointments_list_filtering_by_status(self):
        """Test filtering appointments by status"""
        response = self.client.get(
            reverse('admin_dashboard:appointments_list') + '?status=PENDING'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Checkup')
    
    def test_appointments_list_filtering_by_doctor(self):
        """Test filtering appointments by doctor"""
        response = self.client.get(
            reverse('admin_dashboard:appointments_list') + f'?doctor={self.doctor.id}'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Checkup')
    
    def test_dashboard_shows_statistics(self):
        """Test that dashboard shows correct statistics"""
        response = self.client.get(reverse('admin_dashboard:dashboard'))
        self.assertEqual(response.status_code, 200)
        
        # Check for statistics
        self.assertContains(response, 'Total Doctors')
        self.assertContains(response, 'Total Patients')
        self.assertContains(response, 'Total Appointments')
        self.assertContains(response, "Today's Appointments")
