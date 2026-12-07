---
name: anbos-communication
description: "Integrate WhatsApp, Instagram and other channels through provider-neutral inbox and governed messaging."
metadata:
  version: "0.2.0"
---
# anbos-communication

## Entry conditions
Integrate WhatsApp, Instagram and other channels through provider-neutral inbox and governed messaging. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Inventory existing CRM, contact linkage, templates, opt-out, queue and inbox. Define channel connection bound to tenant, normalized message and conversation ID, provider message ID, direction, recipient, timestamps and status. Verify inbound signatures or authenticated bridge and persist before dispatch; dedupe provider events. Protect media, sessions, QR codes and access tokens. Official and unofficial providers are permitted choices: document limitations, terms, account risk, consent and fallback; do not bypass restrictions. Use domain service for drafts, approved send, retry and handoff. Never identify a contact solely by a display name. Require verified guardian/customer linkage for private records; protect minors and private financial details. Keep human takeover and suppression effective even when agent is offline.

## Deliverables
Provider decision record; canonical schema; inbound and outbound flow; consent and handoff plan.

## Verification and stop conditions
Test duplicate inbound, spoofed sender, wrong tenant, opt-out, revoked connection, ambiguous send result, handoff, provider outage and data minimization. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
