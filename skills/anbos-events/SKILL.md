---
name: anbos-events
description: "Design durable event-driven workflows and agent task scheduling. Use for webhooks, queues, outbox and retries."
metadata:
  version: "0.2.0"
---
# anbos-events

## Entry conditions
Design durable event-driven workflows and agent task scheduling. Use for webhooks, queues, outbox and retries. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Start with existing transaction and scheduler infrastructure. Model event type/version/subject/tenant/correlation/causation; emit only actual committed occurrences. Persist business change and outbox atomically where required. Use at-least-once delivery and dedupe by consumer. A dispatcher creates or wakes durable work; webhook accepted is not completed. Use bounded retries, backoff, dead-letter and replay with same idempotency keys. Work leases include expiry and fencing. Prefer cron plus DB outbox initially if latency and throughput permit. Do not use chat or MCP as durable queue. Expose pending, failed, blocked and completed states.

## Deliverables
Event catalog; work state machine; retry and recovery policy; integration contracts.

## Verification and stop conditions
Crash after commit and before publish, duplicate delivery, expired lease, poison event, offline runtime and out-of-order updates; prove no duplicate business effects. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
