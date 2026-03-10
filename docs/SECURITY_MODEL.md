# Security Model and Control Framework (Extended)

## Project Security Checklist

For a detailed checklist of completed and pending security controls, see [docs/TODO.md](TODO.md). This file tracks:
- Implemented identity, access, encryption, audit, and abuse controls
- Pending hardware integration, interoperability, stress testing, policy, and maintenance

Use this as a companion to the security model for planning and compliance review.

## 1. Security Objectives
The security model is built around the CIA triad plus auditability:
- **Confidentiality**: prevent unauthorized disclosure of PHI/PII.
- **Integrity**: prevent unauthorized or undetected data tampering.
- **Availability**: preserve system function during peak and adverse conditions.
- **Auditability**: maintain legally defensible event trails.

## 2. Threat Categories Considered

### External threats
- credential stuffing,
- API abuse/flooding,
- token theft,
- interception on insecure channels,
- dependency supply-chain compromise.

### Internal threats
- over-privileged accounts,
- inappropriate record access by legitimate users,
- accidental data leakage via logs/exports,
- weak operational processes.

## 3. Control Layers

### Layer A: Identity controls
- custom user model with role attributes,
- JWT-based auth flows,
- TOTP MFA setup/verify.

### Layer B: Access controls
- authenticated-by-default API posture,
- role-based endpoint checks,
- admin-only access on high-risk endpoints.

### Layer C: Data controls
- encrypted field abstraction for sensitive values,
- secret loading from environment variables,
- no plaintext credential storage in repo.

### Layer D: Abuse controls
- lockout mechanism,
- request throttling,
- secure headers and browser protections.

### Layer E: Detection and traceability
- request metadata audit middleware,
- auth event signal logging,
- structured logs for monitoring.

## 4. Security Control Mapping (Current)

| Risk | Current Control | Status |
|---|---|---|
| Password guessing | `django-axes` lockout | Implemented |
| API overuse | DRF throttling | Implemented |
| Unauthorized API use | JWT + default auth required | Implemented |
| Privilege misuse | role checks | Partially implemented |
| PHI exposure at rest | encrypted field type | Partially implemented |
| Inadequate audit trail | audit model + middleware + signals | Implemented baseline |
| Session hijack risks | short JWT lifetime + rotation | Implemented baseline |

## 5. Security Maturity Gaps

### Gap 1: Object-level authorization
Role controls exist, but record-level ownership/context controls still need implementation.

### Gap 2: Production-grade token handling
Frontend local storage is acceptable for local dev, not ideal for hardened production.

### Gap 3: Key lifecycle management
Encryption key rotation and escrow process are not yet implemented.

### Gap 4: Centralized detection pipeline
Audit and logs exist locally but are not yet exported to SIEM with automated alerts.

## 6. Fail-safe Design Guidance
- deny by default on unknown policy outcomes,
- fail closed when policy engine unavailable,
- queue or retry non-critical integrations without blocking clinical core operations,
- maintain break-glass procedure with strict audit and after-action review.

## 7. Security Monitoring Recommendations

### High-priority alerts
- repeated failed logins from same IP/user,
- repeated MFA verification failures,
- unusual access volume by single user,
- after-hours access to large patient sets,
- admin role modifications.

### Reporting cadences
- daily auth failure summary,
- weekly privileged account report,
- monthly access recertification evidence package,
- quarterly incident drill report.

## 8. Hardening Checklist (Engineering)
- implement object-level access checks,
- add CSP and stricter browser policy headers at edge,
- add tamper-evident audit export strategy,
- add dependency and image scans to CI,
- add secret scanning gate in commit pipeline,
- run regular security regression suite.

## 9. Hardening Checklist (Operations)
- enforce MFA on all privileged users,
- rotate credentials and encryption keys by policy,
- verify backups with restoration drills,
- maintain asset inventory and patch schedule,
- run penetration test and remediation cycles.

## 10. Security Roadmap (Phased)

### Phase A (current)
- role-based security baseline,
- encrypted fields,
- MFA primitives,
- audit baseline.

### Phase B
- object-level policy engine,
- SIEM integration,
- immutable audit archive,
- break-glass workflow.

### Phase C
- advanced anomaly detection,
- automated policy validation,
- formal continuous compliance reporting.
