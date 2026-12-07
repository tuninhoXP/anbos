---
name: anbos-api-first
description: "Design complete, typed business APIs and stable capability contracts. Use when exposing business operations to humans and agents."
metadata:
  version: "0.2.0"
---
# anbos-api-first

## Entry conditions
Design complete, typed business APIs and stable capability contracts. Use when exposing business operations to humans and agents. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Inventory actual routes, auth, clients and domain services. Define operations around business verbs with input/output schema, paging, stable errors, scope and idempotency. Expose query filters and bounded projections; do not expose raw database operations. Reuse existing APIs before adding new routes. Keep an OpenAPI document generated from or checked against implementation. Include concurrency preconditions for edits and operation IDs for audit. Distinguish accepted asynchronous work from completion.

## Deliverables
API gap matrix; OpenAPI or equivalent contracts; example requests; contract tests.

## Verification and stop conditions
Check schema validation, auth, 403/404 behavior, pagination limits, replay and conflicting idempotency key; document unverified routes. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
