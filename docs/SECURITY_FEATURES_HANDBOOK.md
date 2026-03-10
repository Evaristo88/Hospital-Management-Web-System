# Security Features Handbook (Beginner-Friendly, Detailed)

## Project Security Features Checklist

For a full checklist of implemented and pending security features, see [docs/TODO.md](TODO.md). This file tracks:
- Authentication, RBAC, MFA, audit, encryption, API hardening, and compliance features (complete)
- Hardware integration, interoperability, stress testing, policy engine, and maintenance (pending)

Use this as a companion to the handbook for review and planning.

This handbook explains each security feature used in this HMS in plain language.

For each feature, you will find:
- what it is,
- how it works,
- where it appears in the system,
- how to spot it,
- why we use it,
- strengths,
- weaknesses,
- fail-safe ideas,
- simple example.

---

## 1) Authentication (Who are you?)

### What it is
Authentication checks that a user really is who they claim to be.

### How it works here
- user sends username + password to token endpoint,
- server validates credentials,
- server returns JWT tokens if valid.

### How to spot it
- endpoint: `/api/v1/auth/token/`,
- code: accounts views and JWT serializer.

### Why we use it
Without authentication, anyone could read or change patient data.

### Strengths
- stateless token model scales well,
- works well with APIs and frontend apps.

### Weaknesses
- stolen token can be abused until expiration,
- requires careful token storage and rotation.

### Fail-safe ideas
- short access token lifetime,
- token rotation,
- forced logout on suspicious events.

### Simple example
User logs in, gets token, token is attached as `Authorization: Bearer <token>` for protected API requests.

---

## 2) Authorization / RBAC (What are you allowed to do?)

### What it is
Authorization decides what an authenticated user is allowed to access.

### How it works here
- every user has a role,
- endpoints define `allowed_roles`,
- permission class checks if user role is allowed.

### How to spot it
- code: `RolePermission` class and module viewsets.

### Why we use it
Doctors, nurses, billing clerks, and auditors should not all see the same data.

### Strengths
- simple and understandable,
- easy to audit.

### Weaknesses
- role-only checks can be too broad,
- does not yet enforce record-level context (e.g., only assigned patients).

### Fail-safe ideas
- default deny when role is missing,
- add object-level restrictions next.

### Example
Billing role can access invoices, but cannot access encrypted diagnosis notes.

---

## 3) MFA with TOTP (Second proof of identity)

### What it is
MFA means users prove identity with more than one factor.
TOTP is a code that changes every ~30 seconds in an authenticator app.

### How it works here
- setup endpoint generates a shared secret,
- user imports secret into authenticator,
- verify endpoint checks one-time code,
- account is marked as MFA enabled.

### How to spot it
- endpoints: `setup_totp` and `verify_totp`.

### Why we use it
Even if password is stolen, attacker still needs second factor.

### Strengths
- much stronger than password-only auth,
- low cost and widely supported.

### Weaknesses
- user may lose device,
- phishing still possible without phishing-resistant MFA.

### Fail-safe ideas
- backup recovery codes,
- helpdesk identity recovery procedure,
- high-risk action re-verification.

### Example
User enters password, then enters 6-digit app code before full account protection is considered active.

---

## 4) JWT Tokens (Temporary proof for API calls)

### What it is
JWT is a signed token carrying identity claims.

### How it works here
- server issues access + refresh tokens,
- access token used on API calls,
- refresh token rotates access token.

### How to spot it
- `SIMPLE_JWT` settings,
- auth endpoints in API surface.

### Why we use it
API clients need stateless, scalable session handling.

### Strengths
- no server-side session lookup per request,
- fast and scalable.

### Weaknesses
- token theft risk,
- difficult immediate revocation without extra strategy.

### Fail-safe ideas
- short lifetime,
- refresh rotation,
- blacklist/revocation controls,
- anomaly detection.

### Example
Access token expires quickly; refresh endpoint issues next access token.

---

## 5) Password Policy (Reduce weak credentials)

### What it is
Rules that make user passwords harder to guess.

### How it works here
- minimum length,
- similarity checks,
- common and numeric password rejection.

### How to spot it
- `AUTH_PASSWORD_VALIDATORS` in settings.

### Why we use it
Weak passwords are a common breach source.

### Strengths
- easy, immediate defense layer.

### Weaknesses
- users may still reuse passwords across sites,
- complexity alone does not stop phishing.

### Fail-safe ideas
- combine with MFA,
- encourage password manager use,
- rotation policy for privileged accounts.

---

## 6) Brute-force Lockout (Stop repeated guessing)

### What it is
A control that blocks repeated failed login attempts.

### How it works here
- failed attempts are counted by IP/username,
- threshold triggers temporary lockout.

### How to spot it
- `django-axes` in settings,
- auth backend includes Axes backend.

### Why we use it
Prevents password guessing attacks from trying unlimited attempts.

### Strengths
- simple and effective against basic credential attacks.

### Weaknesses
- can be abused for denial-of-service against users,
- shared IPs can create false positives.

### Fail-safe ideas
- tune lockout windows,
- add alerting and manual unlock process.

---

## 7) API Throttling (Rate limiting)

### What it is
Limits how many requests a client can make in a time window.

### How it works here
- separate limits for anonymous and authenticated users.

