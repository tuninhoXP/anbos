---
name: anbos-context
description: "Design navigable organizational context (constitution, roles, processes, references) that agents read progressively, using the Interpretable Context Methodology (ICM) built in, separate from live business data and authorization. Works standalone; uses the icm-architect skill when installed. Use when structuring company knowledge, procedures or a repository so agents understand the organization."
metadata:
  version: "0.3.0"
---
# anbos-context

Agents fail more often from missing or wrong context than from weak models. Context is architecture: designed, versioned, owned and tested.

This skill carries the core of the **Interpretable Context Methodology** (ICM; Van Clief & McDermott, [arXiv:2603.16021](https://arxiv.org/abs/2603.16021), MIT), summarized in our own words and adapted to business operations. It works with no other skill installed.

## Companion: ICM Architect (optional, recommended)
First check whether the `icm-architect` skill is available (skill registry, `~/.claude/skills/`, `.claude/skills/`, `~/.agents/skills/`, `~/.hermes/skills/`).
- **Available**: use it for building or restructuring the context workspace (its forms, walk test and scripts); apply the ANBOS rules below on top.
- **Not available**: proceed with this skill, and tell the user once that installing [ICM Architect](https://github.com/RinDig/icm-architect) adds forms, templates and link-check scripts (see [install notes](../../README.md#companion-skills)). Never block on it and never install it without the user's approval.

## Use when
- Writing down how the organization works so agents can act like an informed colleague.
- Agents receive giant prompts, outdated docs or contradictory instructions.
- Restructuring an existing folder, wiki or repo for agents.

## ICM core (built in)
1. **One folder, one job.** Each folder holds one step or one kind of thing and says so in its own `CONTEXT.md`. The structure is the documentation.
2. **Small entry file.** A root `AGENTS.md` (or `CONTEXT.md`) answers only: where am I, where does everything live, where do I go for task X. It routes; it never holds content. Keep it short (~60 lines).
3. **Numbers mean order.** `01_`, `02_` prefixes where sequence matters (e.g. `workflows/01-inbound/`).
4. **Every working folder has a contract**: inputs (exact paths), process, outputs, check.
5. **Reference vs work.** Stable material (policies, voice, schemas, templates) is kept apart from run artifacts (drafts, outputs). References constrain; inputs are worked on.
6. **Every step ends at a check** (a person, a script or a small model). A failed check stops the flow there.
7. **Load only what the step needs**: contract + its references + its inputs, roughly under 8k tokens. Prevent bloat instead of compressing it.
8. **Plain text, linked, one home per fact.** Markdown with frontmatter; relative links that resolve; link instead of copy; first heading names the file.
9. **Status on disk.** What exists, or a status line in the file, shows state; generated indexes are rebuilt, never hand-edited.
10. **New work starts from a template copy**, not a blank page.

Three primitives build any workspace: **sequence** (numbered steps), **shelf** (folder of same-shaped files from one template), **catalog** (small routing file that points down). For an organization, the usual form is a **context map**: shelves of teams, processes and data linked by what each consumes and produces.

## ANBOS rules on top of ICM
- **Context is not the database.** Constitution and procedures go in context; live facts (prices, balances, bookings, customers, permissions) are fetched through capabilities, never copied.
- **Context is not authorization.** Folder scoping helps focus; real permission is enforced by the backend ([anbos-governance](../anbos-governance/SKILL.md)). No credentials, tokens or private customer data in the tree.
- **Authority order**: constitution > procedure > note. Contradictions open a fix task; they are not silently merged.
- **Provenance**: owner, last reviewed date, source and version on every procedure; stale beyond review interval is flagged.
- **Run traceability**: agents record which context version they used per run.

## Procedure
1. **Check for the companion** (above) and choose mode: *build* (new organization or process) or *restructure* (existing docs/repo).
2. **Extract the structure from the owner**: repeating unit of work, one run start to finish, where they pause to check, what stays the same every run vs what changes, what "done" looks like, who else needs to find things. Pauses become step boundaries; recurring checks become checks; "always sounds like…" becomes reference material.
3. **Separate three kinds of knowledge**: constitution (mission, values, non-negotiable policies), procedures (how work is done), facts (live data, via capabilities only).
4. **Scaffold the smallest tree** that carries the work, e.g.:
   ```
   AGENTS.md                 # routing only
   constitution/CONTEXT.md   # mission, values, policies
   workforce/<agent>/CONTEXT.md
   workflows/01-inbound/CONTEXT.md
   references/               # voice, schemas, templates
   _templates/
   ```
   No empty or speculative folders. See the [sample organization](../../examples/club/CONTEXT.md).
5. **Write procedures as contracts**: trigger, inputs, steps with decisions, which capability to call, escalation, check, examples of good and bad output.
6. **Restructure safely** (existing material): inventory first; classify each file as catalog, contract, reference, product or dead; find what refers to a file before moving it; propose the target tree and migration map; copy, verify, then remove; archive instead of delete.
7. **Version** context in git; review changes like code.
8. **Walk test** as an agent with no memory: from the root, reach the right place for a task in at most three reads; every contract names inputs, job, output and check; status readable from disk; no routing file carries content; no fact in two places; every link resolves; one contract plus inputs stays small.

## Anti-patterns
One 50-page system prompt; copying price lists or customer lists into docs; undocumented exceptions; context nobody owns; instructions to agents hidden in customer-facing content; over-structuring a task done twice.

## Checks
Every folder has a `CONTEXT.md`; every procedure has owner and review date; secret scan clean; walk test passes for top tasks; no live data duplicated.

## Outputs
Context tree; routing and contract files; ownership and review schedule; walk-test results.

## Composition
Agent-specific context in [anbos-agent-home](../anbos-agent-home/SKILL.md); roles from [anbos-workforce](../anbos-workforce/SKILL.md); learned procedures return via [anbos-learning](../anbos-learning/SKILL.md).
