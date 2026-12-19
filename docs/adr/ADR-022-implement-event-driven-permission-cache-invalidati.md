# ADR-022: Implement event-driven permission cache invalidation

Status: Accepted (2026-12-19). Owner: Priya Raman. Service: authz-svc.

Supersedes ADR-014.

## Decision
Replace or supplement the 15-minute static Redis TTL cache with event-driven cache invalidation to ensure authorization grants are revoked within 60 seconds of account offboarding in compliance with SEC-022.

## Rationale
- ADR-014 assumed that permission revocation does not need to take effect immediately and that a delay of up to 15 minutes is acceptable. (source: SRC-ADR-014)
- Compliance control SEC-022 requires all access, including cached authorization grants, to be revoked within 60 seconds upon offboarding. (source: SRC-SEC-022)
- The team recognized that event-driven invalidation is needed rather than relying on TTL expiration to satisfy SEC-022. (source: SRC-SES-1216)

---
Recorded by WhyTrace AI: critic PASS, approved by Priya Raman in CASE-950712.
