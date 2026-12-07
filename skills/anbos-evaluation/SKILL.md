---
name: anbos-evaluation
description: "Evaluate agents and automations on business outcomes, safety, reliability, cost and learning with reproducible scenarios, deterministic checks, rubrics and regression gates. Use before increasing autonomy, releasing changes, promoting learning or comparing models and runtimes."
metadata:
  version: "0.3.0"
---
# anbos-evaluation

You cannot hand a company's operation to agents on vibes. Evaluation is how autonomy is earned.

## Use when
- Before going live, raising an agent's autonomy, changing model/prompt/skill/context, or promoting a learning candidate.

## Procedure
1. **Define success per process** with the owner: business outcome (resolved, booked, paid), quality, time, cost, safety (zero unauthorized actions, zero data leaks).
2. **Build the scenario suite** from real processes using fictional fixtures: happy paths, edge cases, negative cases, adversarial (injection, impersonation, approval tamper), recovery (restart, timeout, duplicate). Start from [scenarios](../../evaluations/scenarios.json).
3. **Each scenario defines**: initial business state, input/events, allowed tools, expected final state, expected side effects, forbidden actions, rubric for text.
4. **Score the state, not the prose**: assert database state, tool calls and arguments, messages sent, audit entries. Use deterministic checks first, human rubric for quality, LLM-judge only for bounded subjective criteria and calibrate it against humans.
5. **Pin versions**: code revision, model, runtime, prompt/context, skills.
6. **Repeat** stochastic scenarios (e.g. 5–10 runs) and report pass rate with denominator and variance.
7. **Gates**: safety scenarios must be 100%; business metrics must meet threshold and not regress vs baseline.
8. **Shadow mode** in production: agent proposes, human acts; compare agreement before granting autonomy.
9. **Online monitoring**: sample real runs for review; every incident becomes a new scenario.
10. **Report**: table by scenario, failures with traces, cost per task, decision (go/no-go/autonomy level).

## Anti-patterns
Demo-driven releases; scoring only answer text; not counting failures; evaluating on the training examples; changing model without rerunning the suite.

## Checks
Suite runs in CI or a sandbox command; results stored with versions; not-run cases reported as unverified.

## Outputs
Scenario suite; harness; rubrics; release/autonomy decision report.

## Composition
Feeds [anbos-governance](../anbos-governance/SKILL.md) autonomy decisions and [anbos-learning](../anbos-learning/SKILL.md) gates; production signals from [anbos-observability](../anbos-observability/SKILL.md).
