"""
Tests for receptionist functionality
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
from apps.appointments.services import AppointmentService

User = get_user_model()


class ReceptionistWorkflowTestCase(TestCase):
    """Test receptionist features"""
    
    def setUp(self):
        """Set up test data"""
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        # Create doctor user
        self.doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            first_name='John',
            last_name='Doe',
            email='doctor@test.com',
            role=User.Role.DOCTOR
        )
        
        # Create doctor profile
        self.doctor = Doctor.objects.create(
            user=self.doctor_user,
            specialty=self.specialty,
            license_number='TEST123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=10,
            consultation_fee=150.00,
            is_available=True
        )
        
        # Create patient user
        self.patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            first_name='Jane',
            last_name='Smith',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        
        # Create patient profile
        self.patient = Patient.objects.create(
            user=self.patient_user,
            date_of_birth=date(1990, 1, 1),
            gender='F',
            phone_number='555-0002',
            address='123 Test St'
        )
        
        # Create receptionist user
        self.receptionist_user = User.objects.create_user(
            username='receptionist.test',
            password='testpass123',
            first_name='Sarah',
            last_name='Johnson',
            email='receptionist@test.com',
            role=User.Role.RECEPTIONIST
        )
        
        self.client = Client()
    
    def test_receptionist_can_access_dashboard(self):
        """Test that receptionist can access their dashboard"""
        self.client.login(username='receptionist.test', password='testpass123')
        response = self.client.get(reverse('receptionist:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Receptionist Dashboard')
    
    def test_patient_cannot_access_receptionist_dashboard(self):
        """Test that patients cannot access receptionist dashboard"""
        self.client.login(username='patient.test', password='testpass123')
        response = self.client.get(reverse('receptionist:dashboard'))
        # Should be forbidden or redirected
        self.assertIn(response.status_code, [302, 403])
    
    def test_receptionist_can_view_appointments_list(self):
        """Test receptionist can view all appointments"""
        self.client.login(username='receptionist.test', password='testpass123')
        response = self.client.get(reverse('receptionist:appointments_list'))
        self.assertEqual(response.status_code, 200)
    
    def test_receptionist_can_access_create_appointment_page(self):
        """Test receptionist can access appointment creation page"""
        self.client.login(username='receptionist.test', password='testpass123')
        response = self.client.get(reverse('receptionist:create_appointment'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create Appointment')
    
    def test_receptionist_can_create_appointment(self):
        """Test receptionist can create appointment for patient"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        future_date = date.today() + timedelta(days=1)
        appointment_time_str = time(10, 0)
        
        response = self.client.post(reverse('receptionist:create_appointment'), {
            'patient': self.patient.id,
            'doctor': self.doctor.id,
            'appointment_date': future_date.strftime('%Y-%m-%d'),
            'appointment_time': appointment_time_str.strftime('%H:%M:%S'),
            'status': 'CONFIRMED',
            'notes': 'Test appointment'
        })
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify appointment was created
        appointment = Appointment.objects.filter(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date
        ).first()
        
        self.assertIsNotNone(appointment)
        self.assertEqual(appointment.status, Appointment.Status.CONFIRMED)
        self.assertEqual(appointment.created_by, self.receptionist_user)
    
    def test_receptionist_cannot_create_duplicate_appointment(self):
        """Test that receptionist cannot create conflicting appointments"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        future_date = date.today() + timedelta(days=1)
        appointment_time_str = time(10, 0)
        
        # Create first appointment
        Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time_str,
            status=Appointment.Status.CONFIRMED,
            created_by=self.receptionist_user
        )
        
        # Try to create duplicate
        response = self.client.post(reverse('receptionist:create_appointment'), {
            'patient': self.patient.id,
            'doctor': self.doctor.id,
            'appointment_date': future_date.strftime('%Y-%m-%d'),
            'appointment_time': appointment_time_str.strftime('%H:%M:%S'),
            'status': 'CONFIRMED'
        })
        
        # Should still get a response (redirect with error message)
        self.assertEqual(response.status_code, 302)
        
        # Verify only one appointment exists
        count = Appointment.objects.filter(
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time_str
        ).count()
        
        self.assertEqual(count, 1)
    
    def test_receptionist_can_search_patients(self):
        """Test receptionist can search for patients"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        response = self.client.get(reverse('receptionist:patients_list'), {'search': 'Jane'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jane')
    
    def test_receptionist_can_view_patient_details(self):
        """Test receptionist can view patient details"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        response = self.client.get(reverse('receptionist:patient_detail', args=[self.patient.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jane Smith')
    
    def test_receptionist_can_filter_appointments_by_date(self):
        """Test receptionist can filter appointments by date"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        # Create appointment for today
        Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 0),
            status=Appointment.Status.CONFIRMED,
            created_by=self.receptionist_user
        )
        
        response = self.client.get(reverse('receptionist:appointments_list'), {
            'date': date.today().strftime('%Y-%m-%d')
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jane Smith')
    
    def test_receptionist_can_update_appointment_status(self):
        """Test receptionist can update appointment status"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        # Create appointment
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today() + timedelta(days=1),
            appointment_time=time(10, 0),
            status=Appointment.Status.PENDING,
            created_by=self.receptionist_user
        )
        
        # Update status
        response = self.client.post(
            reverse('receptionist:update_appointment_status', args=[appointment.pk]),
            {'status': 'CONFIRMED'}
        )
        
        # Refresh from database
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.CONFIRMED)
    
    def test_receptionist_dashboard_shows_today_appointments(self):
        """Test that dashboard shows today's appointments"""
        self.client.login(username='receptionist.test', password='testpass123')
        
        # Create today's appointment (use force_insert to skip validation)
        appointment = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(14, 0),  # Future time
            status=Appointment.Status.CONFIRMED,
            created_by=self.receptionist_user
        )
        appointment.save(force_insert=True)
        
        response = self.client.get(reverse('receptionist:dashboard'))
        self.assertEqual(response.status_code, 200)
        # Check for patient name in the response
        patient_name = self.patient.user.get_full_name()
        self.assertContains(response, patient_name)
    
    def test_doctor_cannot_access_receptionist_features(self):
        """Test that doctors cannot access receptionist features"""
        self.client.login(username='dr.test', password='testpass123')
        
        # Try to access create appointment
        response = self.client.get(reverse('receptionist:create_appointment'))
        self.assertIn(response.status_code, [302, 403])
        
        # Try to access patients list
        response = self.client.get(reverse('receptionist:patients_list'))
        self.assertIn(response.status_code, [302, 403])
