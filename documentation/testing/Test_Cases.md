# Test Cases
## Hospital Appointment Management System (HAMS)

**Document Version:** 1.0  
**Date:** December 2026  

> **Legend**
> - **[AUTO]** — Test case is covered by an automated Django `TestCase` method. The mapped method name is provided.
> - **[MANUAL]** — Test case requires manual execution in a browser. Status is **Not Executed** until manually run.
> - **Pass** — Automated tests confirmed passing on the last full test run (63/63).
> - **Not Executed** — Manual tests have not been executed against the running application.

---

## FR-01: Patient Registration

---

### TC-FR01-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR01-001 |
| **Requirement ID** | FR-01 |
| **Title** | Successful patient self-registration |
| **Type** | [MANUAL] |
| **Objective** | Verify that a new visitor can register as a patient using the registration form |
| **Preconditions** | No existing account with the test email or username; server is running |
| **Test Steps** | 1. Navigate to `/accounts/register/` <br>2. Fill in: First Name=Alice, Last Name=Brown, Username=alice.brown, Email=alice@test.com, Password=SecurePass1!, Confirm Password=SecurePass1! <br>3. Click **Register** |
| **Test Data** | username=alice.brown, email=alice@test.com, password=SecurePass1! |
| **Expected Result** | Account is created with role=PATIENT; user is redirected to the login page; a success message is displayed |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR01-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR01-002 |
| **Requirement ID** | FR-01 |
| **Title** | Registration fails with duplicate username |
| **Type** | [MANUAL] |
| **Objective** | Verify that the system rejects registration when the username already exists |
| **Preconditions** | A user with username `existing.user` already exists in the system |
| **Test Steps** | 1. Navigate to `/accounts/register/` <br>2. Enter username=existing.user and all other valid fields <br>3. Click **Register** |
| **Test Data** | username=existing.user (already taken) |
| **Expected Result** | Form is re-displayed with an error: "A user with that username already exists." |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR01-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR01-003 |
| **Requirement ID** | FR-01 |
| **Title** | Registered user role is automatically set to PATIENT |
| **Type** | [MANUAL] |
| **Objective** | Confirm that self-registered users receive the PATIENT role, not any elevated role |
| **Preconditions** | None |
| **Test Steps** | 1. Register a new account via `/accounts/register/` <br>2. Log in and inspect the account |
| **Test Data** | Any valid registration data |
| **Expected Result** | User's role is PATIENT; the user is directed to the Patient dashboard after login |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-02: Login and Logout

---

### TC-FR02-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-001 |
| **Requirement ID** | FR-02 |
| **Title** | Admin can log in and is redirected to Admin dashboard |
| **Type** | [AUTO] → `AdminDashboardAccessTestCase.test_admin_can_access_dashboard` |
| **Objective** | Verify that an admin user is authenticated and redirected to the admin dashboard |
| **Preconditions** | Admin user `admin.test` exists with role=ADMIN |
| **Test Steps** | 1. POST to `/accounts/login/` with username=admin.test, password=testpass123 <br>2. GET `/administrator/` |
| **Test Data** | username=admin.test, password=testpass123 |
| **Expected Result** | HTTP 200; response contains "Admin Dashboard" |
| **Actual Result** | HTTP 200; "Admin Dashboard" found in response |
| **Status** | Pass |

---

### TC-FR02-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-002 |
| **Requirement ID** | FR-02 |
| **Title** | Patient can log in and access Patient dashboard |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_patient_can_access_dashboard` |
| **Objective** | Verify that a patient can log in and reach their dashboard |
| **Preconditions** | Patient user `patient.test` exists with role=PATIENT and a Patient profile |
| **Test Steps** | 1. Login as patient.test <br>2. GET `/patients/dashboard/` |
| **Test Data** | username=patient.test, password=testpass123 |
| **Expected Result** | HTTP 200; response contains "Patient Dashboard" |
| **Actual Result** | HTTP 200; "Patient Dashboard" found in response |
| **Status** | Pass |

---

### TC-FR02-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-003 |
| **Requirement ID** | FR-02 |
| **Title** | Doctor can log in and access Doctor dashboard |
| **Type** | [AUTO] → `DoctorDashboardTestCase.test_doctor_can_access_dashboard` |
| **Objective** | Verify that a doctor can log in and reach their dashboard |
| **Preconditions** | Doctor user `dr.test` exists with role=DOCTOR and a Doctor profile |
| **Test Steps** | 1. Login as dr.test <br>2. GET `/doctors/dashboard/` |
| **Test Data** | username=dr.test, password=testpass123 |
| **Expected Result** | HTTP 200; response contains "Doctor Dashboard" |
| **Actual Result** | HTTP 200; "Doctor Dashboard" found in response |
| **Status** | Pass |

---

### TC-FR02-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-004 |
| **Requirement ID** | FR-02 |
| **Title** | Receptionist can log in and access Receptionist dashboard |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_can_access_dashboard` |
| **Objective** | Verify that a receptionist can log in and reach their dashboard |
| **Preconditions** | Receptionist user `receptionist.test` exists with role=RECEPTIONIST |
| **Test Steps** | 1. Login as receptionist.test <br>2. GET `/receptionist/dashboard/` |
| **Test Data** | username=receptionist.test, password=testpass123 |
| **Expected Result** | HTTP 200; response contains "Receptionist Dashboard" |
| **Actual Result** | HTTP 200; "Receptionist Dashboard" found in response |
| **Status** | Pass |

