# Security Go-Live Checklist (Extended)

## A) Identity and Access
- [ ] All privileged users have MFA enabled and verified.
- [ ] Default admin credentials are removed.
- [ ] Inactive or stale accounts are disabled.
- [ ] Role assignments are reviewed and approved by leadership.
- [ ] Access recertification process is documented.

## B) Secrets and Key Management
- [ ] `DJANGO_SECRET_KEY` generated using secure random source.
- [ ] `DATA_ENCRYPTION_KEY` generated and stored outside code.
- [ ] Secrets are injected by secret manager in production.
- [ ] Key rotation policy is documented and tested.
- [ ] No secrets appear in git history or build logs.

## C) Transport and Edge Security
- [ ] TLS certificates valid and auto-renew tested.
- [ ] HTTPS redirect enforced in production.
- [ ] HSTS enabled and validated.
- [ ] Reverse proxy security headers validated.

## D) Data Protection
- [ ] Database storage encryption enabled at infrastructure layer.
- [ ] Sensitive app fields use encrypted field types where needed.
- [ ] Backup encryption verified.
- [ ] Data retention policy by record type is approved.
- [ ] Deletion/anonymization workflow prepared where legally required.

## E) Logging, Monitoring, and Detection
- [ ] Audit logs enabled for API and auth events.
- [ ] Sensitive payload values are redacted from logs.
- [ ] Log forwarding to SIEM configured.
- [ ] Alerts configured for suspicious access patterns.
- [ ] Time synchronization verified across hosts for accurate forensics.

## F) Vulnerability and Security Testing
- [ ] Dependency vulnerability scans completed.
- [ ] Static analysis completed.
- [ ] Dynamic security tests completed.
- [ ] Container image scans completed.
- [ ] Penetration testing completed and findings remediated.

## G) Availability and Recovery
- [ ] Backup jobs running and monitored.
- [ ] Restoration drill completed successfully.
- [ ] Disaster recovery roles and runbooks documented.
- [ ] Capacity and stress testing meet expected load.

## H) Compliance and Legal Readiness
- [ ] HIPAA + GDPR gap assessment completed.
- [ ] DPIA / risk assessment documented.
- [ ] Breach notification process approved.
- [ ] Vendor agreements and data-processing terms reviewed.

## I) Operational Readiness
- [ ] Incident response contacts and escalation paths confirmed.
- [ ] Security training completed for admins and operators.
- [ ] Patch management cadence established.
- [ ] Change management and rollback procedures documented.
