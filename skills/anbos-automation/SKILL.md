---
name: anbos-automation
description: "Take any business from manual to a 100% digital, agent-native operation: map every process, decide per step between deterministic automation, AI agent and human, and build triggers, workflows, schedules, integrations and exception handling with owners, metrics and rollback. Use for automating operations, workflows, back office, sales, support, finance or any repetitive work, in new or existing systems."
metadata:
  version: "0.3.0"
---
# anbos-automation

Goal: the whole operation runs digitally. Rules run as code, judgment and language run as agents, people handle exceptions, relationships and decisions that need accountability. Nothing important depends on someone remembering to do it.

## Use when
- An owner wants the operation "100% digital" or "running by itself".
- Any repetitive task, follow-up, report, reconciliation, notification or integration is done by hand.
- Designing workflows for a new system so it is automated from day one.

## Operation map (cover every area)
| Area | Typical automations |
|---|---|
| Acquisition | lead capture from all channels, qualification, instant reply, follow-up sequences, scheduling |
| Sales | quotes, proposals, contracts, e-signature, checkout/payment links, CRM updates |
| Delivery / operations | booking, scheduling, capacity, inventory, purchase orders, supplier messages, field tasks |
| Field operations | route and visit generation, check-in/out with geofence and photo, missed-visit alerts, stock-out alerts to clients, time-sheet closing with exceptions |
| Customer service | FAQ answers, status queries, changes/cancellations, complaints triage, NPS/reviews |
| Finance | invoicing, fiscal documents, payment reminders, reconciliation, payables approval, cash reports |
| People | onboarding/offboarding, shifts, time off, internal requests |
| Management | daily/weekly reports, KPIs, anomaly alerts, goals tracking |
| Compliance | retention, consent, audit trails, mandatory documents and deadlines |

## Procedure
1. **Inventory processes** with the owner: trigger, steps, actors, systems, volume/month, time per run, error rate, cost of failure. Use [anbos-migration](../anbos-migration/SKILL.md) discovery for existing businesses.
2. **Redesign before automating**: remove useless steps, standardize inputs, define done. Automating a bad process makes a fast bad process.
3. **Classify every step** with the decision rule:
   - *Deterministic automation* when rules are explicit, inputs structured and outcome checkable (calculate, route, sync, notify, generate document, schedule).
   - *Agent* when it needs language, unstructured input, judgment within policy or variability (read a message, extract from a PDF, draft a reply, classify, summarize, negotiate a time).
   - *Human* when it needs accountability, empathy at stake, high risk, novel cases or legal signature.
   - *Hybrid*: agent drafts → rule validates → human approves above a threshold.
4. **Model each automation** with the [automation template](../../templates/automation.json): id, owner, trigger (event, schedule, webhook, manual, condition), inputs, steps (each with executor type, capability, timeout, retry, compensation), approvals, outputs, SLA, metrics, kill switch, version.
5. **Triggers come from the event backbone** ([anbos-events](../anbos-events/SKILL.md)): business events, schedules, provider webhooks, thresholds ("stock < min"), absences ("no reply in 48h"). Every trigger is durable and deduped.
6. **Steps call capabilities**, never raw databases or UIs: integrations through APIs/MCP; RPA/screen automation only as last resort, isolated and monitored, with a plan to replace it.
7. **Long-running flows** are durable workflows (state stored, resumable): sagas with compensation for multi-system changes (cancel booking → refund → notify); timers survive restarts.
8. **Exception design is the core**: for each step define what happens on error, timeout, ambiguous input, low agent confidence, missing data; route to a work item with handoff packet ([anbos-collaboration](../anbos-collaboration/SKILL.md)). Target: exceptions handled, not hidden.
9. **Guardrails**: idempotency, rate limits, max recipients, amount thresholds, quiet hours, approval for money/legal/bulk, global and per-automation kill switch ([anbos-governance](../anbos-governance/SKILL.md)).
10. **Test** with fixtures: happy path, each exception path, duplicate trigger, partial failure with compensation, restart mid-flow. Run in dry-run/shadow mode before real effects.
11. **Launch gradually**: dry run → shadow → small % or one unit → all; compare against baseline metrics.
12. **Measure** per automation: runs, success rate, exception rate, time saved, money impact, cost, customer satisfaction. Show it in the owner dashboard ([anbos-observability](../anbos-observability/SKILL.md)).
13. **Continuously improve**: exceptions and human corrections become learning candidates and new rules ([anbos-learning](../anbos-learning/SKILL.md)); review the automation portfolio monthly; retire what is unused.

## Automation readiness score (per process)
Rate 0–2 each: structured inputs, clear rules, digital source of truth, API available, low risk of error, high volume, measurable outcome. ≥10 automate now; 6–9 agent + human review; ≤5 digitize data and standardize first.

## Tooling guidance
Prefer automations inside the business system (workers + durable workflow) for core processes. Workflow builders (n8n, Make, Zapier, Temporal, Inngest, Cloudflare Workflows) are fine for edges and integrations if they call the same capabilities, use per-automation credentials, and are versioned and monitored. Choose the smallest tool that guarantees durability, retries and audit.

## Anti-patterns
Automations owned by nobody; chains of no-code zaps with an admin token; agents used where a rule suffices (cost and nondeterminism); rules used where language is needed (brittle); silent failures; automations that cannot be paused; sending money or bulk messages without thresholds.

## Checks
Every automation has owner, trigger, exception path, kill switch, metrics and tests; duplicate trigger yields one effect; restart mid-flow resumes; paused automation does nothing.

## Outputs
Operation map with automation coverage %; step classification table; automation specs; exception catalog; rollout plan; owner dashboard metrics.

## Composition
Coordinated by [anbos-architect](../anbos-architect/SKILL.md). Uses [anbos-events](../anbos-events/SKILL.md), [anbos-business-core](../anbos-business-core/SKILL.md), [anbos-communication](../anbos-communication/SKILL.md), [anbos-workforce](../anbos-workforce/SKILL.md), [anbos-evaluation](../anbos-evaluation/SKILL.md).
