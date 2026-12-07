---
name: anbos-business-core
description: "Model business domains, invariants and authoritative data for an agent-native application. Use when creating or refactoring domain services."
metadata:
  version: "0.2.0"
---
# anbos-business-core

## Entry conditions
Model business domains, invariants and authoritative data for an agent-native application. Use when creating or refactoring domain services. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Read domain rules, existing schema and transaction boundaries. Identify bounded contexts, aggregate identities, state transitions, money/time representations and forbidden operations. Catalogue invariants with a responsible owner. Map human and agent use cases to a single application service; keep prompts and adapters free of business mutation logic. Resolve tenant in auth context; use composite tenant keys where applicable. Use explicit unknown values rather than fabricated defaults. For each change identify atomic write, audit and outbox. Preserve existing stack and constraints.

## Deliverables
Domain map; invariant catalog; application-service map; smallest migration and rollback.

## Verification and stop conditions
Prove the same invalid operation is rejected through UI, REST and MCP; test cross-tenant references, duplicate writes and failure midway through mutation. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
