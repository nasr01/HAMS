"""
Tests for patient appointment functionality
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


class PatientAppointmentWorkflowTestCase(TestCase):
    """Test patient appointment management workflow"""
    
    def setUp(self):
        """Set up test data"""
        # Create specialty
        self.specialty = Specialty.objects.create(
            name='Cardiology',
            description='Heart and cardiovascular system'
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
        
        self.client = Client()
    
    def test_patient_can_access_dashboard(self):
        """Test that patient can access their dashboard"""
        self.client.login(username='patient.test', password='testpass123')
        response = self.client.get(reverse('patients:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Patient Dashboard')
    
    def test_patient_can_access_book_appointment_page(self):
        """Test that patient can access booking page"""
        self.client.login(username='patient.test', password='testpass123')
        response = self.client.get(reverse('patients:book_appointment'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Book an Appointment')
    
    def test_available_time_slots(self):
        """Test that available time slots are correctly calculated"""
        future_date = date.today() + timedelta(days=1)
        slots = AppointmentService.get_available_time_slots(self.doctor, future_date)
        
        # Should have 16 slots (9 AM to 5 PM, 30-minute intervals)
        self.assertEqual(len(slots), 16)
        self.assertEqual(slots[0], time(9, 0))
        self.assertEqual(slots[-1], time(16, 30))
    
    def test_create_appointment_success(self):
        """Test successful appointment creation"""
        future_date = date.today() + timedelta(days=1)
        appointment_time = time(10, 0)
        
        appointment, error = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time,
            created_by=self.patient_user,
            notes='Test appointment'
        )
        
        self.assertIsNotNone(appointment)
        self.assertIsNone(error)
        self.assertEqual(appointment.patient, self.patient)
        self.assertEqual(appointment.doctor, self.doctor)
    
    def test_prevent_double_booking(self):
        """Test that double booking is prevented"""
        future_date = date.today() + timedelta(days=1)
        appointment_time = time(10, 0)
        
        # Create first appointment
        appointment1, error1 = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time,
            created_by=self.patient_user
        )
        
        self.assertIsNotNone(appointment1)
        
        # Try to create second appointment at same time
        appointment2, error2 = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time,
            created_by=self.patient_user
        )
        
        self.assertIsNone(appointment2)
        self.assertIsNotNone(error2)
        self.assertIn('already booked', error2)
    
    def test_cannot_book_past_appointment(self):
        """Test that appointments in the past are rejected"""
        past_date = date.today() - timedelta(days=1)
        appointment_time = time(10, 0)
        
        appointment, error = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=past_date,
            appointment_time=appointment_time,
            created_by=self.patient_user
        )
        
        self.assertIsNone(appointment)
        self.assertIsNotNone(error)
        self.assertIn('past', error.lower())
    
    def test_cancel_appointment(self):
        """Test appointment cancellation"""
        future_date = date.today() + timedelta(days=1)
        appointment_time = time(10, 0)
        
        # Create appointment
        appointment, _ = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=appointment_time,
            created_by=self.patient_user,
            status=Appointment.Status.CONFIRMED
        )
        
        # Cancel appointment
        success, error = AppointmentService.cancel_appointment(appointment)
        
        self.assertTrue(success)
        self.assertIsNone(error)
        
        # Refresh from database
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.CANCELLED)
    
    def test_cannot_cancel_past_appointment(self):
        """Test that past appointments cannot be cancelled"""
        # Create appointment in the past (using force_insert to bypass validation)
        past_date = date.today() - timedelta(days=1)
        appointment = Appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=past_date,
            appointment_time=time(10, 0),
            status=Appointment.Status.CONFIRMED,
            created_by=self.patient_user
        )
        appointment.save(force_insert=True)
        
        # Try to cancel
        success, error = AppointmentService.cancel_appointment(appointment)
        
        self.assertFalse(success)
        self.assertIsNotNone(error)
    
    def test_patient_data_isolation(self):
        """Test that patients can only access their own appointments"""
        # Create another patient
        other_patient_user = User.objects.create_user(
            username='other.patient',
            password='testpass123',
            role=User.Role.PATIENT
        )
        other_patient = Patient.objects.create(
            user=other_patient_user,
            date_of_birth=date(1985, 1, 1),
            gender='M',
            phone_number='555-0003',
            address='456 Test Ave'
        )
        
        # Create appointment for first patient
        future_date = date.today() + timedelta(days=1)
        appointment, _ = AppointmentService.create_appointment(
            patient=self.patient,
            doctor=self.doctor,
            appointment_date=future_date,
            appointment_time=time(10, 0),
            created_by=self.patient_user
        )
        
        # Login as other patient and try to access appointment
        self.client.login(username='other.patient', password='testpass123')
        response = self.client.get(reverse('patients:appointment_detail', args=[appointment.pk]))
        
        # Should get 404 (not found) because of queryset filtering
        self.assertEqual(response.status_code, 404)
    
    def test_unauthorized_access_redirects(self):
        """Test that unauthorized users are redirected"""
        # Try to access patient dashboard without login
        response = self.client.get(reverse('patients:dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
        
        # Try to access as doctor
        self.client.login(username='dr.test', password='testpass123')
        response = self.client.get(reverse('patients:dashboard'))
        # Should be forbidden or redirected
        self.assertIn(response.status_code, [302, 403])
