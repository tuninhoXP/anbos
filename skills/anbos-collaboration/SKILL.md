---
name: anbos-collaboration
description: "Coordinate humans and named agents through durable tasks, handoffs and delegations."
metadata:
  version: "0.2.0"
---
# anbos-collaboration

## Entry conditions
Coordinate humans and named agents through durable tasks, handoffs and delegations. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Define task owner, assignee principal, input references, expected output, authority and deadline. Use durable task service, not free-form chat as the sole state. Delegate only to an allowed principal; delegated work never inherits more authority than permitted. Cap task chain depth, concurrency and compute; prevent loops by correlation/causation and visited assignment tracking. Human takeover, pause and cancellation win over pending agent work. Store shared decisions and evidence in system; keep conversational memory supplementary. Use explicit completion, rejection and escalation.

## Deliverables
Task/delegation model; handoff procedure; responsibility matrix; collaboration scenario.

## Verification and stop conditions
Test duplicate assignment, delegation cycle, unauthorized agent, conflicting work, human cancellation and no-response escalation. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
