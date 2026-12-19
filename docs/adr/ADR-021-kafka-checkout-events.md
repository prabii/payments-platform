# ADR-021: Publish checkout domain events to Kafka

Status: Accepted (2026-05-02). Owner: Checkout.

## Decision
checkout-svc publishes OrderPlaced and PaymentCaptured events to Kafka.

## Rationale
Downstream services need ordered, replayable events without coupling to the checkout database.

## Assumptions
Consumers can tolerate at-least-once delivery and deduplicate by event id.
