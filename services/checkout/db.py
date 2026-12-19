"""checkout-svc database settings (ADR-009)."""

# INC-4821: a pool of 10 exhausted connections at peak; keep 50 until load tested.
POOL_MAX = 50
POOL_MIN = 5
STATEMENT_TIMEOUT_MS = 3000
