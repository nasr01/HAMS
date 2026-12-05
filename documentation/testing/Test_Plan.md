# Test Plan
## Hospital Appointment Management System (HAMS)

**Document Version:** 1.0  
**Prepared By:** HAMS Development Team  
**Date:** December 2026  
**Project:** Hospital Appointment Management System  
**Technology Stack:** Django 6.1.4 · Python 3.12 · SQLite · HTML/CSS/JS

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Testing Objectives](#2-testing-objectives)
3. [Testing Scope](#3-testing-scope)
4. [Features to Be Tested](#4-features-to-be-tested)
5. [Features Not to Be Tested](#5-features-not-to-be-tested)
6. [Testing Strategy and Types](#6-testing-strategy-and-types)
7. [Test Environment](#7-test-environment)
8. [Test Data](#8-test-data)
9. [Entry Criteria](#9-entry-criteria)
10. [Exit Criteria](#10-exit-criteria)
11. [Roles and Responsibilities](#11-roles-and-responsibilities)
12. [Risks and Limitations](#12-risks-and-limitations)

---

## 1. Introduction

### 1.1 Purpose

This Test Plan defines the testing strategy, scope, resources, and schedule for validating the Hospital Appointment Management System (HAMS). It serves as the primary reference document for all testing activities and ensures that the system meets the functional and non-functional requirements specified in the HAMS Software Requirements Specification (SRS).

### 1.2 Project Overview

HAMS is a web-based hospital appointment management system built with the Django framework. It supports four distinct user roles — Administrator, Doctor, Patient, and Receptionist — each with its own dashboard, permissions, and functional scope.

The system handles:
- Patient self-registration and appointment booking
- Receptionist-managed appointment scheduling
- Doctor schedule viewing and appointment status updates
- Administrator management of users, doctors, and specialties

### 1.3 References

| Document | Version |
|----------|---------|
| HAMS Software Requirements Specification (SRS) | 1.0 |
| Django Testing Documentation | 6.1.4 |
| HAMS Source Code Repository | Current |

---

## 2. Testing Objectives

The primary objectives of this testing effort are:

1. **Verify Functional Correctness** — Confirm that every functional requirement (FR-01 through FR-12) in the SRS is correctly implemented and behaves as specified.
2. **Validate Role-Based Access Control (RBAC)** — Ensure that each user role can only access the resources and actions they are authorised to use; no role may elevate privileges or access another role's data.
3. **Confirm Data Integrity** — Verify that appointment booking, cancellation, and status updates are stored correctly and that double-booking is prevented at the service layer.
4. **Test Boundary and Validation Rules** — Confirm that form validation, duplicate-prevention logic, and date/time constraints behave correctly for both valid and invalid inputs.
5. **Assess Non-Functional Quality** — Evaluate performance, usability, security, and compatibility against the NFR requirements in the SRS.
6. **Support Traceability** — Map every test case back to its SRS requirement to demonstrate complete coverage.

---

## 3. Testing Scope

### 3.1 In Scope

| Area | Description |
|------|-------------|
| Authentication | Login, logout, session management, password handling |
| Patient module | Registration, dashboard, appointment booking, cancellation, appointment history |
| Doctor module | Dashboard, schedule view, appointment detail, status updates, notes |
| Receptionist module | Dashboard, appointment creation, patient search, status management |
| Admin module | User management, doctor management, specialty management, appointment oversight |
| RBAC | Permission enforcement across all four roles |
| Service layer | `AppointmentService` business logic (double-booking, past-date validation) |
| Data validation | Form field validation, uniqueness constraints, required fields |
| UI rendering | Template rendering, page titles, navigation, correct data display |

### 3.2 Out of Scope

- Medical records and clinical documentation
- Prescription and pharmacy management
- Laboratory and diagnostic results
- Payment processing and billing
- Email notification delivery
- Production deployment and infrastructure
- Third-party integrations
- Mobile native applications

---

## 4. Features to Be Tested

The following features map directly to SRS Functional Requirements:

| Requirement | Feature |
|-------------|---------|
| FR-01 | Patient Registration |
| FR-02 | User Login and Logout |
| FR-03 | Patient: View Available Doctors |
| FR-04 | Patient: View Available Appointment Time Slots |
| FR-05 | Patient: Book an Appointment |
| FR-06 | Prevent Double Booking (service layer) |
| FR-07 | Patient: View Own Appointment History |
| FR-08 | Patient: Cancel Eligible Appointments |
| FR-09 | Doctor: View Appointment Schedule |
| FR-10 | Receptionist: Appointment Management |
| FR-11 | Administrator: Doctor Management (CRUD) |
| FR-12 | Administrator: User Management |
| NFR-01 | Response time / performance |
| NFR-02 | Role-based access security |
| NFR-03 | Data validation and input integrity |
| NFR-04 | Usability and navigation |
| NFR-05 | Compatibility |
| NFR-06 | Availability |
| NFR-07 | Data isolation between users |
| NFR-08 | Audit and session integrity |

---

## 5. Features Not to Be Tested

The following are explicitly excluded from this test plan based on SRS scope boundaries:

- **Medical diagnosis and clinical decisions** — HAMS is a scheduling system only.
- **Payment and billing workflows** — Not included in the SRS.
- **Email and SMS notifications** — Backend email is set to console output; delivery is not tested.
- **File upload and document management** — Not in scope.
- **Performance under production load** — Load testing and stress testing are outside the current phase.
- **Django admin site (`/admin/`)** — The built-in Django admin is registered but is not part of the HAMS user interface.
- **Browser extensions and third-party plugins** — Not applicable.

---

## 6. Testing Strategy and Types

### 6.1 Functional Testing

Verifies that each SRS functional requirement is correctly implemented. Test cases specify exact inputs, steps, and expected outputs. Both positive (valid inputs) and negative (invalid/edge inputs) scenarios are included.

**Coverage:** FR-01 through FR-12  
**Method:** Manual test cases + automated Django `TestCase` classes

### 6.2 Unit Testing (Automated)

Tests individual components — primarily the `AppointmentService` class — in isolation using Django's `TestCase` framework with an in-memory SQLite database.

**Tool:** Django `TestCase` / `Client`  
**Location:** `apps/*/tests.py`

### 6.3 Integration Testing (Automated)

Tests that views, forms, models, and the service layer interact correctly end-to-end. The Django `Client` simulates HTTP requests including login sessions, POST submissions, and redirect chains.

**Coverage:** All view-to-database paths for each role  
**Method:** Automated via Django test client

### 6.4 Security and Permission Testing

Validates that RBAC is enforced at every access point. Tests confirm:
- Unauthenticated users are redirected to login.
- A user with role X cannot access a URL belonging to role Y.
- Patients cannot view other patients' appointments (data isolation).
- Doctors cannot view another doctor's appointments.
- An admin cannot accidentally alter their own role or deactivate their own account via the UI.

### 6.5 Validation Testing

Confirms that form validation rules reject invalid data:
- Duplicate usernames, emails, and license numbers
- Duplicate specialty names
- Empty required fields
- Appointment date/time constraint violations (past dates, double-booking)

### 6.6 UI / Rendering Testing

Confirms that templates render correctly:
- Correct page titles are displayed
- Key data fields are visible in the response
- Navigation links point to correct URLs
- Role-appropriate sidebars are shown

**Method:** `assertContains()` checks in automated tests; manual visual inspection for layout.

### 6.7 Regression Testing

After any bug fix or feature change, the full automated test suite (63 tests) is re-executed to confirm no existing behaviour is broken.

---

## 7. Test Environment

### 7.1 Development/Test Environment

| Component | Specification |
|-----------|--------------|
| Operating System | Windows 11 |
| Python Version | 3.12 |
| Django Version | 6.1.4 |
| Database (Test) | SQLite in-memory (`file:memorydb_default?mode=memory&cache=shared`) |
| Database (Dev) | SQLite file (`db.sqlite3`) |
| Browser | Google Chrome (latest), Microsoft Edge (latest) |
| Test Framework | Django `unittest.TestCase` |
| IDE | VS Code / Kiro IDE |

### 7.2 Test Database Strategy

Django's test runner automatically creates a fresh in-memory SQLite database for each test run. Each `TestCase` class runs in a transaction that is rolled back after the class completes, ensuring complete test isolation.

---

## 8. Test Data

### 8.1 Standard Test Users

| Username | Role | Password | Purpose |
|----------|------|----------|---------|
| `admin.test` | ADMIN | testpass123 | Admin feature tests |
| `dr.test` | DOCTOR | testpass123 | Doctor feature tests |
| `patient.test` | PATIENT | testpass123 | Patient feature tests |
| `receptionist.test` | RECEPTIONIST | testpass123 | Receptionist feature tests |
| `other.patient` | PATIENT | testpass123 | Data isolation tests |
| `dr.other` | DOCTOR | testpass123 | Doctor isolation tests |

### 8.2 Standard Test Records

| Entity | Sample Data |
|--------|-------------|
| Specialty | Cardiology – Heart and cardiovascular system |
| Doctor Profile | License: TEST123, Qualification: MD, 10 years experience, Fee: $150 |
| Patient Profile | DOB: 1990-01-01, Gender: F, Address: 123 Test St |
| Appointment | Date: today + 1 day, Time: 10:00, Status: PENDING |
| Past Appointment | Date: today − 1 day (created via `force_insert=True`) |

### 8.3 Boundary Test Data

| Scenario | Data |
|----------|------|
| Duplicate email | `duplicate@test.com` used twice |
| Duplicate license | `DUPLIC123` used twice |
| Duplicate specialty | `Cardiology` created twice |
| Past appointment | `date.today() - timedelta(days=1)` |
| Double booking | Same doctor, same date, same time, two calls |

---

## 9. Entry Criteria

Testing may begin when all of the following conditions are met:

1. All Django migrations have been applied successfully (`manage.py migrate` exits 0).
2. `manage.py check` reports no system check issues.
3. The Django development server starts without errors.
4. All source code changes are committed to the repository.
5. The `requirements.txt` dependencies are installed in the test environment.
6. Sample data (`create_sample_data.py`) can be loaded without errors (for manual testing).

---

## 10. Exit Criteria

Testing is considered complete when all of the following are satisfied:

1. All 63 automated tests pass with exit code 0.
2. All manual test cases in `Test_Cases.md` have been executed and have a recorded status (Pass / Fail / Deferred).
3. All SRS functional requirements (FR-01 to FR-12) have at least one passing test case mapped in the Requirements Traceability Matrix.
4. All identified defects are either resolved or formally deferred with justification.
5. The Test Execution Summary document is complete.
6. No test has a **Fail** status without a corresponding defect record or approved deferral.

---

## 11. Roles and Responsibilities

| Role | Responsibility |
|------|---------------|
| **Developer / Test Author** | Write and maintain automated test cases; fix defects identified during testing |
| **Test Reviewer** | Review manual test case results; verify that expected results match SRS requirements |
| **Project Supervisor** | Approve exit criteria; review the final Test Execution Summary |

---

## 12. Risks and Limitations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Time-dependent tests (past/future dates) may behave differently depending on the system clock | Medium | Medium | Use `timedelta` offsets relative to `date.today()` rather than fixed dates |
| SQLite in-memory database may not expose constraints present in production databases (e.g., PostgreSQL) | Low | Medium | Tests focus on application-layer validation; DB-level constraints are a secondary concern in the current phase |
| Manual UI tests depend on the developer's visual inspection, which is subjective | Medium | Low | Supplement manual tests with `assertContains` checks in automated tests where possible |
| The `force_insert=True` bypass used in some tests creates past appointments that skip service-layer validation | Low | Low | These tests are intentional and clearly documented; they test the cancellation boundary, not the creation path |
| Test suite execution time may exceed CI timeout for some environments | Low | Medium | Tests are structured to run in under 3 minutes on the development machine |
| No automated load testing is included in this plan | High | Medium | Deferred to a future performance testing phase; noted in Features Not to Be Tested |
