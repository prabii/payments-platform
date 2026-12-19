# ADR-014: Cache authorization permissions for 15 minutes

Status: Accepted (2026-03-04). Owner: Platform Security.

## Context
The authorization service reads role grants from PostgreSQL on every request. At peak checkout traffic the permissions table serves 42k reads per second and adds 38 ms p95 latency.

## Decision
We will cache resolved permissions in Redis with a 15-minute TTL per user.

## Rationale
Caching reduces database load on the permissions table by roughly 90 percent. Permission changes are rare and are performed by admins during business hours.

## Assumptions
Permission revocation does not need to take effect immediately; a delay of up to 15 minutes is acceptable. Authorization reads are the dominant load on the permissions database.

## Alternatives considered
Read replicas were rejected because replica lag made grants inconsistent. Event-driven cache invalidation was deferred because the event bus was not yet in production.
