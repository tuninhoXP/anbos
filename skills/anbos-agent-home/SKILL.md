---
name: anbos-agent-home
description: "Create an operational workspace for persistent agents. Use when provisioning context, folders, profiles or agent-specific environments."
metadata:
  version: "0.2.0"
---
# anbos-agent-home

## Entry conditions
Create an operational workspace for persistent agents. Use when provisioning context, folders, profiles or agent-specific environments. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Load context and workforce skills. Create organization/CONTEXT.md, constitution, departments, workflows and workforce/<agent>/CONTEXT.md with pointers, not copied secrets. Bind manifest to authenticated principal and private runtime profile; context alone must not select tenant or credentials. Version shared procedures and keep writable private memory outside publicly committed files. Use separate tenant/agent storage boundaries, backup and restore, and explicit read/write policy. Provide a bootstrap walkthrough for new agents and a teardown procedure.

## Deliverables
Workspace tree; agent manifests; context routes; profile binding and restore instructions.

## Verification and stop conditions
Test clean startup, path traversal, cross-agent access, restart, recovery and context update without changing identity or scopes. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