---

### TC-FR02-005
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-005 |
| **Requirement ID** | FR-02 |
| **Title** | Unauthenticated user is redirected to login |
| **Type** | [AUTO] → `AdminDashboardAccessTestCase.test_unauthenticated_redirected_to_login` |
| **Objective** | Verify that accessing a protected page without login redirects to the login page |
| **Preconditions** | No active session |
| **Test Steps** | 1. Without logging in, GET `/administrator/` |
| **Test Data** | None |
| **Expected Result** | HTTP 302 redirect to `/accounts/login` |
| **Actual Result** | HTTP 302; redirects to `/accounts/login` |
| **Status** | Pass |

---

### TC-FR02-006
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-006 |
| **Requirement ID** | FR-02 |
| **Title** | User logout clears session and redirects to login |
| **Type** | [MANUAL] |
| **Objective** | Verify that clicking logout terminates the session |
| **Preconditions** | User is logged in |
| **Test Steps** | 1. Log in as any user <br>2. Click Logout <br>3. Attempt to navigate to dashboard |
| **Test Data** | Any valid user credentials |
| **Expected Result** | Session is ended; user is redirected to `/accounts/login/`; navigating to dashboard returns a redirect to login |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR02-007
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR02-007 |
| **Requirement ID** | FR-02 |
| **Title** | Login fails with incorrect password |
| **Type** | [MANUAL] |
| **Objective** | Verify that incorrect credentials are rejected |
| **Preconditions** | User account exists |
| **Test Steps** | 1. Navigate to `/accounts/login/` <br>2. Enter valid username with wrong password <br>3. Click **Login** |
| **Test Data** | username=admin.test, password=wrongpassword |
| **Expected Result** | Login page is re-displayed with an authentication error; no session is created |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-03: View Doctors (Patient)

---

### TC-FR03-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR03-001 |
| **Requirement ID** | FR-03 |
| **Title** | Patient can access the book appointment page and see specialties |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_patient_can_access_book_appointment_page` |
| **Objective** | Verify that the booking page loads and displays available specialties |
| **Preconditions** | Patient is logged in; at least one specialty exists |
| **Test Steps** | 1. Login as patient.test <br>2. GET `/patients/book-appointment/` |
| **Test Data** | Specialty: Cardiology |
| **Expected Result** | HTTP 200; response contains "Book an Appointment" |
| **Actual Result** | HTTP 200; "Book an Appointment" found in response |
| **Status** | Pass |

---

### TC-FR03-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR03-002 |
| **Requirement ID** | FR-03 |
| **Title** | Patient can filter doctors by specialty |
| **Type** | [MANUAL] |
| **Objective** | Verify that selecting a specialty narrows the doctor list to that specialty |
| **Preconditions** | Patient logged in; Cardiology specialty with at least one doctor exists |
| **Test Steps** | 1. Navigate to `/patients/book-appointment/` <br>2. Select "Cardiology" from specialty dropdown <br>3. Observe the doctor list |
| **Test Data** | Specialty: Cardiology |
| **Expected Result** | Only doctors with specialty=Cardiology are displayed |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR03-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR03-003 |
| **Requirement ID** | FR-03 |
| **Title** | Only available doctors are shown |
| **Type** | [MANUAL] |
| **Objective** | Verify that doctors marked `is_available=False` do not appear in the booking flow |
| **Preconditions** | At least one doctor with `is_available=False` exists in the same specialty |
| **Test Steps** | 1. Log in as patient <br>2. Select the specialty of the unavailable doctor <br>3. Inspect the doctor list |
| **Test Data** | Doctor with `is_available=False` |
| **Expected Result** | The unavailable doctor is not listed |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-04: View Available Appointment Times

---

### TC-FR04-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR04-001 |
| **Requirement ID** | FR-04 |
| **Title** | 16 time slots are generated for a free day (9 AM – 5 PM, 30-min intervals) |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_available_time_slots` |
| **Objective** | Verify that `AppointmentService.get_available_time_slots()` returns exactly 16 slots |
| **Preconditions** | Doctor has no existing appointments on the test date |
| **Test Steps** | 1. Call `AppointmentService.get_available_time_slots(doctor, tomorrow)` |
| **Test Data** | Date = today + 1 day; doctor with no bookings |
| **Expected Result** | Returns 16 time objects; first = 09:00:00; last = 16:30:00 |
| **Actual Result** | 16 slots returned; first=09:00:00; last=16:30:00 |
| **Status** | Pass |

---

