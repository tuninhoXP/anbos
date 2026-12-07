---
name: anbos-runtime
description: "Integrate OpenBot, Hermes or another replaceable runtime into the business system."
metadata:
  version: "0.2.0"
---
# anbos-runtime

## Entry conditions
Integrate OpenBot, Hermes or another replaceable runtime into the business system. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Read upstream pinned docs for actual installation, profile isolation, MCP transport and automation interface. Map stable agent principal to isolated runtime profile and scoped token. OpenBot may invoke separately installed Hermes; verify which home directory, memory, skills and approval settings are active. Never assume one shared HERMES_HOME provides isolation. Bootstrap read-only test; then trigger durable task through supported webhook or polling bridge; persist run ID and result independently. Test restart and memory continuity; retain business state in OS. Cap time, tool calls and token budget; revoke access and replace runtime without losing institutional state.

## Deliverables
Runtime adapter contract; deployment config plan; compatibility evidence; fallback and offboarding.

## Verification and stop conditions
Probe MCP initialize/list/call; trigger synthetic task, verify actual completion, kill runtime and recover; verify memory isolation and revocation; state untested version-specific behavior. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
