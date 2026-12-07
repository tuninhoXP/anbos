---
name: anbos-research
description: "Turn ANBOS work into scientific evidence with Design Science Research: research questions, baselines, experiments, threats to validity and paper drafts. Use when writing a thesis, TCC, paper or preprint about agent-native systems."
metadata:
  version: "0.2.0"
---
# anbos-research

## Entry conditions
Use when the goal is knowledge others can trust, not only a working system: a thesis, TCC, workshop paper, preprint or technical report. Start from the repository's current revision and actual evaluation results.

## Procedure
1. **Problem and gap.** State the practical problem and what prior work (MCP, ICM, agent memory, multi-agent systems, LLM security) does not cover. Contributions: at most three, each testable.
2. **Research question.** Falsifiable and comparative, e.g. *does separating deterministic authority from LLM reasoning reduce unauthorized actions and duplicate effects without lowering task completion?* Write hypotheses before running anything.
3. **Method: Design Science Research** (Hevner et al. 2004; Peffers et al. 2007 DSRM): problem → objectives (B01–B12 as measurable goals) → design (the artifact) → demonstration (one vertical slice) → evaluation → communication.
4. **Experiment.** Same fixtures and model for ANBOS and a baseline (e.g. agent with direct data/tool access). Use [scenarios](../../evaluations/scenarios.json): positive, negative, adversarial, recovery. Repeat stochastic runs; report denominators, variance, model/runtime versions and cost.
5. **Threats to validity.** Internal (prompt sensitivity, evaluator bias), external (single domain, synthetic data), construct (do metrics capture safety?), conclusion (sample size).
6. **Write** using [paper skeleton](../../paper/README.md). Specification goes to an appendix; the paper argues one thing.
7. **Communicate.** Preprint (arXiv cs.SE/cs.AI) with code, fixtures and raw results; then a workshop or venue.

## Deliverables
Research question and hypotheses; related-work matrix; experiment protocol; results with raw data; draft paper; reproducibility package.

## Verification and stop conditions
No claim without a result in the repository. Never invent citations: every reference must be checked at its source. If no experiment has run, label the work a position paper. Synthetic data only; no participant data without ethics approval.

## References and composition
Coordinate via [anbos-architect](../anbos-architect/SKILL.md); measurement design comes from [anbos-evaluation](../anbos-evaluation/SKILL.md); see [maturity](../../MATURITY.md).