### TC-FR04-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR04-002 |
| **Requirement ID** | FR-04 |
| **Title** | Booked time slots are excluded from available slots |
| **Type** | [MANUAL] |
| **Objective** | Verify that an already-booked slot does not appear in the available list |
| **Preconditions** | Doctor has one existing CONFIRMED appointment at 10:00 on a future date |
| **Test Steps** | 1. Call `get_available_time_slots()` for that doctor and date <br>2. Inspect returned list |
| **Test Data** | Booked slot: 10:00:00; status: CONFIRMED |
| **Expected Result** | Returned list contains 15 slots; 10:00:00 is not in the list |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR04-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR04-003 |
| **Requirement ID** | FR-04 |
| **Title** | Time slots render with correct display format in booking UI |
| **Type** | [MANUAL] |
| **Objective** | Verify that time slot buttons show human-readable times (e.g. "09:00 AM") |
| **Preconditions** | Patient logged in; doctor selected; date selected |
| **Test Steps** | 1. Navigate booking form to step 4 <br>2. Inspect the time slot grid |
| **Test Data** | Doctor with open slots; future date selected |
| **Expected Result** | Time buttons display 12-hour format with AM/PM (e.g. "09:00 AM", "09:30 AM") |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-05: Book Appointment

---

### TC-FR05-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR05-001 |
| **Requirement ID** | FR-05 |
| **Title** | Patient successfully books an appointment via the service layer |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_create_appointment_success` |
| **Objective** | Verify that `AppointmentService.create_appointment()` creates a valid appointment |
| **Preconditions** | Patient and doctor profiles exist; slot is free; date is in the future |
| **Test Steps** | 1. Call `AppointmentService.create_appointment(patient, doctor, future_date, 10:00)` |
| **Test Data** | Date=today+1, Time=10:00, Status=PENDING |
| **Expected Result** | Returns `(appointment, None)`; appointment saved to database with correct fields |
| **Actual Result** | Appointment created; error=None |
| **Status** | Pass |

---

### TC-FR05-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR05-002 |
| **Requirement ID** | FR-05 |
| **Title** | Patient books appointment through the web UI |
| **Type** | [MANUAL] |
| **Objective** | Verify the full browser-based booking flow from specialty selection to confirmation |
| **Preconditions** | Patient logged in; at least one available doctor with open slots exists |
| **Test Steps** | 1. Navigate to `/patients/book-appointment/` <br>2. Select Specialty → Doctor → Date → Time slot → Add notes (optional) <br>3. Click **Confirm Appointment** |
| **Test Data** | Any available specialty, doctor, future date, and free time slot |
| **Expected Result** | Appointment is created with status=PENDING; user is redirected to appointments list; success message displayed |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR05-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR05-003 |
| **Requirement ID** | FR-05 |
| **Title** | Cannot book appointment in the past |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_cannot_book_past_appointment` |
| **Objective** | Verify that the service layer rejects appointments with a past date |
| **Preconditions** | Patient and doctor profiles exist |
| **Test Steps** | 1. Call `AppointmentService.create_appointment()` with `appointment_date = today - 1 day` |
| **Test Data** | Date=today-1, Time=10:00 |
| **Expected Result** | Returns `(None, error_message)`; error contains "past" |
| **Actual Result** | Returns None with error containing "past" |
| **Status** | Pass |

---

### TC-FR05-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR05-004 |
| **Requirement ID** | FR-05 |
| **Title** | Cannot book appointment with unavailable doctor |
| **Type** | [MANUAL] |
| **Objective** | Verify that `AppointmentService` rejects booking for a doctor with `is_available=False` |
| **Preconditions** | Doctor exists with `is_available=False` |
| **Test Steps** | 1. Set doctor.is_available=False <br>2. Call `AppointmentService.create_appointment()` for that doctor |
| **Test Data** | Doctor with is_available=False |
| **Expected Result** | Returns `(None, "Doctor is currently not accepting appointments")` |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-06: Prevent Double Booking

---

### TC-FR06-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR06-001 |
| **Requirement ID** | FR-06 |
| **Title** | Second booking for same doctor/date/time is rejected |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_prevent_double_booking` |
| **Objective** | Verify that the service layer blocks a second appointment at an already-booked slot |
| **Preconditions** | A PENDING or CONFIRMED appointment already exists at doctor/date/time |
| **Test Steps** | 1. Create first appointment at doctor=X, date=tomorrow, time=10:00 <br>2. Attempt to create second appointment with identical doctor/date/time |
| **Test Data** | Doctor=dr.test, Date=today+1, Time=10:00 |
| **Expected Result** | Second call returns `(None, error)`; error contains "already booked"; only one appointment exists |
| **Actual Result** | Second booking returns None; error contains "already booked" |
| **Status** | Pass |

---

### TC-FR06-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR06-002 |
| **Requirement ID** | FR-06 |
| **Title** | Receptionist cannot create conflicting appointment |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_cannot_create_duplicate_appointment` |
| **Objective** | Verify that the receptionist UI also prevents double-booking |
| **Preconditions** | A CONFIRMED appointment already exists at the target slot |
| **Test Steps** | 1. Log in as receptionist <br>2. Submit create-appointment form with same doctor/date/time as existing appointment |
| **Test Data** | Doctor=dr.test, Date=today+1, Time=10:00 |
| **Expected Result** | HTTP 302 redirect with error message; total appointments at that slot remains 1 |
| **Actual Result** | Redirect issued; appointment count=1 |
| **Status** | Pass |

---

## FR-07: View Patient Appointments

---

