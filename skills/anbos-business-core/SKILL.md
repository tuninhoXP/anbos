---
name: anbos-business-core
description: "Model business domains, invariants and authoritative data so humans, APIs, MCP tools, automations and agents all pass through the same domain services. Use when creating, refactoring or auditing the core of a future-ready business system."
metadata:
  version: "0.3.0"
---
# anbos-business-core

The business core is the part of a future system that must stay true no matter which model, runtime or channel is in front of it. Agents are new clients of the core, never a bypass around it.

## Use when
- Designing a new domain (orders, bookings, members, invoices, tickets) that agents will touch.
- An agent, script or integration writes to the database directly.
- The same rule is implemented in several places (UI, API, bot, job) and they disagree.

## Inputs
Existing code and tests, data model, list of business processes, known incidents, regulatory constraints.

## Procedure
1. **Map the domain.** List bounded contexts and, for each, aggregates (things with identity and lifecycle), value objects, and the language the business uses. Write a glossary; agents reason with words, so ambiguous words become bugs.
2. **Find the source of truth** for every fact: which table/service owns it, who may change it, how fresh it is. Mark facts that live in a spreadsheet, inbox or someone's head; these are migration debt.
3. **Write invariants explicitly**: "a class cannot exceed capacity", "an invoice is immutable after issue", "refund ≤ amount paid". Each invariant gets an ID, owner and test.
4. **Define state machines** for every aggregate with a lifecycle. Transitions are commands with preconditions; illegal transitions return typed errors, not silent no-ops.
5. **Create application services (use cases)**: one function per business verb (`reserve_class`, `issue_invoice`, `cancel_booking`). They authorize, validate, enforce invariants, persist, emit events and audit, in that order, inside one transaction.
6. **Route every client through them.** UI controllers, REST handlers, MCP tools, workers and imports call the same service. Delete or wrap duplicated logic.
7. **Make money, time and identity explicit**: integer minor units with currency, timezone-aware timestamps, tenant ID on every record and query, stable IDs (UUID/ULID) never derived from names or phones.
8. **Design for agents as callers**: every mutation accepts an `idempotency_key`, an `actor` (human, agent or service principal) and a `correlation_id`; every read can return a bounded projection.
9. **Represent uncertainty**: unknown is a value (`null` capacity ≠ zero; `delivery_unknown` ≠ failed). Agents must never turn missing data into a promise.
10. **Test the core without any LLM**: unit tests for invariants, property tests for money and capacity, integration tests for transactions.

## Frameworks with logic in UI components
In Livewire, Inertia, server actions, Rails/Django views or fat controllers, rules often live in components. Extract incrementally: for each mutation called from a component, create an action/service class (`ReserveClass::handle($actor, ...)`) with authorization, validation, transaction, audit and event; make the component call it; add a test at the action level; then let API, MCP and jobs call the same action. Do it per capability touched, not as a big rewrite.

## Contract sketch
```
reserve_class(actor, tenant_id, class_id, member_id, idempotency_key) ->
  Reservation | Error{CAPACITY_FULL, MEMBER_INACTIVE, CLASS_CANCELED, FORBIDDEN, CONFLICT}
```

## Anti-patterns
Agent with SQL access; business rules inside prompts; "AI service" with its own copy of data; soft rules enforced only in the UI; floats for money; using phone number as customer ID; catching all errors and returning success.

## Checks
- Every write path in the codebase goes through an application service (grep for direct ORM writes).
- Each invariant has a failing test when violated.
- Tenant filter present in every query; cross-tenant test exists.
- Same command via UI, REST and MCP yields identical result and audit.

## Outputs
Domain map and glossary; source-of-truth table; invariant catalog; state machines; service list with signatures; test plan.

## Composition
Capabilities: [anbos-api-first](../anbos-api-first/SKILL.md), [anbos-mcp](../anbos-mcp/SKILL.md). Events: [anbos-events](../anbos-events/SKILL.md). Authorization: [anbos-governance](../anbos-governance/SKILL.md). Coordinated by [anbos-architect](../anbos-architect/SKILL.md).
