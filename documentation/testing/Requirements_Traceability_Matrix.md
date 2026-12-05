# Requirements Traceability Matrix (RTM)
## Hospital Appointment Management System (HAMS)

**Document Version:** 1.0  
**Date:** December 2026  

> **Coverage Key**
> - ✅ Covered — At least one test case exists and passes
> - ⚠️ Partial — Some scenarios covered, others are manual-only or missing
> - ❌ Not Covered — No test case addresses this requirement

---

## Functional Requirements Traceability

| Req. ID | Requirement Description | Test Case IDs | Test Type | Automated | Manual | Execution Status |
|---------|------------------------|---------------|-----------|-----------|--------|-----------------|
| **FR-01** | Patient self-registration | TC-FR01-001, TC-FR01-002, TC-FR01-003 | Functional, Validation | ❌ | ✅ | Not Executed (manual) |
| **FR-02** | User login and logout | TC-FR02-001 through TC-FR02-007 | Functional, Security | ✅ (5 auto) | ✅ (2 manual) | Auto: Pass · Manual: Not Executed |
| **FR-03** | Patient view available doctors | TC-FR03-001, TC-FR03-002, TC-FR03-003 | Functional, UI | ✅ (1 auto) | ✅ (2 manual) | Auto: Pass · Manual: Not Executed |
| **FR-04** | View available appointment times | TC-FR04-001, TC-FR04-002, TC-FR04-003 | Functional, Unit | ✅ (1 auto) | ✅ (2 manual) | Auto: Pass · Manual: Not Executed |
| **FR-05** | Book an appointment | TC-FR05-001, TC-FR05-002, TC-FR05-003, TC-FR05-004 | Functional, Validation | ✅ (2 auto) | ✅ (2 manual) | Auto: Pass · Manual: Not Executed |
| **FR-06** | Prevent double booking | TC-FR06-001, TC-FR06-002 | Functional, Integration | ✅ (2 auto) | ❌ | Pass |
| **FR-07** | View patient appointments | TC-FR07-001, TC-FR07-002, TC-FR07-003 | Functional, Security | ✅ (1 auto) | ✅ (2 manual) | Auto: Pass · Manual: Not Executed |
| **FR-08** | Cancel eligible appointments | TC-FR08-001, TC-FR08-002, TC-FR08-003 | Functional, Boundary | ✅ (2 auto) | ✅ (1 manual) | Auto: Pass · Manual: Not Executed |
| **FR-09** | Doctor appointment schedule | TC-FR09-001 through TC-FR09-007 | Functional, Security | ✅ (7 auto) | ❌ | Pass |
| **FR-10** | Receptionist appointment management | TC-FR10-001 through TC-FR10-005 | Functional, Integration | ✅ (5 auto) | ❌ | Pass |
| **FR-11** | Administrator doctor management | TC-FR11-001 through TC-FR11-007 | Functional, Validation | ✅ (7 auto) | ❌ | Pass |
| **FR-12** | Administrator user management | TC-FR12-001 through TC-FR12-007 | Functional, Security | ✅ (7 auto) | ❌ | Pass |

---

## Non-Functional Requirements Traceability

| Req. ID | Requirement Description | Test Case IDs | Test Type | Automated | Manual | Execution Status |
|---------|------------------------|---------------|-----------|-----------|--------|-----------------|
| **NFR-01** | Response time / performance | — | Performance | ❌ | ❌ | ❌ Not Covered |
| **NFR-02** | Role-based access security (RBAC) | TC-NFR02-001, TC-NFR02-002, TC-NFR02-003 + TC-FR02-005 | Security | ✅ (4 auto) | ✅ | Auto: Pass · Manual: Not Executed |
| **NFR-03** | Input validation and data integrity | TC-NFR03-001, TC-FR01-002, TC-FR05-003, TC-FR06-001, TC-FR11-002, TC-FR11-003 | Validation | ✅ (5 auto) | ✅ (1 manual) | Auto: Pass · Manual: Not Executed |
| **NFR-04** | Usability and navigation | TC-NFR04-001, TC-FR02-001 through TC-FR02-004 | UI / Rendering | ✅ (5 auto) | ✅ | Auto: Pass · Manual: Not Executed |
| **NFR-05** | Browser compatibility | — | Compatibility | ❌ | ❌ | ❌ Not Covered |
| **NFR-06** | System availability | — | Availability | ❌ | ❌ | ❌ Not Covered |
| **NFR-07** | Data isolation between users | TC-NFR07-001, TC-NFR07-002, TC-FR07-002, TC-FR09-006 | Security | ✅ (4 auto) | ❌ | Pass |
| **NFR-08** | Audit and session integrity | TC-FR12-005, TC-FR12-006 | Security | ✅ (2 auto) | ✅ | Auto: Pass · Manual: Not Executed |

