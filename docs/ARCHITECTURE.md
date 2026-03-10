# Secure HMS Architecture (Extended)

## Project Checklist Reference

For a full breakdown of completed and pending architectural phases, see [docs/TODO.md](TODO.md). This checklist tracks:
- Security-first design
- Core module implementation
- RBAC, MFA, audit, encryption, API hardening
- Pending integration, interoperability, stress testing, deployment, policy, and maintenance

Use this as a companion to the architecture document for planning and review.


## 1. Architectural Intent

The Secure HMS architecture is designed to balance three competing realities:

1. healthcare workflows are complex and tightly coupled,
2. data protection controls must be strict and auditable,
3. delivery speed matters for clinical operations and iterative deployment.

To satisfy these constraints, the current implementation uses a **modular monolith** backend and a **separate frontend portal**, both aligned to a security-first control model.

## 2. Why Modular Monolith First


### Advantages in this context

- simpler deployment and debugging during early phase,
- strong consistency for transactions spanning patient/clinical/billing entities,
- easier centralized authorization model,
- lower operational overhead than microservices in initial stage.


### Trade-offs

- tighter coupling than service mesh architectures,
- eventual scaling boundaries for independent module deployment,
- larger blast radius if runtime process fails.


### Mitigation strategy

- strict app boundaries by domain,
- clear service interfaces inside code,
- future extraction path documented per module.

## 3. Logical Layers

### Presentation Layer
- React-based portal with protected routes,
- login, MFA setup, and MFA verification flows,
- role-aware dashboard.

### API Layer
- DRF viewsets and serializers,
- JWT authentication,
- role-driven authorization checks,
- rate throttling and exception boundaries.

### Domain Layer
- apps partitioned by hospital function,
- dedicated entities and workflows per module,
- shared security primitives in `apps.common`.

### Data Layer
- PostgreSQL transactional persistence,
- app-layer encryption for selected sensitive fields,
- audit event storage.

## 4. Module Interaction Map

### Core relationships
- `patients` is the central identity anchor.
- `appointments`, `ehr`, `laboratory`, `pharmacy`, and `billing` all reference patient entities.
- `accounts` supplies actor identity and role metadata.
- `audit` captures request and auth lifecycle events across modules.

### Typical workflow chain
1. receptionist creates patient + appointment,
2. doctor creates clinical note,
3. doctor orders labs and prescriptions,
4. lab/pharmacy update statuses,
5. billing issues invoice,
6. audit trail records each material action.

## 5. Security Architecture Overview

### Identity and access
- custom user model with role enum,
- JWT auth as default API mechanism,
- TOTP enrollment and verification endpoints,
- role-gated endpoint access policies.

### Data protection
- encryption helper and encrypted field abstraction,
- no hardcoded secrets in source,
- environment variable driven key and secret loading.

### Defensive controls
- lockout mechanism for repeated failed login behavior,
- request throttling,
- browser/header hardening defaults,
- secure cookie defaults in backend profile.

### Traceability
- request middleware logs API activity metadata,
- auth signal logs capture login/logout events.

## 6. Infrastructure Topology

### Current local topology
- NGINX reverse proxy
  - routes HTTP traffic to backend,
  - injects baseline response security headers.
- Django + Gunicorn backend
  - serves API and documentation endpoints.
- PostgreSQL database
  - stores transactional and audit data.

### Future production topology
- managed load balancer + TLS termination,
- horizontal backend instances,
- managed database with failover,
- centralized logs/metrics/SIEM,
- secrets manager and key management service.

## 7. High Availability and Resilience Roadmap

### Availability targets (to be finalized)
- define SLO for API latency and uptime,
- define RPO/RTO for data recovery.

### Technical controls roadmap
- active/passive DB failover,
- read-replica strategy for reporting workloads,
- health-check driven rolling deployments,
- routine restore validation exercises,
- workload-based autoscaling.

## 8. Interoperability Architecture (FHIR-first)

### Current state
- internal schema includes FHIR and HL7 linkage fields.

### Next-stage architecture
- adapter service for FHIR resources,
- mapping profiles for patient, encounter, observation, medication resources,
- validation layer for schema conformance,
- queue-based retry model for outbound integration.

### Rationale for FHIR-first
- modern API ecosystem,
- broader long-term compatibility,
- easier incremental implementation for local pilot.

## 9. Security Boundary Summary

| Boundary | Control | Remaining Work |
|---|---|---|
| User → API | JWT + MFA + lockout | object-level data policies |
| API → DB | authz checks + encrypted fields | row-level policy and full masking |
| API → Logs | structured metadata | WORM/immutable archival |
| Edge → App | security headers + TLS-ready | production cert automation |

## 10. Architectural Risks and Mitigations

### Risk: over-permissive role scopes
- mitigation: add care-team and ward-level object restrictions.

### Risk: audit log growth and retention cost
- mitigation: retention policy tiers + external archival pipeline.

### Risk: token compromise on frontend storage
- mitigation: migrate to HttpOnly cookie/session gateway model in production.

### Risk: integration mismatch with external systems
- mitigation: contract tests and staging adapter harness.

## 11. Recommended Architecture Next Steps
1. Implement object-level authorization framework.
2. Add asynchronous tasks for audit export and integration retries.
3. Add SIEM integration adapter.
4. Implement backup lifecycle controller and restore verification job.
5. Introduce policy engine for consent and data disclosure rules.
