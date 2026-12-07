---
name: anbos-workforce
description: "Design named digital colleagues with stable identity, job descriptions and lifecycle. Use when onboarding agents or defining responsibilities."
metadata:
  version: "0.2.0"
---
# anbos-workforce

## Entry conditions
Design named digital colleagues with stable identity, job descriptions and lifecycle. Use when onboarding agents or defining responsibilities. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Start from human business responsibilities; select one bounded role with clear value. Allocate stable agent ID, tenant, display name, accountable owner, permitted scopes, allowed triggers, budget and escalation route. Separate identity from model/provider. Define lifecycle draft, active, paused, revoked; offboarding cancels or transfers tasks, revokes credentials and applies retention. Use least privilege and record human delegation separately. Display AI identity transparently; do not impersonate employees. Do not manufacture human-like legal authority.

## Deliverables
Agent manifest; role capability matrix; onboarding and offboarding checklist.

## Verification and stop conditions
Verify agent A cannot use agent B credentials; model switch preserves identity; pausing stops new work; revocation blocks action; transfer open work safely. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
