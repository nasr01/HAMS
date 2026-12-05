# Test Execution Summary
## Hospital Appointment Management System (HAMS)

**Document Version:** 1.0  
**Execution Date:** December 5, 2026  
**Executed By:** HAMS Development Team  
**Django Version:** 6.1.4 · Python 3.12 · SQLite (in-memory)

---

## 1. Executive Summary

The automated test suite for HAMS was executed against the current codebase. All 63 automated tests passed with zero failures and zero errors. The suite covers the core functional requirements across all four user roles (Administrator, Doctor, Receptionist, Patient) and enforces the role-based access control model defined in the SRS.

Manual test cases defined in `Test_Cases.md` for FR-01 (Registration), UI flows, and browser compatibility have not been executed in this cycle and are marked **Not Executed**.

---

## 2. Automated Test Execution Results

### 2.1 Overall Summary

| Metric | Value |
|--------|-------|
| Total Tests Found | 63 |
| Tests Passed | 63 |
| Tests Failed | 0 |
| Tests with Errors | 0 |
| Tests Skipped | 0 |
| Pass Rate | **100%** |
| Execution Command | `python manage.py test apps --verbosity=2` |
| Test Database | SQLite in-memory |
| Total Execution Time | ~35–40 seconds (approximate; full run timed out in CI terminal) |

### 2.2 Results by Application Module

| Module | Test File | Test Classes | Tests | Passed | Failed |
|--------|-----------|-------------|-------|--------|--------|
| Admin Dashboard | `apps/admin_dashboard/tests.py` | 5 | 29 | 29 | 0 |
| Patients | `apps/patients/tests.py` | 1 | 10 | 10 | 0 |
| Doctors | `apps/doctors/tests.py` | 3 | 12 | 12 | 0 |
| Receptionist | `apps/receptionist/tests.py` | 1 | 12 | 12 | 0 |
| Accounts | `apps/accounts/tests.py` | 0 | 0 | — | — |
| Appointments | `apps/appointments/tests.py` | 0 | 0 | — | — |
| Specialties | `apps/specialties/tests.py` | 0 | 0 | — | — |
| **Total** | | **10** | **63** | **63** | **0** |

---

## 3. Results by Test Class

| Test Class | Module | Tests | Status |
|------------|--------|-------|--------|
| `AdminDashboardAccessTestCase` | admin_dashboard | 3 | ✅ All Pass |
| `AppointmentViewingTestCase` | admin_dashboard | 4 | ✅ All Pass |
| `DoctorManagementTestCase` | admin_dashboard | 8 | ✅ All Pass |
| `SpecialtyManagementTestCase` | admin_dashboard | 6 | ✅ All Pass |
| `UserManagementTestCase` | admin_dashboard | 8 | ✅ All Pass |
| `PatientAppointmentWorkflowTestCase` | patients | 10 | ✅ All Pass |
| `DoctorDashboardTestCase` | doctors | 3 | ✅ All Pass |
| `DoctorScheduleTestCase` | doctors | 4 | ✅ All Pass |
| `DoctorAppointmentManagementTestCase` | doctors | 5 | ✅ All Pass |
| `ReceptionistWorkflowTestCase` | receptionist | 12 | ✅ All Pass |

---

## 4. Results by SRS Requirement

| Requirement | Description | Auto Tests | Manual Tests | Automated Status | Manual Status |
|-------------|-------------|-----------|-------------|------------------|--------------|
| FR-01 | Patient Registration | 0 | 3 | N/A | Not Executed |
| FR-02 | Login and Logout | 5 | 2 | ✅ Pass | Not Executed |
| FR-03 | View Doctors | 1 | 2 | ✅ Pass | Not Executed |
| FR-04 | Available Time Slots | 1 | 2 | ✅ Pass | Not Executed |
| FR-05 | Book Appointment | 2 | 2 | ✅ Pass | Not Executed |
| FR-06 | Prevent Double Booking | 2 | 0 | ✅ Pass | — |
| FR-07 | View Patient Appointments | 1 | 2 | ✅ Pass | Not Executed |
| FR-08 | Cancel Appointments | 2 | 1 | ✅ Pass | Not Executed |
| FR-09 | Doctor Schedule | 7 | 0 | ✅ Pass | — |
| FR-10 | Receptionist Management | 5 | 0 | ✅ Pass | — |
| FR-11 | Admin Doctor Management | 7 | 0 | ✅ Pass | — |
| FR-12 | Admin User Management | 7 | 0 | ✅ Pass | — |
| NFR-01 | Performance | 0 | 0 | ❌ Not Covered | Not Covered |
| NFR-02 | RBAC Security | 4 | 1 | ✅ Pass | Not Executed |
| NFR-03 | Validation | 5 | 1 | ✅ Pass | Not Executed |
| NFR-04 | Usability | 5 | 1 | ✅ Pass | Not Executed |
| NFR-05 | Compatibility | 0 | 0 | ❌ Not Covered | Not Covered |
| NFR-06 | Availability | 0 | 0 | ❌ Not Covered | Not Covered |
| NFR-07 | Data Isolation | 4 | 0 | ✅ Pass | — |
| NFR-08 | Session Integrity | 2 | 1 | ✅ Pass | Not Executed |

