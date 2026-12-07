---
name: anbos-learning
description: "Design evidence-based learning loops that turn outcomes, feedback and corrections into versioned memory, context and skill candidates, with verification, regression gates, governed promotion and rollback. Use when agents or the organization should improve from experience."
metadata:
  version: "0.3.0"
---
# anbos-learning

Systems of the future get better every week. Safely: learning improves *how* work is done, never *who may do what*.

## Use when
- Agents should stop repeating mistakes or should reuse successful approaches.
- Defining how feedback, corrections and incidents improve the system.

## Loop
Observe → Recall/Discover → Plan → Act → Verify → Reflect → Learn → Persist.

## Procedure
1. **Capture signals**: task outcome vs expected, human corrections and edits to drafts, escalations, customer feedback, errors, incidents, cost.
2. **Reflect with evidence**: after a run, the agent states what happened, what it inferred and why, separating observation from guess.
3. **Create a candidate** (see [learning candidate template](../../templates/learning-candidate.json)): type (memory/procedure/skill/context change/eval case), claim, evidence links, scope, risk, expiry, proposed diff, verification plan.
4. **Classify risk**: private low-risk preference → policy auto-promotion; shared procedure, executable skill, customer-facing behavior → human review; anything touching rules, permissions, approvals or prices → rejected (route to the normal change process).
5. **Verify**: run regression scenarios from [anbos-evaluation](../anbos-evaluation/SKILL.md) on baseline vs candidate; candidate must not regress safety and should improve the target metric.
6. **Promote**: versioned, with author, reviewer, evidence and rollback pointer; announce to affected agents/owners.
7. **Monitor after promotion**: watch the metric; auto-rollback on regression threshold.
8. **Turn failures into tests**: every incident or correction becomes an evaluation scenario so it cannot come back.
9. **Forget**: expire, supersede or delete knowledge that is outdated; learning includes unlearning.
10. **Organizational learning**: periodic review aggregates candidates across agents into context/procedure updates owned by humans.

## Anti-patterns
Agent rewriting its own system prompt live; auto-installing skills it wrote; learning from one anecdote; no rollback; "self-improvement" loops without bounds or tests.

## Checks
Learning-regression scenario blocks bad candidate; rollback restores previous behavior; promoted items have evidence and reviewer; no candidate changed permissions.

## Outputs
Signal capture design; candidate schema; promotion policy matrix; regression gate; rollback procedure.

## Composition
Stores via [anbos-memory](../anbos-memory/SKILL.md) and [anbos-context](../anbos-context/SKILL.md); new skills via [anbos-skill-discovery](../anbos-skill-discovery/SKILL.md); gated by [anbos-governance](../anbos-governance/SKILL.md).
