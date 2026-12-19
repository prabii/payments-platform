# ADR-009: Use PostgreSQL for payment ledger writes

Status: Accepted (2025-11-20). Owner: Payments Core.

## Decision
Payment ledger writes go to a single PostgreSQL primary with serializable transactions.

## Rationale
Transactional consistency across debit and credit entries is a hard requirement. PostgreSQL gives us multi-row ACID transactions that the team already operates well.

## Assumptions
Payment writes remain within one bounded context owned by checkout-svc. Write volume stays below 5k transactions per second for the next 18 months.

## Alternatives considered
MongoDB was considered but rejected because multi-document transactions added operational risk for this workflow.