---

## Automated Test Method → Requirement Mapping

The following table maps every automated test method in the codebase to its SRS requirement.

### `apps/admin_dashboard/tests.py`

| Test Class | Test Method | Requirement(s) | Status |
|------------|------------|----------------|--------|
| `AdminDashboardAccessTestCase` | `test_admin_can_access_dashboard` | FR-02 | ✅ Pass |
| `AdminDashboardAccessTestCase` | `test_non_admin_cannot_access_dashboard` | NFR-02 | ✅ Pass |
| `AdminDashboardAccessTestCase` | `test_unauthenticated_redirected_to_login` | FR-02 | ✅ Pass |
| `AppointmentViewingTestCase` | `test_admin_can_view_appointments_list` | FR-11, FR-12 | ✅ Pass |
| `AppointmentViewingTestCase` | `test_appointments_list_filtering_by_doctor` | FR-11 | ✅ Pass |
| `AppointmentViewingTestCase` | `test_appointments_list_filtering_by_status` | FR-11 | ✅ Pass |
| `AppointmentViewingTestCase` | `test_dashboard_shows_statistics` | NFR-04 | ✅ Pass |
| `DoctorManagementTestCase` | `test_admin_can_add_doctor` | FR-11 | ✅ Pass |
| `DoctorManagementTestCase` | `test_admin_can_edit_doctor` | FR-11 | ✅ Pass |
| `DoctorManagementTestCase` | `test_admin_can_view_doctor_details` | FR-11 | ✅ Pass |
| `DoctorManagementTestCase` | `test_admin_can_view_doctors_list` | FR-11 | ✅ Pass |
| `DoctorManagementTestCase` | `test_cannot_add_doctor_with_duplicate_email` | FR-11, NFR-03 | ✅ Pass |
| `DoctorManagementTestCase` | `test_cannot_add_doctor_with_duplicate_license` | FR-11, NFR-03 | ✅ Pass |
| `DoctorManagementTestCase` | `test_delete_doctor_with_appointments_deactivates` | FR-11 | ✅ Pass |
| `DoctorManagementTestCase` | `test_delete_doctor_without_appointments` | FR-11 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_admin_can_add_specialty` | FR-11 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_admin_can_edit_specialty` | FR-11 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_admin_can_view_specialties_list` | FR-11 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_can_delete_specialty_without_doctors` | FR-11 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_cannot_add_duplicate_specialty_name` | FR-11, NFR-03 | ✅ Pass |
| `SpecialtyManagementTestCase` | `test_cannot_delete_specialty_with_doctors` | FR-11 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_can_change_user_role` | FR-12 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_can_deactivate_user` | FR-12 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_can_edit_user` | FR-12 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_can_view_user_details` | FR-12 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_can_view_users_list` | FR-12 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_cannot_change_own_role` | FR-12, NFR-08 | ✅ Pass |
| `UserManagementTestCase` | `test_admin_cannot_deactivate_own_account` | FR-12, NFR-08 | ✅ Pass |
| `UserManagementTestCase` | `test_users_list_filtering` | FR-12 | ✅ Pass |

**Subtotal: 29 tests — all Pass**

---

### `apps/patients/tests.py`

| Test Class | Test Method | Requirement(s) | Status |
|------------|------------|----------------|--------|
| `PatientAppointmentWorkflowTestCase` | `test_patient_can_access_dashboard` | FR-02 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_patient_can_access_book_appointment_page` | FR-03 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_available_time_slots` | FR-04 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_create_appointment_success` | FR-05 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_prevent_double_booking` | FR-06 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_cannot_book_past_appointment` | FR-05 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_cancel_appointment` | FR-08 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_cannot_cancel_past_appointment` | FR-08 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_patient_data_isolation` | NFR-07 | ✅ Pass |
| `PatientAppointmentWorkflowTestCase` | `test_unauthorized_access_redirects` | NFR-02 | ✅ Pass |

**Subtotal: 10 tests — all Pass**

---

### `apps/doctors/tests.py`

| Test Class | Test Method | Requirement(s) | Status |
|------------|------------|----------------|--------|
| `DoctorDashboardTestCase` | `test_doctor_can_access_dashboard` | FR-02, FR-09 | ✅ Pass |
| `DoctorDashboardTestCase` | `test_non_doctor_cannot_access_dashboard` | NFR-02 | ✅ Pass |
| `DoctorDashboardTestCase` | `test_dashboard_shows_todays_appointments` | FR-09 | ✅ Pass |
| `DoctorScheduleTestCase` | `test_doctor_can_view_schedule` | FR-09 | ✅ Pass |
| `DoctorScheduleTestCase` | `test_schedule_shows_all_appointments` | FR-09 | ✅ Pass |
| `DoctorScheduleTestCase` | `test_schedule_filtering_by_status` | FR-09 | ✅ Pass |
| `DoctorScheduleTestCase` | `test_schedule_search_by_patient_name` | FR-09 | ✅ Pass |
| `DoctorAppointmentManagementTestCase` | `test_doctor_can_view_appointment_details` | FR-09 | ✅ Pass |
| `DoctorAppointmentManagementTestCase` | `test_doctor_cannot_view_other_doctors_appointments` | NFR-07 | ✅ Pass |
| `DoctorAppointmentManagementTestCase` | `test_doctor_can_update_appointment_status` | FR-09 | ✅ Pass |
| `DoctorAppointmentManagementTestCase` | `test_doctor_can_add_medical_notes` | FR-09 | ✅ Pass |
| `DoctorAppointmentManagementTestCase` | `test_update_view_accessible_for_active_appointments` | FR-09 | ✅ Pass |

**Subtotal: 12 tests — all Pass**

---

### `apps/receptionist/tests.py`

| Test Class | Test Method | Requirement(s) | Status |
|------------|------------|----------------|--------|
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_access_dashboard` | FR-02, FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_patient_cannot_access_receptionist_dashboard` | NFR-02 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_view_appointments_list` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_access_create_appointment_page` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_create_appointment` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_cannot_create_duplicate_appointment` | FR-06, FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_search_patients` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_view_patient_details` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_filter_appointments_by_date` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_can_update_appointment_status` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_receptionist_dashboard_shows_today_appointments` | FR-10 | ✅ Pass |
| `ReceptionistWorkflowTestCase` | `test_doctor_cannot_access_receptionist_features` | NFR-02 | ✅ Pass |

