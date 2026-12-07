---
name: anbos-mcp
description: "Expose safe, semantic MCP tools for agent work. Use when designing MCP servers, tools or client connections."
metadata:
  version: "0.2.0"
---
# anbos-mcp

## Entry conditions
Expose safe, semantic MCP tools for agent work. Use when designing MCP servers, tools or client connections. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Inspect server transport, protocol version and client compatibility. Inventory business actions and map them to narrow semantic tools. Describe inputs, output, scope, side effects and risk; validate arguments in the service, not only JSON schema. Filter tools/list by effective authorization and recheck tools/call. Never provide unrestricted SQL or privileged shell access to a customer-facing agent. Keep token per principal and resolve tenant from credentials. Support pagination, bounded response size and safe errors. Probe initialize, list and call with a synthetic read-only principal before mutation.

## Deliverables
Tool catalog; capability mapping; handshake and authorization results; approved sample calls.

## Verification and stop conditions
Test unavailable tools, malformed args, cross-tenant IDs, revoked token, oversized output and duplicate mutation; avoid declaring compatibility from a successful handshake alone. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
