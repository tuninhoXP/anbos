---
name: anbos-api-first
description: "Design complete, typed, versioned business APIs and capability contracts that humans, partners and agents share. Use when exposing business operations, generating OpenAPI, or making a system callable by agents."
metadata:
  version: "0.3.0"
---
# anbos-api-first

In a future system every business action a person can do in the UI is also a well-described, authorized, idempotent API call. Agents then need no screen scraping and no special backdoor.

## Use when
- Planning which operations agents and integrations may perform.
- The UI can do things the API cannot (or the reverse).
- Writing or reviewing OpenAPI, error models, pagination or idempotency.

## Procedure
1. **Inventory capabilities** from the business core: every use case becomes a capability with a stable business verb. Mark each `read`, `mutation` or `irreversible`.
2. **Write the contract** using [capability template](../../templates/capability.json): name, version, description written for a reader with no context, input/output JSON Schema, scopes, risk class (low/medium/high/critical), side effects, idempotency, pagination, errors, rate limit.
3. **Resource design**: nouns for resources, explicit commands for transitions (`POST /bookings/{id}:cancel`) rather than generic PATCH of a status field.
4. **Authentication**: OAuth2/OIDC or signed service tokens; every token identifies one principal (human, agent or service) and tenant. No shared "AI key".
5. **Errors**: one error model (RFC 9457 problem+json) with stable machine codes, human message, retryable flag and field details. Agents act on codes, so codes are part of the contract.
6. **Idempotency**: `Idempotency-Key` header required on mutations; store key + request hash + response; same key with different body → 422.
7. **Concurrency**: ETag/If-Match or version field to prevent lost updates by parallel agents.
8. **Bounded reads**: cursor pagination, max page size, field selection, purpose-limited projections (no full customer record when a name suffices).
9. **Long operations**: return 202 with an operation/work-item resource; never hold a request open for agent work.
10. **Versioning and deprecation**: additive changes freely; breaking changes get a new version, sunset header and migration notes.
11. **Generate and publish** OpenAPI from code (or code from spec), lint it, run contract tests in CI, and keep examples real.

## Anti-patterns
Generic `/execute` or `/query` endpoints; returning 200 with an error body; unbounded list endpoints; secrets in URLs; per-client copies of business logic; undocumented side effects (an endpoint that also sends an email).

## Checks
- UI/API parity table has no gaps for agent-relevant actions.
- Spectral (or equivalent) lint passes; every operation has examples and error codes.
- Replay of a mutation with same key returns same response and one effect.
- Concurrent update test returns 409/412, not silent overwrite.
- Cross-tenant and missing-scope tests return 403/404 without data.

## Outputs
Capability catalog; OpenAPI document; error code table; idempotency and concurrency policy; contract test suite.

## Composition
Exposed to agents by [anbos-mcp](../anbos-mcp/SKILL.md); built on [anbos-business-core](../anbos-business-core/SKILL.md); secured by [anbos-governance](../anbos-governance/SKILL.md).
