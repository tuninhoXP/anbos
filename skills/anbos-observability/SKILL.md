---
name: anbos-observability
description: "Instrument business events, automations, agent runs, tool calls, costs, audit and SLAs with traces, metrics, logs and dashboards that never expose secrets or unnecessary personal data. Use when operating, debugging or supervising an agent-native, automated business."
metadata:
  version: "0.3.0"
---
# anbos-observability

When the operation runs itself, owners need a cockpit: what is happening, what is stuck, what it costs, and why an agent did what it did.

## Use when
- Running agents or automations in production; investigating incidents; controlling cost.

## Procedure
1. **Correlation everywhere**: one correlation_id flows from inbound event → work item → agent run → tool calls → domain changes → outbound messages.
2. **Traces** (OpenTelemetry): spans for runs, model calls (model, tokens, latency), tool calls (name, outcome, duration), automations steps, external providers.
3. **Metrics**: business (orders, bookings, resolution rate, revenue touched by agents), operational (queue age, throughput, retries, DLQ size, SLA breaches), agent (escalation rate, approval rate, error codes, unauthorized-attempts), cost (tokens and money per task/agent/tenant).
4. **Logs**: structured, redacted; record argument hashes not full content; personal data only where justified and access-controlled.
5. **Audit vs telemetry**: audit is the legal record (append-only, long retention); telemetry is for operations (sampled, shorter retention).
6. **Dashboards**: owner view (what the digital team did today, exceptions, money), operator view (queues, failures, providers), per-agent scorecard.
7. **Alerts** with owners and runbooks: DLQ growth, stuck work, spike in denials, cost budget, provider outage, unusual message volume.
8. **Run replay**: ability to inspect an agent run step by step (inputs refs, decisions, tool results) for debugging and review.
9. **Cost controls**: budgets per agent/tenant with soft alert and hard stop.

## Anti-patterns
Logging full prompts with customer data; no link between a message and the run that sent it; alerts nobody owns; cost discovered on the invoice.

## Checks
Pick any outbound message and trace it back to trigger and authority; redaction test; alert fires in drill.

## Outputs
Telemetry schema; dashboards; alert rules and runbooks; cost model.

## Composition
Audit requirements from [anbos-governance](../anbos-governance/SKILL.md); events from [anbos-events](../anbos-events/SKILL.md); evaluation signals to [anbos-evaluation](../anbos-evaluation/SKILL.md).
