---
name: anbos-migration
description: "Audit an existing business (software, spreadsheets, WhatsApp, manual processes) and adopt ANBOS incrementally toward a fully digital, agent-native operation without risky rewrites. Use for modernization, ERP/CRM evolution, or taking a company from manual to automated."
metadata:
  version: "0.3.0"
---
# anbos-migration

Most future systems start as today's mess: a legacy app, spreadsheets, a WhatsApp number and people's memory. Migrate in slices that pay off immediately.

## Use when
- Starting with an existing company or codebase.
- Planning the path from manual operation to 100% digital and agent-native.

## Procedure
1. **Discover the operation**: interview owners, list processes end to end (lead → sale → delivery → billing → support), volumes, who does them, tools used, pain, errors, money at stake.
2. **Audit the software**: stack, data model, tests, deployment, auth, APIs, integrations; mark findings verified/partial/unknown with file references. Run existing tests first and separate environment failures (stale caches, moved paths) from code failures. Mark layers the business does not need yet as `not targeted` and agree on a target level.
3. **Assess maturity** with B01–B12 and L0–L5 ([maturity](../../MATURITY.md)).
4. **Prioritize** processes by value × volume × feasibility ÷ risk. Pick the first slice: frequent, rule-based, reversible, measurable (e.g. answering schedule questions, confirming bookings, chasing overdue invoices).
5. **Strangler approach**: wrap legacy behind application services/APIs; move one capability at a time; keep legacy as source of truth until the new path is proven; never dual-write without reconciliation.
6. **Digitize data**: import spreadsheets into the business core with validation, dedupe and owner sign-off; retire the sheet or make it read-only.
7. **Automate then agentify**: deterministic automation first where rules are clear; agents where language, judgment or variability exist ([anbos-automation](../anbos-automation/SKILL.md)).
8. **Run shadow mode**, measure, then raise autonomy.
9. **Train people**: new roles (supervisor of agents, process owner), handoff habits, how to correct agents.
10. **Roadmap** of slices with expected gains and rollback per slice.

## Anti-patterns
Big-bang rewrite; agents on top of a database with no services; migrating everything before delivering value; automating a broken process as is.

## Checks
Each slice has baseline metric, success metric, rollback plan and owner; legacy and new data reconcile.

## Outputs
Process inventory; audit report; maturity assessment; prioritized slice roadmap; first slice design.

## Composition
Then [anbos-business-core](../anbos-business-core/SKILL.md), [anbos-automation](../anbos-automation/SKILL.md), [anbos-governance](../anbos-governance/SKILL.md).
