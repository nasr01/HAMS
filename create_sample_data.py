"""
Script to create sample data for HAMS
Run with: python manage.py shell < create_sample_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from apps.patients.models import Patient
from apps.doctors.models import Doctor
from apps.specialties.models import Specialty
from apps.appointments.models import Appointment
from datetime import date, time, timedelta

User = get_user_model()

print("Creating sample data for HAMS...")

# Create Specialties
specialties_data = [
    {'name': 'Cardiology', 'description': 'Heart and cardiovascular system'},
    {'name': 'Orthopedics', 'description': 'Bones, joints, and muscles'},
    {'name': 'Pediatrics', 'description': 'Medical care for children'},
    {'name': 'Neurology', 'description': 'Brain and nervous system'},
    {'name': 'Dermatology', 'description': 'Skin conditions'},
]

specialties = {}
for spec_data in specialties_data:
    specialty, created = Specialty.objects.get_or_create(
        name=spec_data['name'],
        defaults={'description': spec_data['description']}
    )
    specialties[spec_data['name']] = specialty
    print(f"{'Created' if created else 'Found'} specialty: {specialty.name}")

# Create Admin
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'first_name': 'Rachel',
        'last_name': 'Lin',
        'email': 'admin@crestview.com',
        'role': User.Role.ADMIN,
        'is_staff': True,
        'is_superuser': True,
    }
)
if created:
    admin_user.set_password('admin123')
    admin_user.save()
    print(f"Created admin: {admin_user.username}")
else:
    print(f"Admin already exists: {admin_user.username}")

# Create Receptionist
receptionist_user, created = User.objects.get_or_create(
    username='receptionist',
    defaults={
        'first_name': 'Sarah',
        'last_name': 'Johnson',
        'email': 'receptionist@crestview.com',
        'role': User.Role.RECEPTIONIST,
        'phone_number': '555-0101',
    }
)
if created:
    receptionist_user.set_password('receptionist123')
    receptionist_user.save()
    print(f"Created receptionist: {receptionist_user.username}")

# Create Doctors
doctors_data = [
    {
        'username': 'dr.rostova',
        'first_name': 'Elena',
        'last_name': 'Rostova',
        'email': 'elena.rostova@crestview.com',
        'specialty': 'Cardiology',
        'license_number': 'MD-12345',
        'phone_number': '555-1001',
        'qualification': 'MD, FACC',
        'experience_years': 15,
        'consultation_fee': 150.00,
    },
    {
        'username': 'dr.vance',
        'first_name': 'Marcus',
        'last_name': 'Vance',
        'email': 'marcus.vance@crestview.com',
        'specialty': 'Orthopedics',
        'license_number': 'MD-12346',
        'phone_number': '555-1002',
        'qualification': 'MD, FAAOS',
        'experience_years': 12,
        'consultation_fee': 140.00,
    },
    {
        'username': 'dr.kim',
        'first_name': 'Hannah',
        'last_name': 'Kim',
        'email': 'hannah.kim@crestview.com',
        'specialty': 'Pediatrics',
        'license_number': 'MD-12347',
        'phone_number': '555-1003',
        'qualification': 'MD, FAAP',
        'experience_years': 10,
        'consultation_fee': 120.00,
    },
    {
        'username': 'dr.mercer',
        'first_name': 'Alan',
        'last_name': 'Mercer',
        'email': 'alan.mercer@crestview.com',
        'specialty': 'Neurology',
        'license_number': 'MD-12348',
        'phone_number': '555-1004',
        'qualification': 'MD, PhD, FAAN',
        'experience_years': 18,
        'consultation_fee': 180.00,
    },
    {
        'username': 'dr.patel',
        'first_name': 'Priya',
        'last_name': 'Patel',
        'email': 'priya.patel@crestview.com',
        'specialty': 'Dermatology',
        'license_number': 'MD-12349',
        'phone_number': '555-1005',
        'qualification': 'MD, FAAD',
        'experience_years': 8,
        'consultation_fee': 130.00,
    },
]

doctors = {}
for doc_data in doctors_data:
    user, created = User.objects.get_or_create(
        username=doc_data['username'],
        defaults={
            'first_name': doc_data['first_name'],
            'last_name': doc_data['last_name'],
            'email': doc_data['email'],
            'role': User.Role.DOCTOR,
            'phone_number': doc_data['phone_number'],
        }
    )
    if created:
        user.set_password('doctor123')
        user.save()
    
    doctor, doc_created = Doctor.objects.get_or_create(
        user=user,
        defaults={
            'specialty': specialties[doc_data['specialty']],
            'license_number': doc_data['license_number'],
            'phone_number': doc_data['phone_number'],
            'qualification': doc_data['qualification'],
            'experience_years': doc_data['experience_years'],
            'consultation_fee': doc_data['consultation_fee'],
            'is_available': True,
        }
    )
    doctors[doc_data['username']] = doctor
    print(f"{'Created' if created else 'Found'} doctor: Dr. {user.get_full_name()}")

# Create Patients
patients_data = [
    {
        'username': 'margaret.holloway',
        'first_name': 'Margaret',
        'last_name': 'Holloway',
        'email': 'margaret.h@email.com',
        'date_of_birth': date(1985, 3, 15),
        'gender': 'F',
        'phone_number': '555-2001',
        'address': '123 Oak Street, Springfield',
        'blood_group': 'A+',
    },
    {
        'username': 'daniel.okafor',
        'first_name': 'Daniel',
        'last_name': 'Okafor',
        'email': 'daniel.o@email.com',
        'date_of_birth': date(1990, 7, 22),
        'gender': 'M',
        'phone_number': '555-2002',
        'address': '456 Elm Avenue, Springfield',
        'blood_group': 'O+',
    },
    {
        'username': 'priya.nair',
        'first_name': 'Priya',
        'last_name': 'Nair',
        'email': 'priya.n@email.com',
        'date_of_birth': date(2010, 11, 8),
        'gender': 'F',
        'phone_number': '555-2003',
        'address': '789 Pine Road, Springfield',
        'blood_group': 'B+',
    },
    {
        'username': 'thomas.lindqvist',
        'first_name': 'Thomas',
        'last_name': 'Lindqvist',
        'email': 'thomas.l@email.com',
        'date_of_birth': date(1978, 5, 30),
        'gender': 'M',
        'phone_number': '555-2004',
        'address': '321 Maple Drive, Springfield',
        'blood_group': 'AB+',
    },
    {
        'username': 'sofia.alvarez',
        'first_name': 'Sofia',
        'last_name': 'Alvarez',
        'email': 'sofia.a@email.com',
        'date_of_birth': date(1995, 9, 12),
        'gender': 'F',
        'phone_number': '555-2005',
        'address': '654 Birch Lane, Springfield',
        'blood_group': 'O-',
    },
]

patients = {}
for pat_data in patients_data:
    user, created = User.objects.get_or_create(
        username=pat_data['username'],
        defaults={
            'first_name': pat_data['first_name'],
            'last_name': pat_data['last_name'],
            'email': pat_data['email'],
            'role': User.Role.PATIENT,
        }
    )
    if created:
        user.set_password('patient123')
        user.save()
    
    patient, pat_created = Patient.objects.get_or_create(
        user=user,
        defaults={
            'date_of_birth': pat_data['date_of_birth'],
            'gender': pat_data['gender'],
            'phone_number': pat_data['phone_number'],
            'address': pat_data['address'],
            'blood_group': pat_data['blood_group'],
        }
    )
    patients[pat_data['username']] = patient
    print(f"{'Created' if created else 'Found'} patient: {user.get_full_name()}")

# Create Appointments
today = date.today()
appointments_data = [
    # Today's appointments
    {
        'patient': patients['margaret.holloway'],
        'doctor': doctors['dr.rostova'],
        'date': today,
        'time': time(9, 30),
        'status': Appointment.Status.CONFIRMED,
    },
    {
        'patient': patients['daniel.okafor'],
        'doctor': doctors['dr.vance'],
        'date': today,
        'time': time(10, 15),
        'status': Appointment.Status.PENDING,
    },
    {
        'patient': patients['priya.nair'],
        'doctor': doctors['dr.kim'],
        'date': today,
        'time': time(11, 0),
        'status': Appointment.Status.COMPLETED,
    },
    {
        'patient': patients['thomas.lindqvist'],
        'doctor': doctors['dr.mercer'],
        'date': today,
        'time': time(13, 30),
        'status': Appointment.Status.CONFIRMED,
    },
    {
        'patient': patients['sofia.alvarez'],
        'doctor': doctors['dr.rostova'],
        'date': today,
        'time': time(14, 45),
        'status': Appointment.Status.CANCELLED,
    },
    # Upcoming appointments
    {
        'patient': patients['margaret.holloway'],
        'doctor': doctors['dr.patel'],
        'date': today + timedelta(days=14),
        'time': time(14, 0),
        'status': Appointment.Status.COMPLETED,
    },
    {
        'patient': patients['daniel.okafor'],
        'doctor': doctors['dr.mercer'],
        'date': today + timedelta(days=7),
        'time': time(11, 15),
        'status': Appointment.Status.PENDING,
    },
    {
        'patient': patients['thomas.lindqvist'],
        'doctor': doctors['dr.vance'],
        'date': today - timedelta(days=1),
        'time': time(10, 15),
        'status': Appointment.Status.CANCELLED,
    },
    {
        'patient': patients['margaret.holloway'],
        'doctor': doctors['dr.rostova'],
        'date': today + timedelta(days=3),
        'time': time(9, 30),
        'status': Appointment.Status.CONFIRMED,
    },
    {
        'patient': patients['priya.nair'],
        'doctor': doctors['dr.kim'],
        'date': today + timedelta(days=4),
        'time': time(10, 30),
        'status': Appointment.Status.CONFIRMED,
    },
]

for appt_data in appointments_data:
    # Skip validation for past appointments (for testing purposes)
    appointment = Appointment(
        patient=appt_data['patient'],
        doctor=appt_data['doctor'],
        appointment_date=appt_data['date'],
        appointment_time=appt_data['time'],
        status=appt_data['status'],
        created_by=receptionist_user,
    )
    
    # Check if appointment already exists
    existing = Appointment.objects.filter(
        patient=appt_data['patient'],
        doctor=appt_data['doctor'],
        appointment_date=appt_data['date'],
        appointment_time=appt_data['time'],
    ).first()
    
    if not existing:
        # Save without validation for sample data
        appointment.save(force_insert=True)
        print(f"Created appointment: {appointment.patient.full_name} with {appointment.doctor.full_name} on {appointment.appointment_date}")
    else:
        print(f"Appointment already exists: {existing.patient.full_name} with {existing.doctor.full_name} on {existing.appointment_date}")

print("\n" + "="*60)
print("Sample data creation complete!")
print("="*60)
print("\nLogin Credentials:")
print("-" * 60)
print("Admin:")
print("  Username: admin")
print("  Password: admin123")
print("\nReceptionist:")
print("  Username: receptionist")
print("  Password: receptionist123")
print("\nDoctor (Dr. Elena Rostova):")
print("  Username: dr.rostova")
print("  Password: doctor123")
print("\nPatient (Margaret Holloway):")
print("  Username: margaret.holloway")
print("  Password: patient123")
print("="*60)