### TC-FR07-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR07-001 |
| **Requirement ID** | FR-07 |
| **Title** | Patient can view their appointments list |
| **Type** | [MANUAL] |
| **Objective** | Verify that the appointments list page loads and displays the patient's appointments |
| **Preconditions** | Patient logged in; at least one appointment exists for this patient |
| **Test Steps** | 1. Log in as patient <br>2. Navigate to My Appointments |
| **Test Data** | At least one existing appointment |
| **Expected Result** | HTTP 200; appointments list shows the patient's appointments with doctor name, date, time, and status |
| **Actual Result** | — |
| **Status** | Not Executed |

---

### TC-FR07-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR07-002 |
| **Requirement ID** | FR-07 |
| **Title** | Patient cannot access another patient's appointment details |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_patient_data_isolation` |
| **Objective** | Verify that patients are isolated from each other's data |
| **Preconditions** | Two patient accounts exist; patient A has an appointment |
| **Test Steps** | 1. Log in as patient B <br>2. GET `/patients/appointments/<patient_A_appointment_id>/` |
| **Test Data** | Appointment ID belonging to patient A |
| **Expected Result** | HTTP 404; patient B cannot see patient A's appointment |
| **Actual Result** | HTTP 404 |
| **Status** | Pass |

---

### TC-FR07-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR07-003 |
| **Requirement ID** | FR-07 |
| **Title** | Patient dashboard shows next upcoming appointment |
| **Type** | [MANUAL] |
| **Objective** | Verify that the patient dashboard highlights their next appointment |
| **Preconditions** | Patient has at least one PENDING or CONFIRMED appointment in the future |
| **Test Steps** | 1. Log in as patient <br>2. View dashboard |
| **Test Data** | One future appointment |
| **Expected Result** | Dashboard shows the soonest upcoming appointment details |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-08: Cancel Eligible Appointments

---

### TC-FR08-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR08-001 |
| **Requirement ID** | FR-08 |
| **Title** | Patient can cancel a future CONFIRMED appointment |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_cancel_appointment` |
| **Objective** | Verify that `AppointmentService.cancel_appointment()` correctly cancels a future appointment |
| **Preconditions** | A CONFIRMED appointment exists in the future |
| **Test Steps** | 1. Create a future CONFIRMED appointment <br>2. Call `AppointmentService.cancel_appointment(appointment)` |
| **Test Data** | Date=today+1, Time=10:00, Status=CONFIRMED |
| **Expected Result** | Returns `(True, None)`; appointment status updated to CANCELLED |
| **Actual Result** | Returns (True, None); status=CANCELLED |
| **Status** | Pass |

---

### TC-FR08-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR08-002 |
| **Requirement ID** | FR-08 |
| **Title** | Cannot cancel a past appointment |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_cannot_cancel_past_appointment` |
| **Objective** | Verify that the service layer rejects cancellation of past appointments |
| **Preconditions** | A past appointment exists (created via force_insert) |
| **Test Steps** | 1. Create past appointment directly <br>2. Call `AppointmentService.cancel_appointment()` |
| **Test Data** | Date=today-1, Status=CONFIRMED |
| **Expected Result** | Returns `(False, error_message)` |
| **Actual Result** | Returns (False, error) |
| **Status** | Pass |

---

### TC-FR08-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR08-003 |
| **Requirement ID** | FR-08 |
| **Title** | Patient cancels appointment through the web UI |
| **Type** | [MANUAL] |
| **Objective** | Verify the cancellation flow from the patient's appointments list |
| **Preconditions** | Patient logged in; a cancellable appointment exists |
| **Test Steps** | 1. Navigate to My Appointments <br>2. Click Cancel on an eligible appointment <br>3. Confirm cancellation |
| **Test Data** | Future PENDING or CONFIRMED appointment |
| **Expected Result** | Appointment status changes to CANCELLED; success message shown; appointment list refreshes |
| **Actual Result** | — |
| **Status** | Not Executed |

---

## FR-09: Doctor Appointment Schedule

---

### TC-FR09-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-001 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor can view their complete schedule |
| **Type** | [AUTO] → `DoctorScheduleTestCase.test_doctor_can_view_schedule` |
| **Objective** | Verify the doctor schedule page loads successfully |
| **Preconditions** | Doctor is logged in |
| **Test Steps** | 1. Log in as dr.test <br>2. GET `/doctors/schedule/` |
| **Test Data** | Doctor with existing appointments |
| **Expected Result** | HTTP 200; response contains "My Schedule" |
| **Actual Result** | HTTP 200; "My Schedule" found |
| **Status** | Pass |

---

### TC-FR09-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-002 |
| **Requirement ID** | FR-09 |
| **Title** | Schedule lists all doctor's appointments |
| **Type** | [AUTO] → `DoctorScheduleTestCase.test_schedule_shows_all_appointments` |
| **Objective** | Verify that all appointments assigned to the doctor are shown |
| **Preconditions** | Doctor has 3 appointments in the database |
| **Test Steps** | 1. Create 3 appointments for doctor <br>2. GET schedule page <br>3. Count items in `appointments` context |
| **Test Data** | 3 appointments for dr.test |
| **Expected Result** | `context['appointments']` contains exactly 3 items |
| **Actual Result** | 3 appointments in context |
| **Status** | Pass |

