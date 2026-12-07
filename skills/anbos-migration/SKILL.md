---
name: anbos-migration
description: "Audit an existing application and incrementally adopt ANBOS without unnecessary rewrites."
metadata:
  version: "0.2.0"
---
# anbos-migration

## Entry conditions
Audit an existing application and incrementally adopt ANBOS without unnecessary rewrites. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Read repository instructions, actual tree, ADRs, schema/migrations, auth, domain services, APIs, MCP, communications, tests and deployments. Record branch and immutable revision where available. Distinguish implemented, partial, absent and unverified; cite evidence. Do not inspect/export production data or credentials. Resolve conflicting documented decisions with owner. Preserve stack and domain invariants. Choose one vertical slice: read-only agent, event, verified contact, draft reply, human approval, audited send. Use existing modules before creating abstractions. Stage changes in small PRs, local tests, reversible migrations and rollout flags; production deployment requires authorization. Extract common modules only after repeated implementations.

## Deliverables
Evidence-based audit; maturity level; ordered PR plan; acceptance/rollback criteria.

## Verification and stop conditions
Run baseline and changed tests where available; validate migration/rollback, tenant isolation, idempotency and human fallback; report blockers and unverified claims. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