**Subtotal: 12 tests — all Pass**

---

### Empty Test Files (No Tests Implemented)

| File | Tests Present | Note |
|------|--------------|------|
| `apps/accounts/tests.py` | 0 | Placeholder only |
| `apps/appointments/tests.py` | 0 | Placeholder only |
| `apps/specialties/tests.py` | 0 | Placeholder only |
| `apps/doctors/tests.py` | ✅ 12 | Full coverage |

---

## Coverage Gap Analysis

### Requirements with No Automated Test Coverage

| Requirement | Gap Description | Recommended Action |
|-------------|----------------|-------------------|
| FR-01 (Registration) | No automated test for `PatientRegistrationView`. Manual test cases defined (TC-FR01-001 to -003) | Add `TestCase` for `PatientRegistrationView` POST |
| FR-07 (View appointments list) | No automated test for `PatientAppointmentsListView` page load | Add `test_patient_can_view_appointments_list` |
| FR-04 (Booked slots excluded) | Only the slot-count is tested; no test verifies that a booked slot is absent from the list | Add negative test to `PatientAppointmentWorkflowTestCase` |
| NFR-01 (Performance) | No load or response-time tests exist | Deferred; note in Test Plan |
| NFR-05 (Compatibility) | No cross-browser tests exist | Deferred; manual check on Chrome and Edge |
| NFR-06 (Availability) | No uptime or failover tests exist | Deferred to production phase |

### Total Coverage Summary

| Category | Total Requirements | Fully Automated | Partially Covered | Not Covered |
|----------|--------------------|----------------|-------------------|-------------|
| Functional (FR-01 to FR-12) | 12 | 8 | 4 | 0 |
| Non-Functional (NFR-01 to NFR-08) | 8 | 4 | 2 | 2 |
| **Total** | **20** | **12** | **6** | **2** |