---

### TC-FR09-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-003 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor can filter schedule by status |
| **Type** | [AUTO] → `DoctorScheduleTestCase.test_schedule_filtering_by_status` |
| **Objective** | Verify that the status filter reduces the displayed appointments |
| **Preconditions** | Doctor has one PENDING and one CONFIRMED appointment |
| **Test Steps** | 1. GET `/doctors/schedule/?status=PENDING` |
| **Test Data** | status=PENDING |
| **Expected Result** | Only PENDING appointments shown; count=1 |
| **Actual Result** | 1 appointment returned with status=PENDING |
| **Status** | Pass |

---

### TC-FR09-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-004 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor can update appointment status |
| **Type** | [AUTO] → `DoctorAppointmentManagementTestCase.test_doctor_can_update_appointment_status` |
| **Objective** | Verify that a doctor can mark an appointment as COMPLETED |
| **Preconditions** | Doctor is logged in; appointment is in the future (PENDING) |
| **Test Steps** | 1. POST to `/doctors/appointments/<id>/update/` with status=COMPLETED |
| **Test Data** | status=COMPLETED, notes='Patient examined' |
| **Expected Result** | HTTP 302; appointment.status=COMPLETED in database |
| **Actual Result** | HTTP 302; status updated to COMPLETED |
| **Status** | Pass |

---

### TC-FR09-005
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-005 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor can add notes to an appointment |
| **Type** | [AUTO] → `DoctorAppointmentManagementTestCase.test_doctor_can_add_medical_notes` |
| **Objective** | Verify that notes can be added or updated on an appointment |
| **Preconditions** | Doctor is logged in; appointment exists |
| **Test Steps** | 1. POST to appointment update URL with notes field |
| **Test Data** | notes='Blood pressure: 120/80. Heart rate normal.' |
| **Expected Result** | HTTP 302; appointment.notes matches submitted text |
| **Actual Result** | HTTP 302; notes saved correctly |
| **Status** | Pass |

---

### TC-FR09-006
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-006 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor cannot access another doctor's appointment details |
| **Type** | [AUTO] → `DoctorAppointmentManagementTestCase.test_doctor_cannot_view_other_doctors_appointments` |
| **Objective** | Verify data isolation between doctors |
| **Preconditions** | Two doctor accounts; appointment belongs to doctor B |
| **Test Steps** | 1. Log in as doctor A <br>2. GET appointment detail URL for doctor B's appointment |
| **Test Data** | Appointment ID belonging to other doctor |
| **Expected Result** | HTTP 404 |
| **Actual Result** | HTTP 404 |
| **Status** | Pass |

---

### TC-FR09-007
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR09-007 |
| **Requirement ID** | FR-09 |
| **Title** | Doctor dashboard shows today's appointments |
| **Type** | [AUTO] → `DoctorDashboardTestCase.test_dashboard_shows_todays_appointments` |
| **Objective** | Verify that the dashboard context includes today's appointments |
| **Preconditions** | Doctor has an appointment today |
| **Test Steps** | 1. Create appointment for today (future time) <br>2. GET doctor dashboard |
| **Test Data** | Appointment date=today, time=23:00 |
| **Expected Result** | `context['today_count']`=1; appointment appears in `today_appointments` |
| **Actual Result** | today_count=1; appointment present in context |
| **Status** | Pass |

---

## FR-10: Receptionist Appointment Management

---

### TC-FR10-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR10-001 |
| **Requirement ID** | FR-10 |
| **Title** | Receptionist can create an appointment for a patient |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_can_create_appointment` |
| **Objective** | Verify that a receptionist can book an appointment on behalf of a patient |
| **Preconditions** | Receptionist logged in; patient and doctor exist |
| **Test Steps** | 1. POST to `/receptionist/appointments/create/` with valid data |
| **Test Data** | patient=patient.test, doctor=dr.test, date=today+1, time=10:00:00, status=CONFIRMED |
| **Expected Result** | HTTP 302; appointment created with status=CONFIRMED and created_by=receptionist |
| **Actual Result** | HTTP 302; appointment saved correctly |
| **Status** | Pass |

---

### TC-FR10-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR10-002 |
| **Requirement ID** | FR-10 |
| **Title** | Receptionist can search for patients by name |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_can_search_patients` |
| **Objective** | Verify the patient search functionality |
| **Preconditions** | Receptionist logged in; patient Jane Smith exists |
| **Test Steps** | 1. GET `/receptionist/patients/?search=Jane` |
| **Test Data** | search=Jane |
| **Expected Result** | HTTP 200; response contains "Jane" |
| **Actual Result** | HTTP 200; "Jane" found in response |
| **Status** | Pass |

---

