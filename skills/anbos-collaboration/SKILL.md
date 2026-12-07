---
name: anbos-collaboration
description: "Coordinate humans and named agents through durable tasks, assignment, delegation, handoffs, approvals, escalation and shared visibility. Use when work flows between people, agents and automations, or when multi-agent coordination is needed."
metadata:
  version: "0.3.0"
---
# anbos-collaboration

A future organization is a team of people, agents and automations. Collaboration is visible work with clear owners, not agents chatting in the dark.

## Use when
- Work moves between roles (sales → finance → operations) or between agent and human.
- Several agents must cooperate, or a human must supervise agent work.

## Procedure
1. **One shared work surface**: every unit of work is a work item in the business system (see [anbos-events](../anbos-events/SKILL.md)) visible to humans in a queue/board, regardless of who does it.
2. **Assignment rules**: by role, skill, load, priority, SLA and autonomy; humans can reassign anything; agents only within their delegation rights.
3. **Delegation**: delegator, delegate, scope, deadline, expected output, depth limit (e.g. 2), budget. A delegate never receives more authority than the delegator.
4. **Handoff packet**: summary, current state, what was tried, open questions, links to records and conversation, next recommended action. Required on every transfer.
5. **Escalation**: triggers (low confidence, policy match, customer anger, high value, repeated failure, deadline risk) route to a named human with a response SLA; agent pauses that item.
6. **Approvals inside work**: `waiting_approval` state with the approval object; approver sees exactly what will happen.
7. **Multi-agent patterns**: prefer orchestrator → specialists with explicit work items over free agent-to-agent chat; shared state lives in the business system; no loops (cap depth, steps, tokens, time).
8. **Comments and mentions**: humans and agents comment on work items; mentions create notifications/work, not hidden prompts.
9. **SLAs and visibility**: dashboards for queue age, stuck items, escalations, per-assignee load including agents.

## Anti-patterns
Agents delegating endlessly to each other; work only inside chat logs; escalation to "someone"; handoffs without context; humans unable to see what agents are doing.

## Checks
Delegation depth and budget enforced; escalation reaches a named human; reassigning a leased item fences the old worker; human can view any agent's open work.

## Outputs
Work board design; assignment and escalation rules; delegation policy; handoff template; multi-agent topology.

## Composition
Roles from [anbos-workforce](../anbos-workforce/SKILL.md); automations as assignees in [anbos-automation](../anbos-automation/SKILL.md); approvals in [anbos-governance](../anbos-governance/SKILL.md).
