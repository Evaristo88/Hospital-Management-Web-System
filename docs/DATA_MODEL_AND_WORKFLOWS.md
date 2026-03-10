# Data Model and Workflow Reference (Extended)

## 1. Data Modeling Principles
- prioritize patient identity consistency,
- minimize duplicated sensitive data,
- preserve referential integrity across modules,
- capture timestamps for traceability,
- support interoperability identifiers (FHIR/HL7).

## 2. Core Shared Constructs

### `TimeStampedModel`
Used by most entities to ensure:
- `created_at` evidence,
- `updated_at` change tracking.

### `EncryptedTextField`
Used for highly sensitive values so plaintext is not stored directly in DB rows.

## 3. Entity Catalog

### `accounts.User`
Purpose:
- authentication identity,
- role metadata,
- MFA status flags.

Critical fields:
- `role`,
- `mfa_enabled`,
- `must_rotate_password`.

### `accounts.UserMFASecret`
Purpose:
- stores encrypted TOTP shared secret,
- tracks verification state.

### `patients.Patient`
Purpose:
- master patient record.

Critical fields:
- `mrn` (unique),
- demographic and emergency contact fields,
- insurance reference.

### `appointments.Appointment`
Purpose:
- coordinates visit scheduling.

Relationships:
- patient FK,
- doctor FK.

### `ehr.ClinicalNote`
Purpose:
- clinical narratives and treatment planning.

Sensitive fields:
- `diagnosis` (encrypted),
- `treatment_plan` (encrypted).

Interoperability:
- `fhir_resource_id`.

### `laboratory.LabOrder`
Purpose:
- test ordering and result lifecycle.

Interoperability:
- `hl7_message_id`.

### `pharmacy.Prescription`
Purpose:
- medication orders and dispense workflow support.

### `billing.Invoice`
Purpose:
- financial charge lifecycle.

Sensitive fields:
- `insurance_claim_reference` (encrypted).

### `inventory.MedicationStock`
Purpose:
- stock quantity and reorder management.

### `audit.AuditLog`
Purpose:
- security and access event record for compliance.

## 4. Workflow: New Patient to Billing
1. receptionist registers patient,
2. appointment is created,
3. doctor documents note and treatment,
4. lab/pharmacy actions are initiated,
5. billing issues invoice,
6. audit events capture key interactions.

## 5. Workflow: Lab Order Lifecycle
1. doctor creates lab order,
2. lab tech processes specimen,
3. result summary is entered,
4. clinician reviews and updates treatment,
5. final state remains audit-traceable.

## 6. Workflow: Prescription Lifecycle
1. doctor creates prescription,
2. pharmacist verifies order,
3. dispense state updates,
4. inventory reflects stock movement,
5. audit trail records action chain.

## 7. Workflow: MFA Enrollment
1. authenticated user requests `setup_totp`,
2. secret generated and stored encrypted,
3. user scans provisioning URI,
4. user sends one-time code to `verify_totp`,
5. user profile is marked MFA enabled.

## 8. Data Protection Notes
- encrypted fields protect selected sensitive values,
- additional DB and disk encryption should still be applied,
- sensitive raw payloads should not be logged.

## 9. Data Quality and Validation Recommendations
- add stricter model validation for identifiers,
- normalize coding systems where relevant,
- add idempotency patterns for external integration endpoints,
- add duplicate detection for MRN and demographic merges.

## 10. Future Data Model Enhancements
1. care-team assignment entities,
2. consent and disclosure policy entities,
3. legal hold and retention metadata,
4. encounter and admission/discharge/transfer entities,
5. imaging and document storage metadata models.
