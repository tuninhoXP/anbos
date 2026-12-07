---
name: anbos-context
description: "Design navigable, ICM-inspired organizational context (constitution, roles, processes, references) that agents read progressively, separate from live business data and authorization. Use when structuring company knowledge, procedures or a repository so agents understand the organization."
metadata:
  version: "0.3.0"
---
# anbos-context

Agents fail more often from missing or wrong context than from weak models. Context is architecture: it is designed, versioned, owned and tested.

## Use when
- Writing down how the organization works so agents can act like an informed colleague.
- Agents receive giant prompts, outdated docs or contradictory instructions.

## Procedure
1. **Separate three kinds of knowledge**: *constitution* (mission, values, non-negotiable policies), *procedures* (how work is done), *facts* (live data). Only the first two go in context; facts are fetched through capabilities.
2. **Build the tree** following [ICM Architect](https://github.com/RinDig/icm-architect): a root `CONTEXT.md` that routes to folders (`constitution/`, `workforce/<agent>/`, `workflows/NN-name/`, `references/`). Each `CONTEXT.md` is short: purpose, what is here, when to go deeper, links.
3. **Progressive disclosure**: an agent reads the root, then only the branch for its task. Target under ~1–2k tokens per hop.
4. **Write procedures as steps with decisions**: trigger, inputs, steps, decision points, which capability to call, when to escalate, what done looks like, examples of good and bad output.
5. **Provenance on everything**: owner, last reviewed date, source (policy doc, meeting, law), version. Stale beyond review interval → flagged.
6. **Language**: use the business glossary from [anbos-business-core](../anbos-business-core/SKILL.md); one term, one meaning.
7. **Access ≠ authorization**: context can be scoped per role/tenant, but real permission is enforced by the backend. Never put credentials, tokens or private customer data in the tree.
8. **Versioning**: context in git (or a versioned store); changes reviewed like code; agents record which context version they used per run.
9. **Contradiction handling**: when two documents disagree, the one with higher authority (constitution > procedure > note) wins and a fix task is opened.
10. **Test the context**: give an agent typical and edge tasks and check it finds the right branch and follows the procedure.

## Example layout
See [sample organization](../../examples/club/CONTEXT.md): constitution, workforce/sofia, workflows/01-inbound.

## Anti-patterns
One 50-page system prompt; copying price lists or customer lists into docs; undocumented "tribal" exceptions; context nobody owns; instructions to agents hidden in customer-facing content.

## Checks
Every folder has a `CONTEXT.md`; every procedure has owner and review date; no secrets (scan); routing test passes for top tasks; no live data duplicated.

## Outputs
Context tree; routing files; procedure templates; ownership and review schedule; routing tests.

## Composition
Agent-specific context in [anbos-agent-home](../anbos-agent-home/SKILL.md); roles from [anbos-workforce](../anbos-workforce/SKILL.md); learned procedures feed back via [anbos-learning](../anbos-learning/SKILL.md).
