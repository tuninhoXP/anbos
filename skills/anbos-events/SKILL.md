---
name: anbos-events
description: "Design durable event-driven backbones: outbox, event envelopes, webhooks ingress, at-least-once delivery, dedupe, retries, dead letters, schedules and durable work items that wake agents and automations. Use for webhooks, queues, triggers, background jobs and agent task scheduling."
metadata:
  version: "0.3.0"
---
# anbos-events

Events are the nervous system of a digital operation: something happens, the right worker (human, automation or agent) wakes up, and nothing gets lost when a server restarts.

## Use when
- Reacting to anything: a sale, a message, a payment, a deadline, a sensor, a schedule.
- Connecting external systems through webhooks, or running background or agent work.

## Procedure
1. **Name events as facts in past tense** (`booking.created`, `payment.failed`, `class.starting_soon`); commands are separate (`send_reminder`).
2. **Envelope** (see [event template](../../templates/event.json), CloudEvents-compatible): id, type, version, tenant_id, occurred_at, subject, correlation_id, causation_id, data (references, not sensitive payloads).
3. **Transactional outbox**: domain change and event row in the same transaction; a relay publishes. No "save then hope to publish".
4. **Webhook ingress**: verify signature, timestamp window and replay; resolve tenant from verified connection, not from payload; persist raw event; return 2xx fast; process asynchronously.
5. **Delivery is at least once**: consumers dedupe by (tenant, event id, consumer); handlers idempotent; ordering only per explicit key.
6. **Retries**: exponential backoff with jitter and max attempts; classify errors (retryable, permanent, needs human); dead-letter queue visible to an owner with replay tooling.
7. **Time-based triggers**: schedules (cron) and delayed events ("24h before class") are events too, stored durably, timezone-aware, catch-up policy after downtime defined.
8. **Work items** (see [work item template](../../templates/work-item.json)): `queued → leased → running → succeeded | failed | waiting_approval | canceled`; lease with expiry, fencing token, bounded attempts, deadline, assignee (human/agent/automation), completion evidence.
9. **Agent wake-up**: an event creates or updates a work item; the runtime picks it by lease; the agent receives the work item reference, not the whole world.
10. **Offline-first clients** (field apps, PWAs, mobile): the device keeps its own outbox (IndexedDB/SQLite); each action is an event with a client UUID, client timestamp and device info; sync sends in order and stops at the first event waiting for a dependency (e.g. photo not uploaded); the server stores an append-only log, is idempotent by UUID and ownership, measures clock skew and flags divergent timestamps; snapshots never overwrite pending local events.
11. **Infrastructure**: start with database outbox + worker table (Postgres `SKIP LOCKED`, or a Durable Object/queue in serverless); add a broker or workflow engine only when throughput or fan-out demand it.
12. **Event catalog**: documented list of types, schemas, producers, consumers and owners; schema evolution additive.

## Anti-patterns
Fire-and-forget HTTP calls between services; doing heavy work inside the webhook request; events carrying full personal data; infinite retries; cron scripts with no record of runs; agents polling everything.

## Checks
Duplicate-event, offline-recovery and unknown-delivery scenarios pass; killing a worker mid-task leads to reclaim without duplicate effect; DLQ has an owner and alert.

## Outputs
Event catalog; outbox and relay design; webhook ingress spec; retry/DLQ policy; work item state machine; scheduler design.

## Composition
Process design in [anbos-automation](../anbos-automation/SKILL.md); assignment in [anbos-collaboration](../anbos-collaboration/SKILL.md); monitoring in [anbos-observability](../anbos-observability/SKILL.md).
