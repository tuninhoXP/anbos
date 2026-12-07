---
name: anbos-memory
description: "Implement scoped, durable and correct agent memory inspired by Hermes Agent. Use for memory, recall, retention or portability."
metadata:
  version: "0.2.0"
---
# anbos-memory

## Entry conditions
Implement scoped, durable and correct agent memory inspired by Hermes Agent. Use for memory, recall, retention or portability. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Identify identity, episodic, semantic, procedural, operational, relational and institutional information. Put operational truth in business DB; identity in agent registry; procedure in versioned skills; episodic history in access-controlled storage; compact durable facts in scoped memory. Check actual Hermes profile behavior before depending on MEMORY.md, USER.md or session search. For candidates include evidence, timestamps, tenant/agent, category, confidence, expiration, supersedes and visibility. Retrieve only relevant permitted items, check freshness and prefer business system for mutable facts. Deduplicate, quarantine contradictions, honor correction/deletion, redact secrets and minimize personal data. Back up approved state and test restart/recovery.

## Deliverables
Memory schema; retention matrix; retrieval rules; migration/export plan.

## Verification and stop conditions
Test restart recall, stale price corrected by source, revoked access, isolation, contradictory memory, deletion propagation, and model switch without changing agent identity. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