### How to spot it
- `DEFAULT_THROTTLE_CLASSES` and rates in DRF settings.

### Why we use it
Protects APIs from abuse spikes and accidental overload.

### Strengths
- reduces brute-force and spam pressure,
- improves stability.

### Weaknesses
- bad tuning can block valid heavy workflows.

### Fail-safe ideas
- role-sensitive limits,
- monitoring and dynamic threshold adjustments.

---

## 8) Encryption at Rest (Protect stored sensitive text)

### What it is
Encryption makes stored data unreadable without key.

### How it works here
- `EncryptedTextField` encrypts values before database write,
- decrypts values when reading.

### How to spot it
- fields such as diagnosis/treatment and insurance claim reference use encrypted field type.

### Why we use it
If database is exposed, encrypted fields reduce direct data disclosure risk.

### Strengths
- strong confidentiality boost for selected fields.

### Weaknesses
- key management becomes critical,
- encrypted fields may reduce query/filter convenience.

### Fail-safe ideas
- key rotation procedure,
- store keys in dedicated secret manager/HSM,
- split duties for key access.

---

## 9) Encryption in Transit (Protect network traffic)

### What it is
TLS encrypts data while moving across networks.

### How it works here
- production settings enforce SSL redirect and HSTS,
- reverse proxy setup ready for TLS termination.

### How to spot it
- production settings: HSTS and secure redirect options,
- NGINX edge role.

### Why we use it
Prevents eavesdropping and tampering during transit.

### Strengths
- essential baseline internet security.

### Weaknesses
- misconfiguration can downgrade security,
- certificate expiry can break service.

### Fail-safe ideas
- automate certificate renewal,
- monitor TLS config and expiry.

---

## 10) Secure Headers (Browser hardening)

### What it is
HTTP headers that reduce browser-side attack risk.

### How it works here
- `X-Frame-Options`,
- `X-Content-Type-Options`,
- referrer policy,
- proxy-level policy headers.

### How to spot it
- settings + nginx config.

### Why we use it
Helps reduce clickjacking and content-type confusion attacks.

### Strengths
- low cost and broad protection.

### Weaknesses
- incomplete without CSP and frontend secure coding.

### Fail-safe ideas
- add strong Content Security Policy,
- regular header scanning.

---

## 11) Audit Logging (Who did what, when?)

### What it is
Security event recording for traceability and investigation.

### How it works here
- middleware logs API request metadata,
- auth signals log login/logout,
- audit model stores actor/action/resource/ip/timestamp metadata.

### How to spot it
- `apps.audit.models`, middleware, and signals.

### Why we use it
Hospitals need accountability and legal evidence trails.

### Strengths
- helps detect misuse,
- supports incident response,
- supports compliance reporting.

### Weaknesses
- too much logging can increase storage and noise,
- poor redaction can leak sensitive info in logs.

### Fail-safe ideas
- redact sensitive values,
- retention and archival policy,
- immutable external log archive.

---

## 12) Secrets Management (Protect keys and credentials)

### What it is
Secrets are values like keys/passwords/tokens that must never be exposed.

### How it works here
- secrets are loaded from environment files/variables,
- placeholders provided in `.env.example`.

### How to spot it
- settings use `env("...")` for key config.

### Why we use it
Hardcoded secrets can leak through source control and build artifacts.

### Strengths
- separates code from sensitive runtime data.

### Weaknesses
- local `.env` files can still leak if mishandled.

### Fail-safe ideas
- use managed secret store in production,
- rotate secrets regularly,
- enforce secret scanning in CI.

---

## 13) Defensive Defaults (Fail closed)

### What it is
System denies access unless explicit permission exists.

### How it works here
- default DRF permission is authenticated-only,
- role checks explicitly allow known roles.

### Why we use it
Allow-by-default designs are risky in healthcare data systems.

### Strengths
- safer default behavior.

### Weaknesses
- can block valid operations if policies are incomplete.

### Fail-safe ideas
- policy review process,
- clear denied-access logs,
- emergency break-glass process.

---

## 14) How to Spot Security Features During Code Review
When reviewing this codebase, look for:
- authentication checks on every sensitive endpoint,
- explicit `allowed_roles` declarations,
- usage of encrypted fields for PHI/PII,
- absence of sensitive data in logs,
- lockout/throttling configuration presence,
- secure production settings and proxy headers,
- audit creation paths for sensitive actions.

---

## 15) Common Beginner Mistakes to Avoid
- storing plaintext secrets in source code,
- assuming role checks are enough without object-level controls,
- logging passwords/tokens in debug mode,
- using long-lived tokens without rotation,
- skipping backup restore testing,
- confusing “has security features” with “is compliant by default.”

---

## 16) Quick Security Self-Check (Beginner)
- Can unauthenticated users read patient data? (should be no)
- Can billing users read diagnosis text? (should be no)
- Are sensitive fields unreadable in DB dump without key? (should be yes)
- Are failed login bursts blocked? (should be yes)
- Are auth and high-risk actions visible in audit logs? (should be yes)

---

## 17) Final Beginner Guidance
Think of security as layers:
1. identify user,
2. authorize action,
3. protect data,
4. monitor behavior,
5. recover safely when something fails.

No single feature is enough alone. Security becomes strong when these controls work together and are continuously tested.
