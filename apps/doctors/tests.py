"""
Tests for doctor functionality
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


class DoctorDashboardTestCase(TestCase):
    """Test doctor dashboard and access control"""
    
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
        
        # Create patient
        self.patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            first_name='Jane',
            last_name='Smith',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        
        self.patient = Patient.objects.create(
            user=self.patient_user,
            date_of_birth=date(1990, 1, 1),
            gender='F'
        )
        
        self.client = Client()
    
    def test_doctor_can_access_dashboard(self):
        """Test that doctor can access their dashboard"""
        self.client.login(username='dr.test', password='testpass123')
        response = self.client.get(reverse('doctors:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Doctor Dashboard')
    
    def test_non_doctor_cannot_access_dashboard(self):
        """Test that non-doctors cannot access doctor dashboard"""
        self.client.login(username='patient.test', password='testpass123')
        response = self.client.get(reverse('doctors:dashboard'))
        self.assertIn(response.status_code, [302, 403])
    
    def test_dashboard_shows_todays_appointments(self):
        """Test that dashboard shows today's appointments"""
        # Create today's appointment with future time (use force_insert to skip validation)
        appointment = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(23, 0),  # Late time to ensure it's in the future
            notes='Checkup'
        )
        appointment.save(force_insert=True)
        
        self.client.login(username='dr.test', password='testpass123')
        response = self.client.get(reverse('doctors:dashboard'))
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['today_count'], 1)
        self.assertIn(appointment, response.context['today_appointments'])


class DoctorScheduleTestCase(TestCase):
    """Test doctor schedule management"""
    
    def setUp(self):
        """Set up test data"""
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        # Create doctor
        self.doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='doctor@test.com',
            role=User.Role.DOCTOR
        )
        
        self.doctor = Doctor.objects.create(
            user=self.doctor_user,
            specialty=self.specialty,
            license_number='TEST123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=10,
            consultation_fee=150.00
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
            gender='F'
        )
        
        self.client = Client()
        self.client.login(username='dr.test', password='testpass123')
    
    def test_doctor_can_view_schedule(self):
        """Test doctor can view their complete schedule"""
        response = self.client.get(reverse('doctors:schedule'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'My Schedule')
    
    def test_schedule_shows_all_appointments(self):
        """Test that schedule shows all doctor's appointments"""
        # Create multiple appointments
        for i in range(3):
            appointment = Appointment(
                patient=self.patient,
                doctor=self.doctor,
                appointment_date=date.today() + timedelta(days=i),
                appointment_time=time(10, 0),
                notes=f'Appointment {i}'
            )
            appointment.save(force_insert=True)
        
        response = self.client.get(reverse('doctors:schedule'))
        self.assertEqual(len(response.context['appointments']), 3)
    
    def test_schedule_filtering_by_status(self):
        """Test filtering appointments by status"""
        # Create appointments with different statuses
        app1 = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today(),
            appointment_time=time(10, 0),
            status='PENDING'
        )
        app1.save(force_insert=True)
        
        app2 = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today() + timedelta(days=1),
            appointment_time=time(11, 0),
            status='CONFIRMED'
        )
        app2.save(force_insert=True)
        
        # Filter by PENDING
        response = self.client.get(reverse('doctors:schedule') + '?status=PENDING')
        self.assertEqual(len(response.context['appointments']), 1)
        self.assertEqual(response.context['appointments'][0].status, 'PENDING')
    
    def test_schedule_search_by_patient_name(self):
        """Test searching appointments by patient name"""
        # Create appointment
        appointment = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today() + timedelta(days=1),
            appointment_time=time(10, 0)
        )
        appointment.save(force_insert=True)
        
        # Search by first name
        response = self.client.get(reverse('doctors:schedule') + '?search=' + self.patient.user.first_name)
        self.assertGreaterEqual(len(response.context['appointments']), 1)


class DoctorAppointmentManagementTestCase(TestCase):
    """Test appointment viewing and updating"""
    
    def setUp(self):
        """Set up test data"""
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart care'
        )
        
        # Create doctor
        self.doctor_user = User.objects.create_user(
            username='dr.test',
            password='testpass123',
            email='doctor@test.com',
            role=User.Role.DOCTOR
        )
        
        self.doctor = Doctor.objects.create(
            user=self.doctor_user,
            specialty=self.specialty,
            license_number='TEST123',
            phone_number='555-0001',
            qualification='MD',
            experience_years=10,
            consultation_fee=150.00
        )
        
        # Create patient
        patient_user = User.objects.create_user(
            username='patient.test',
            password='testpass123',
            first_name='Jane',
            last_name='Smith',
            email='patient@test.com',
            role=User.Role.PATIENT
        )
        
        self.patient = Patient.objects.create(
            user=patient_user,
            date_of_birth=date(1990, 1, 1),
            gender='F'
        )
        
        # Create appointment
        self.appointment = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=date.today() + timedelta(days=1),  # Future date
            appointment_time=time(10, 0),
            notes='Initial checkup'
        )
        self.appointment.save(force_insert=True)
        
        self.client = Client()
        self.client.login(username='dr.test', password='testpass123')
    
    def test_doctor_can_view_appointment_details(self):
        """Test doctor can view appointment details"""
        response = self.client.get(
            reverse('doctors:appointment_detail', args=[self.appointment.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jane Smith')
    
    def test_doctor_cannot_view_other_doctors_appointments(self):
        """Test doctor cannot view another doctor's appointments"""
        # Create another doctor
        other_doctor_user = User.objects.create_user(
            username='dr.other',
            password='testpass123',
            email='other@test.com',
            role=User.Role.DOCTOR
        )
        
        other_doctor = Doctor.objects.create(
            user=other_doctor_user,
            specialty=self.specialty,
            license_number='OTHER123',
            phone_number='555-0002',
            qualification='MD',
            experience_years=5,
            consultation_fee=120.00
        )
        
        # Create appointment for other doctor
        other_appointment = Appointment(
            patient=self.patient,
            doctor=other_doctor,
            appointment_date=date.today(),
            appointment_time=time(14, 0)
        )
        other_appointment.save(force_insert=True)
        
        # Try to access it
        response = self.client.get(
            reverse('doctors:appointment_detail', args=[other_appointment.id])
        )
        self.assertEqual(response.status_code, 404)
    
    def test_doctor_can_update_appointment_status(self):
        """Test doctor can update appointment status"""
        response = self.client.post(
            reverse('doctors:appointment_update', args=[self.appointment.id]),
            {
                'status': 'COMPLETED',
                'notes': 'Patient examined, prescribed medication'
            }
        )
        
        # Should redirect on success
        self.assertEqual(response.status_code, 302)
        
        # Verify changes
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.status, 'COMPLETED')
        self.assertIn('prescribed medication', self.appointment.notes)
    
    def test_doctor_can_add_medical_notes(self):
        """Test doctor can add medical notes to appointment"""
        new_notes = 'Blood pressure: 120/80. Heart rate normal. Prescribed aspirin.'
        
        response = self.client.post(
            reverse('doctors:appointment_update', args=[self.appointment.id]),
            {
                'status': self.appointment.status,
                'notes': new_notes
            }
        )
        
        self.assertEqual(response.status_code, 302)
        
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.notes, new_notes)
    
    def test_update_view_accessible_for_active_appointments(self):
        """Test update view is accessible for pending/confirmed appointments"""
        # Test with the existing pending appointment
        response = self.client.get(
            reverse('doctors:appointment_update', args=[self.appointment.id])
        )
        self.assertEqual(response.status_code, 200)