### TC-FR10-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR10-003 |
| **Requirement ID** | FR-10 |
| **Title** | Receptionist can update appointment status |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_can_update_appointment_status` |
| **Objective** | Verify that a receptionist can confirm or update an appointment's status |
| **Preconditions** | Receptionist logged in; PENDING appointment exists |
| **Test Steps** | 1. POST to update-status URL with status=CONFIRMED |
| **Test Data** | status=CONFIRMED |
| **Expected Result** | Appointment status updated to CONFIRMED in database |
| **Actual Result** | Status updated to CONFIRMED |
| **Status** | Pass |

---

### TC-FR10-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR10-004 |
| **Requirement ID** | FR-10 |
| **Title** | Receptionist can filter appointments by date |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_receptionist_can_filter_appointments_by_date` |
| **Objective** | Verify date-based filtering in the appointments list |
| **Preconditions** | Receptionist logged in; appointment exists for today |
| **Test Steps** | 1. GET `/receptionist/appointments/?date=<today>` |
| **Test Data** | date=today's date |
| **Expected Result** | HTTP 200; today's appointments shown; patient name visible |
| **Actual Result** | HTTP 200; patient name found in response |
| **Status** | Pass |

---

### TC-FR10-005
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR10-005 |
| **Requirement ID** | FR-10 |
| **Title** | Non-receptionist role cannot access receptionist features |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_doctor_cannot_access_receptionist_features` |
| **Objective** | Verify RBAC blocks doctors from accessing receptionist URLs |
| **Preconditions** | Doctor is logged in |
| **Test Steps** | 1. Log in as dr.test <br>2. GET `/receptionist/appointments/create/` |
| **Test Data** | Doctor credentials |
| **Expected Result** | HTTP 302 or 403; access denied |
| **Actual Result** | HTTP 302 or 403 |
| **Status** | Pass |

---

## FR-11: Administrator Doctor Management

---

### TC-FR11-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-001 |
| **Requirement ID** | FR-11 |
| **Title** | Admin can create a new doctor |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_admin_can_add_doctor` |
| **Objective** | Verify that the admin can create a doctor account with a linked Doctor profile |
| **Preconditions** | Admin logged in; specialty exists |
| **Test Steps** | 1. POST to `/administrator/doctors/add/` with complete doctor data |
| **Test Data** | username=dr.johndoe, license=LIC001, specialty=Cardiology, qualification=MD |
| **Expected Result** | HTTP 302; User with role=DOCTOR created; Doctor profile linked with correct license |
| **Actual Result** | HTTP 302; doctor created correctly |
| **Status** | Pass |

---

### TC-FR11-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-002 |
| **Requirement ID** | FR-11 |
| **Title** | Admin cannot create doctor with duplicate email |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_cannot_add_doctor_with_duplicate_email` |
| **Objective** | Verify that duplicate email addresses are rejected |
| **Preconditions** | A user with email `duplicate@test.com` already exists |
| **Test Steps** | 1. POST to doctor add URL with email=duplicate@test.com |
| **Test Data** | email=duplicate@test.com |
| **Expected Result** | HTTP 200 (form re-displayed); form error on email field |
| **Actual Result** | HTTP 200; form error present |
| **Status** | Pass |

---

### TC-FR11-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-003 |
| **Requirement ID** | FR-11 |
| **Title** | Admin cannot create doctor with duplicate license number |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_cannot_add_doctor_with_duplicate_license` |
| **Objective** | Verify that duplicate license numbers are rejected |
| **Preconditions** | A doctor with license DUPLIC123 already exists |
| **Test Steps** | 1. POST to doctor add URL with license_number=DUPLIC123 |
| **Test Data** | license_number=DUPLIC123 |
| **Expected Result** | HTTP 200; form error on license_number field |
| **Actual Result** | HTTP 200; license_number error present |
| **Status** | Pass |

---

### TC-FR11-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-004 |
| **Requirement ID** | FR-11 |
| **Title** | Admin can edit doctor information |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_admin_can_edit_doctor` |
| **Objective** | Verify that editing a doctor updates the linked User and Doctor records |
| **Preconditions** | Admin logged in; doctor dr.test exists |
| **Test Steps** | 1. POST to `/administrator/doctors/<id>/edit/` with changed last_name, experience, availability |
| **Test Data** | last_name=Smith, experience_years=10, is_available=False |
| **Expected Result** | HTTP 302; user.last_name=Smith; doctor.experience_years=10; doctor.is_available=False |
| **Actual Result** | HTTP 302; all changes persisted |
| **Status** | Pass |

---

### TC-FR11-005
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-005 |
| **Requirement ID** | FR-11 |
| **Title** | Admin can delete a doctor who has no appointments |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_delete_doctor_without_appointments` |
| **Objective** | Verify that a doctor with no appointments is permanently deleted |
| **Preconditions** | Doctor with no appointments exists |
| **Test Steps** | 1. POST to `/administrator/doctors/<id>/delete/` |
| **Test Data** | Doctor with zero appointments |
| **Expected Result** | HTTP 302; User and Doctor records no longer exist in the database |
| **Actual Result** | HTTP 302; both records deleted |
| **Status** | Pass |

---

### TC-FR11-006
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-006 |
| **Requirement ID** | FR-11 |
| **Title** | Deleting doctor with appointments deactivates instead of deletes |
| **Type** | [AUTO] → `DoctorManagementTestCase.test_delete_doctor_with_appointments_deactivates` |
| **Objective** | Verify that a doctor with existing appointments is deactivated, not deleted |
| **Preconditions** | Doctor has at least one appointment |
| **Test Steps** | 1. POST to doctor delete URL |
| **Test Data** | Doctor with 1 appointment |
| **Expected Result** | HTTP 302; Doctor record still exists; user.is_active=False |
| **Actual Result** | HTTP 302; doctor deactivated, not deleted |
| **Status** | Pass |

