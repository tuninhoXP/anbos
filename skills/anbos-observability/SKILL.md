---
name: anbos-observability
description: "Instrument business events, agent runs, audit and operational cost without exposing sensitive context."
metadata:
  version: "0.2.0"
---
# anbos-observability

## Entry conditions
Instrument business events, agent runs, audit and operational cost without exposing sensitive context. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Define correlation IDs across ingress, event, task, agent run, tool call and domain mutation. Measure success/failure, latency, queue age, retry rate, tokens/cost, human handoff, duplicate suppression and learning reuse. Keep audit append-oriented and distinguish telemetry from authoritative record. Redact message content, tokens, PII and prompt data by default; enforce tenant-specific access and retention. Configure alerts for stalled tasks, repeated failures, spend or unauthorized attempts. Provide a dashboard showing named agents, role, current work and health; distinguish offline, paused, waiting, running and stale heartbeat.

## Deliverables
Telemetry schema; dashboard metrics; alert runbook; cost budget and retention plan.

## Verification and stop conditions
Trace a synthetic task end-to-end; test redaction, outage, stalled lease, missing provider usage data and budget exhaustion without blocking core human operation. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
