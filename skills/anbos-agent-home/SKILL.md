---
name: anbos-agent-home
description: "Provision the persistent operational workspace of each agent: profile, context branch, inbox of work, scratch space, memory store, skills and runtime configuration, isolated per agent and tenant. Use when setting up or auditing where an agent lives and works."
metadata:
  version: "0.3.0"
---
# anbos-agent-home

An agent home is the desk, notebook and inbox of a digital colleague. It is derived from the business system, never a second database.

## Use when
- Provisioning a new agent or moving it to another runtime.
- Agents leak files, memory or skills between each other or tenants.

## Procedure
1. **Layout** (one per agent per tenant):
   ```
   home/<tenant>/<agent>/
     CONTEXT.md        # who I am, my role, links into org context
     profile.json      # id, owner, scopes, autonomy, budgets (read-only to agent)
     skills/           # approved, pinned skills only
     memory/           # private memory candidates and approved notes
     scratch/          # temporary files, auto-cleaned
     runs/             # run logs, references to work items
   ```
2. **Read-only vs writable**: profile, constitution and approved skills are read-only to the agent; scratch and memory candidates writable; nothing executable becomes active without review.
3. **Isolation**: separate OS user, container, or runtime profile per agent and tenant; no shared home directories; filesystem and network allowlists.
4. **Secrets**: injected at runtime from a secret manager into the runtime, never written in the home or context.
5. **Work inbox**: the home shows assigned work items by reference to the business system ([anbos-events](../anbos-events/SKILL.md)); the agent pulls, it does not store copies of records.
6. **Bootstrap**: reproducible provisioning script or template; same result in dev, staging and production; version recorded.
7. **Portability**: export identity, approved memory, skills and context references with provenance; import to a new runtime and verify recall.
8. **Hygiene**: retention for scratch and runs; size limits; periodic scan for secrets and personal data.

## Anti-patterns
Shared Hermes/agent home for all agents; storing customer databases as files; agent able to edit its own profile or permissions; skills installed by the agent into its own active folder.

## Checks
Agent cannot read another agent's home; cannot write profile; secret scan clean; export/import round-trip preserves approved memory.

## Outputs
Home layout; provisioning script; isolation design; export format.

## Composition
Runtime specifics in [anbos-runtime](../anbos-runtime/SKILL.md); memory rules in [anbos-memory](../anbos-memory/SKILL.md); skills from [anbos-skill-discovery](../anbos-skill-discovery/SKILL.md).