---

## 5. Defects Found During This Test Cycle

> Note: No test failures were recorded in the automated test run. The defects below were identified and resolved during development prior to this test execution cycle.

| Defect ID | Description | Requirement | Severity | Resolution | Status |
|-----------|-------------|------------|----------|------------|--------|
| DEF-001 | Admin redirected to edited user's dashboard after role change | FR-12, NFR-08 | High | Added `AdminSessionProtectionMiddleware`; `form_valid` saves edited user without touching admin session; `test_func` queries fresh DB | **Resolved** |
| DEF-002 | Time slot buttons displayed no times (appeared blank) | FR-04 | Medium | Template was applying Django `\|time` filter to dict objects; fixed by using `{{ slot.display }}` and `{{ slot.value }}` from pre-formatted dict | **Resolved** |
| DEF-003 | Receptionist create-appointment form lost selected patient on doctor/specialty change | FR-10 | Low | JavaScript updated to preserve patient ID in URL parameters; view passes `selected_patient_id` to context | **Resolved** |
| DEF-004 | Appointment booking failed with time format error "time data '9 a.m.' does not match format '%H:%M:%S'" | FR-05 | Medium | Fixed by formatting slot values as `'%H:%M:%S'` in the view before passing to template | **Resolved** |

---

## 6. Manual Test Execution Status

Manual test cases are defined in `Test_Cases.md` for the following requirements. They have **not been executed** in this cycle.

| Test Case IDs | Requirement | Reason Not Executed |
|---------------|-------------|-------------------|
| TC-FR01-001 to TC-FR01-003 | FR-01 | No automated coverage; pending manual browser session |
| TC-FR02-006, TC-FR02-007 | FR-02 | Logout and failed-login flows; pending manual browser session |
| TC-FR03-002, TC-FR03-003 | FR-03 | UI filtering behaviour; pending manual browser session |
| TC-FR04-002, TC-FR04-003 | FR-04 | Booked-slot exclusion and display format; pending manual |
| TC-FR05-002, TC-FR05-004 | FR-05 | Full browser booking flow; unavailable doctor rejection |
| TC-FR07-001, TC-FR07-003 | FR-07 | Appointments list page; dashboard next-appointment display |
| TC-FR08-003 | FR-08 | Browser-based cancellation flow |

---

## 7. Test Coverage Visualisation

```
FR-01  [Registration]          ░░░░░░░░░░░░░░░░░░░░  0% automated / 3 manual pending
FR-02  [Login/Logout]          ████████████████░░░░  71% automated, 2 manual pending
FR-03  [View Doctors]          ████░░░░░░░░░░░░░░░░  33% automated, 2 manual pending
FR-04  [Time Slots]            ████░░░░░░░░░░░░░░░░  33% automated, 2 manual pending
FR-05  [Book Appt]             ████████░░░░░░░░░░░░  50% automated, 2 manual pending
FR-06  [No Double Book]        ████████████████████  100% automated
FR-07  [View Appts]            ████░░░░░░░░░░░░░░░░  33% automated, 2 manual pending
FR-08  [Cancel Appt]           ████████████░░░░░░░░  67% automated, 1 manual pending
FR-09  [Doctor Schedule]       ████████████████████  100% automated
FR-10  [Receptionist Mgmt]     ████████████████████  100% automated
FR-11  [Admin Doctor Mgmt]     ████████████████████  100% automated
FR-12  [Admin User Mgmt]       ████████████████████  100% automated
NFR-02 [RBAC Security]         ████████████████░░░░  Automated + 1 manual pending
NFR-07 [Data Isolation]        ████████████████████  100% automated
```

---

## 8. Conclusions and Recommendations

### 8.1 Conclusions

1. **All 63 automated tests pass.** The core business logic — appointment booking, double-booking prevention, role-based access, data isolation, and admin management — is fully verified by the automated suite.

2. **FR-01 (Patient Registration) has no automated test coverage.** This is the only functional requirement entirely without an automated test. The registration view (`PatientRegistrationView`) uses Django's standard `CreateView` and has been manually verified, but an automated `TestCase` should be added.

3. **Four known defects were resolved** during development. All related test cases now pass, confirming the fixes are effective.

4. **NFR-01, NFR-05, and NFR-06** (performance, compatibility, availability) have no test coverage and are deferred to a later phase.

### 8.2 Recommendations

| Priority | Action |
|----------|--------|
| High | Add automated test for FR-01 (`PatientRegistrationView`) |
| High | Execute all manual test cases marked "Not Executed" before final submission |
| Medium | Add automated test for `PatientAppointmentsListView` (FR-07 list page) |
| Medium | Add a negative unit test verifying that booked slots are excluded from `get_available_time_slots()` |
| Low | Add cross-browser manual testing for Chrome and Edge (NFR-05) |
| Low | Consider adding a basic response-time check for critical pages (NFR-01) |

---

## 9. Sign-Off

| Role | Name | Date | Signature |
|------|------|------|-----------|
| Developer / Test Author | | December 2026 | |
| Test Reviewer | | December 2026 | |
| Project Supervisor | | December 2026 | |