---

### TC-FR11-007
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR11-007 |
| **Requirement ID** | FR-11 |
| **Title** | Admin can manage medical specialties (add, edit, delete) |
| **Type** | [AUTO] → `SpecialtyManagementTestCase` (5 tests) |
| **Objective** | Verify full CRUD for specialties |
| **Preconditions** | Admin logged in |
| **Test Steps** | Add: POST with name=Neurology; Edit: POST with updated description; Delete: POST on specialty without doctors |
| **Test Data** | Specialty name=Neurology |
| **Expected Result** | Each operation succeeds with HTTP 302 and correct database state |
| **Actual Result** | All 5 specialty tests pass |
| **Status** | Pass |

---

## FR-12: Administrator User Management

---

### TC-FR12-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-001 |
| **Requirement ID** | FR-12 |
| **Title** | Admin can view the users list |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_can_view_users_list` |
| **Objective** | Verify the users list page renders for the admin |
| **Preconditions** | Admin logged in |
| **Test Steps** | 1. GET `/administrator/users/` |
| **Test Data** | — |
| **Expected Result** | HTTP 200 |
| **Actual Result** | HTTP 200 |
| **Status** | Pass |

---

### TC-FR12-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-002 |
| **Requirement ID** | FR-12 |
| **Title** | Admin can edit a user's profile information |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_can_edit_user` |
| **Objective** | Verify that an admin can update a user's name and phone number |
| **Preconditions** | Admin logged in; patient.test exists |
| **Test Steps** | 1. POST to `/administrator/users/<id>/edit/` with first_name=Updated |
| **Test Data** | first_name=Updated, phone_number=555-1234 |
| **Expected Result** | HTTP 302; user.first_name=Updated; user.phone_number=555-1234 |
| **Actual Result** | HTTP 302; changes persisted |
| **Status** | Pass |

---

### TC-FR12-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-003 |
| **Requirement ID** | FR-12 |
| **Title** | Admin can change another user's role |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_can_change_user_role` |
| **Objective** | Verify that role changes are saved correctly and admin session is preserved |
| **Preconditions** | Admin logged in; patient.test has role=PATIENT |
| **Test Steps** | 1. POST to user edit URL with role=RECEPTIONIST |
| **Test Data** | role=RECEPTIONIST |
| **Expected Result** | HTTP 302 to users list; user.role=RECEPTIONIST; admin remains on admin dashboard |
| **Actual Result** | HTTP 302; role updated; admin session intact |
| **Status** | Pass |

---

