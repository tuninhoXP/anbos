---
name: anbos-workforce
description: "Design named digital colleagues: stable identity, role, job description, owner, scopes, autonomy, budgets, performance and lifecycle from onboarding to retirement. Use when adding agents to an organization or defining who does what between humans and agents."
metadata:
  version: "0.3.0"
---
# anbos-workforce

Future organizations have colleagues that are agents. Treat them like roles with accountability, not like features.

## Use when
- Deciding which agents exist and what each one is responsible for.
- Onboarding, promoting (more autonomy), suspending or retiring an agent.

## Procedure
1. **Design the org, not the bot.** Map processes to responsibilities; assign each to a human, an agent or a pair. Prefer agents for high-volume, well-specified, reversible work first.
2. **Job description** per agent (see [agent template](../../templates/agent.json)): name, ID, mission, responsibilities, out-of-scope, accountable human owner, customers/colleagues it serves, capabilities and autonomy per capability, channels, working hours, budgets, escalation targets, success metrics.
3. **Identity**: own principal and credentials per environment and tenant; disclosed as AI where it talks to people; stable ID that survives model or runtime change.
4. **Persona with limits**: tone and name are fine; no fake human backstory, no claims of human abilities, no pressure tactics.
5. **Onboarding**: give context branch ([anbos-context](../anbos-context/SKILL.md)), agent home ([anbos-agent-home](../anbos-agent-home/SKILL.md)), tool scopes ([anbos-mcp](../anbos-mcp/SKILL.md)); start at A0/A1 (shadow mode) and compare with human work.
6. **Probation and promotion**: raise autonomy per capability only after evaluation thresholds on real-like scenarios; record the decision and approver.
7. **Collaboration rules**: who the agent can delegate to, who can assign it work, max delegation depth.
8. **Performance review**: periodic report of volume, quality, escalations, errors, cost, learning candidates; owner decides keep, adjust, demote, retire.
9. **Lifecycle states**: draft → shadow → active → paused → retired. Retirement revokes credentials, reassigns open work, archives memory per retention policy, exports what the business keeps.
10. **Registry**: one place listing all agents, owners, states, versions and scopes; it is the answer to "who is doing what in our company".

## Anti-patterns
One super-agent with every tool; agents without an owner; shared credentials; promoting autonomy because a demo looked good; agents creating agents without approval.

## Checks
Every agent in the registry has owner, scopes, autonomy table and state; revoking an agent stops it on next call; open work reassigns on retirement.

## Outputs
Org chart with humans and agents; job descriptions; registry schema; onboarding and promotion checklist; review template.

## Composition
Authority from [anbos-governance](../anbos-governance/SKILL.md); collaboration in [anbos-collaboration](../anbos-collaboration/SKILL.md); measured by [anbos-evaluation](../anbos-evaluation/SKILL.md).
