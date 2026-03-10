# HMS RBAC Matrix (Extended Baseline)

This document defines the current authorization baseline and an extension roadmap for stricter, context-aware access control.

## 1. Roles
- `ADMIN` – platform administration and emergency controls.
- `DOCTOR` – clinical diagnosis and treatment workflows.
- `NURSE` – care operations and treatment support.
- `PHARMACIST` – medication validation and dispensing.
- `LAB_TECH` – laboratory processing and result publication.
- `BILLING` – invoice, insurance, and payment processes.
- `RECEPTIONIST` – patient onboarding and appointment logistics.
- `AUDITOR` – compliance oversight and financial/access review.

## 2. Baseline Permission Matrix

| Module | ADMIN | DOCTOR | NURSE | PHARMACIST | LAB_TECH | BILLING | RECEPTIONIST | AUDITOR |
|---|---|---|---|---|---|---|---|---|
| Accounts | Full | No | No | No | No | No | No | Read (future endpoint) |
| Patients | Full | Read/Write | Read/Write | No | No | Read | Read/Write | Read |
| Appointments | Full | Read/Write | Read/Write | No | No | No | Read/Write | Read |
| EHR Notes | Full | Read/Write | Read/Write | No | No | No | No | Restricted Read |
| Lab Orders | Full | Read/Write | Read/Write | No | Read/Write | No | No | Read |
| Prescriptions | Full | Read/Write | Read/Write | Read/Write | No | No | No | Read |
| Billing | Full | No | No | No | No | Read/Write | No | Read/Write |
| Inventory | Full | No | No | Read/Write | No | No | No | Read |
| Audit Logs | Full | No | No | No | No | No | No | Read |

## 3. Critical Access Principles

### Principle 1: Least privilege
Every role only receives capabilities needed for expected duties.

### Principle 2: Separation of duties
Clinical actors cannot finalize billing-only workflows, and billing actors cannot access clinical note content.

### Principle 3: Accountability
Every access path should map to an identifiable user and auditable event.

### Principle 4: Context-aware constraints (next phase)
Role alone is not enough; assignment context (care team, shift, department, encounter) should be enforced.

## 4. Current Enforcement Points
- View-level role gate via `RolePermission`.
- Global authenticated default in DRF settings.
- Admin-only restrictions on privileged endpoints.

## 5. Known Gaps and Planned Enhancements

### Gap: no object-level policy enforcement
Planned:
- doctor sees only assigned patient panels,
- nurse sees only ward-assigned patients,
- auditor sees masked PHI by default.

### Gap: no break-glass emergency override
Planned:
- emergency access endpoint requiring reason and incident ticket,
- strict temporary scope,
- automatic compliance alert and mandatory review.

### Gap: no just-in-time privilege elevation
Planned:
- temporary privilege grants with expiration,
- dual approval for highly sensitive scopes.

## 6. Role-by-Role Clarifications

### ADMIN
- can manage user accounts and all modules,
- should require strongest MFA policy,
- should be monitored with higher alert sensitivity.

### DOCTOR
- access to clinical records and treatment workflows,
- should not have direct billing modifications.

### NURSE
- supports treatment execution and patient operations,
- should not issue final invoices or system-wide policy changes.

### PHARMACIST
- can process prescriptions and medication inventory,
- should not access full clinical note narratives unless explicitly justified.

### LAB_TECH
- processes lab orders and publishes results,
- no access to billing systems.

### BILLING
- manages invoices and insurance references,
- no access to diagnosis content.

### RECEPTIONIST
- manages registration and scheduling,
- no access to restricted clinical narratives.

### AUDITOR
- read-oriented access to logs and reports,
- preferably masked view for unnecessary PHI details.

## 7. Suggested Policy Test Cases
- doctor cannot update billing invoice,
- billing user cannot read EHR note fields,
- receptionist cannot create clinical note,
- lab tech cannot modify user records,
- auditor cannot mutate operational records.

## 8. Recommended Authorization Roadmap
1. Add object-level authorization in querysets.
2. Add department and care-team relationships.
3. Add policy decision layer for advanced rules.
4. Add authorization test suite with positive/negative cases.
5. Add periodic access recertification workflow.