### TC-FR12-004
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-004 |
| **Requirement ID** | FR-12 |
| **Title** | Admin can deactivate a user account |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_can_deactivate_user` |
| **Objective** | Verify that an admin can set is_active=False for another user |
| **Preconditions** | Admin logged in; patient.test is active |
| **Test Steps** | 1. POST to user edit URL with is_active=False |
| **Test Data** | is_active=False |
| **Expected Result** | HTTP 302; user.is_active=False |
| **Actual Result** | HTTP 302; is_active=False confirmed |
| **Status** | Pass |

---

### TC-FR12-005
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-005 |
| **Requirement ID** | FR-12 |
| **Title** | Admin cannot change their own role |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_cannot_change_own_role` |
| **Objective** | Verify self-role-change protection |
| **Preconditions** | Admin logged in |
| **Test Steps** | 1. POST to own user edit URL with role=PATIENT |
| **Test Data** | role=PATIENT (targeting admin's own account) |
| **Expected Result** | Form re-displayed (HTTP 200); admin.role remains ADMIN |
| **Actual Result** | HTTP 200; role unchanged |
| **Status** | Pass |

---

### TC-FR12-006
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-006 |
| **Requirement ID** | FR-12 |
| **Title** | Admin cannot deactivate their own account |
| **Type** | [AUTO] → `UserManagementTestCase.test_admin_cannot_deactivate_own_account` |
| **Objective** | Verify self-deactivation protection |
| **Preconditions** | Admin logged in |
| **Test Steps** | 1. POST to own user edit URL with is_active=False |
| **Test Data** | is_active=False (targeting admin's own account) |
| **Expected Result** | Form re-displayed (HTTP 200); admin.is_active remains True |
| **Actual Result** | HTTP 200; is_active unchanged |
| **Status** | Pass |

---

### TC-FR12-007
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-FR12-007 |
| **Requirement ID** | FR-12 |
| **Title** | Admin can filter users list by role and status |
| **Type** | [AUTO] → `UserManagementTestCase.test_users_list_filtering` |
| **Objective** | Verify that role and status query parameters filter the results correctly |
| **Preconditions** | Admin logged in; multiple users with different roles exist |
| **Test Steps** | 1. GET `/administrator/users/?role=ADMIN` <br>2. GET `/administrator/users/?status=active` |
| **Test Data** | role=ADMIN; status=active |
| **Expected Result** | First query shows admin user; second query shows active users only |
| **Actual Result** | Both queries return HTTP 200 with correct content |
| **Status** | Pass |

---

## Non-Functional Requirements

---

### TC-NFR02-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR02-001 |
| **Requirement ID** | NFR-02 (Security / RBAC) |
| **Title** | Patient cannot access admin dashboard |
| **Type** | [AUTO] → `AdminDashboardAccessTestCase.test_non_admin_cannot_access_dashboard` |
| **Objective** | Verify cross-role access is blocked |
| **Preconditions** | Patient user logged in |
| **Test Steps** | 1. Log in as patient.test <br>2. GET `/administrator/` |
| **Test Data** | patient.test credentials |
| **Expected Result** | HTTP 302 or 403 |
| **Actual Result** | HTTP 302 or 403 |
| **Status** | Pass |

---

### TC-NFR02-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR02-002 |
| **Requirement ID** | NFR-02 (Security / RBAC) |
| **Title** | Non-doctor cannot access doctor dashboard |
| **Type** | [AUTO] → `DoctorDashboardTestCase.test_non_doctor_cannot_access_dashboard` |
| **Objective** | Verify that patients cannot access the doctor's URL space |
| **Preconditions** | Patient user logged in |
| **Test Steps** | 1. Log in as patient.test <br>2. GET `/doctors/dashboard/` |
| **Test Data** | patient.test credentials |
| **Expected Result** | HTTP 302 or 403 |
| **Actual Result** | HTTP 302 or 403 |
| **Status** | Pass |

---

### TC-NFR02-003
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR02-003 |
| **Requirement ID** | NFR-02 (Security / RBAC) |
| **Title** | Non-receptionist cannot access receptionist dashboard |
| **Type** | [AUTO] → `ReceptionistWorkflowTestCase.test_patient_cannot_access_receptionist_dashboard` |
| **Objective** | Verify that patients cannot access the receptionist dashboard |
| **Preconditions** | Patient user logged in |
| **Test Steps** | 1. Log in as patient.test <br>2. GET `/receptionist/dashboard/` |
| **Test Data** | patient.test credentials |
| **Expected Result** | HTTP 302 or 403 |
| **Actual Result** | HTTP 302 or 403 |
| **Status** | Pass |

---

### TC-NFR03-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR03-001 |
| **Requirement ID** | NFR-03 (Validation) |
| **Title** | Cannot add specialty with duplicate name |
| **Type** | [AUTO] → `SpecialtyManagementTestCase.test_cannot_add_duplicate_specialty_name` |
| **Objective** | Verify case-insensitive uniqueness validation on specialty names |
| **Preconditions** | Cardiology specialty already exists |
| **Test Steps** | 1. POST to specialty add URL with name=Cardiology |
| **Test Data** | name=Cardiology |
| **Expected Result** | HTTP 200; form error on name field |
| **Actual Result** | HTTP 200; form error present |
| **Status** | Pass |

---

### TC-NFR04-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR04-001 |
| **Requirement ID** | NFR-04 (Usability) |
| **Title** | Admin dashboard displays all four statistics cards |
| **Type** | [AUTO] → `AppointmentViewingTestCase.test_dashboard_shows_statistics` |
| **Objective** | Verify that the admin dashboard renders correct statistical summaries |
| **Preconditions** | Admin logged in |
| **Test Steps** | 1. GET `/administrator/` |
| **Test Data** | — |
| **Expected Result** | Response contains "Total Doctors", "Total Patients", "Total Appointments", "Today's Appointments" |
| **Actual Result** | All four labels found in response |
| **Status** | Pass |

---

### TC-NFR07-001
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR07-001 |
| **Requirement ID** | NFR-07 (Data Isolation) |
| **Title** | Patient appointment data is isolated per user |
| **Type** | [AUTO] → `PatientAppointmentWorkflowTestCase.test_patient_data_isolation` |
| **Objective** | Verify that one patient cannot access another patient's appointment records |
| **Preconditions** | Two patient accounts; appointment belongs to patient A |
| **Test Steps** | 1. Log in as patient B <br>2. GET appointment detail URL for patient A's record |
| **Test Data** | Appointment ID of patient A |
| **Expected Result** | HTTP 404 |
| **Actual Result** | HTTP 404 |
| **Status** | Pass |

---

### TC-NFR07-002
| Field | Value |
|-------|-------|
| **Test Case ID** | TC-NFR07-002 |
| **Requirement ID** | NFR-07 (Data Isolation) |
| **Title** | Doctor appointment data is isolated per doctor |
| **Type** | [AUTO] → `DoctorAppointmentManagementTestCase.test_doctor_cannot_view_other_doctors_appointments` |
| **Objective** | Verify that one doctor cannot access another doctor's appointment records |
| **Preconditions** | Two doctor accounts; appointment belongs to doctor B |
| **Test Steps** | 1. Log in as doctor A <br>2. GET appointment detail URL for doctor B's record |
| **Test Data** | Appointment ID of doctor B |
| **Expected Result** | HTTP 404 |
| **Actual Result** | HTTP 404 |
| **Status** | Pass |
