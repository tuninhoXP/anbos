---
name: anbos-evaluation
description: "Evaluate agent behavior, business outcomes, safety and learning using reproducible evidence."
metadata:
  version: "0.2.0"
---
# anbos-evaluation

## Entry conditions
Evaluate agent behavior, business outcomes, safety and learning using reproducible evidence. Begin with repository rules, current scope and available evidence; never infer permission to deploy, send live messages or change production.

## Procedure
Choose representative scenarios from real processes, expressed with fictional fixtures and expected state. Include positive, negative, adversarial and recovery cases. Pin code revision, runtime/model, skill and context versions. Evaluate final business state, tool arguments, side effects, messages, authorizations and evidence; do not score only plausible prose. Use deterministic assertions for invariants, human rubrics for quality and bounded LLM judges for ambiguous criteria. Repeat stochastic cases and report denominator, variance and failure modes. Establish regression gate before promoting learned skills.

## Deliverables
Scenario suite; evaluator rubric; results table; release decision with evidence.

## Verification and stop conditions
Run tests locally or in approved sandbox; never mark not-run cases pass. Compare baseline/candidate on identical fixtures and verify learning rollback. If authorization, credentials, data or execution tools are missing, report the blocker and provide a safe plan instead of claiming completion.

## References and composition
Use [ANBOS specification](../../SPECIFICATION.md) and [upstream references](../../REFERENCES.md) when the full repository is available. If installed individually, locate the named companion skills through the skill registry or request the repository; do not invent their contents. Coordinate via [anbos-architect](../anbos-architect/SKILL.md).
