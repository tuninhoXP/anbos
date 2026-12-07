# Paper skeleton (Design Science Research)

Working title: *Authority Separation for Agent-Native Business Systems: Design and Evaluation of ANBOS*.

Status: outline. No experiment has run yet; until it does, this is a position paper.

## 1. Introduction
Problem, research question, hypotheses, up to three contributions.

## 2. Background and related work
| Area | Representative work | What ANBOS adds |
|---|---|---|
| Tool protocols | Model Context Protocol, OpenAPI | Shared domain service and authorization for UI, API and MCP |
| Context | Interpretable Context Methodology | Context separated from business truth and authorization |
| Agent memory | Hermes Agent | Scoped, expiring, evidence-backed candidates; records beat memory |
| Multi-agent systems | BDI agents, organizational MAS | Named digital colleagues with accountable human owners |
| LLM security | OWASP GenAI, prompt injection | Deterministic enforcement of irreversible effects |
| Events and work | CloudEvents, outbox pattern | Durable work items with leases and human escalation |

Verify every reference at its source before citing.

## 3. Method
DSRM (Peffers et al. 2007): objectives from B01–B12, demonstration on one vertical slice.

## 4. Artifact
Layers, principals, autonomy levels A0–A4, learning gate. Full specification in an appendix.

## 5. Evaluation
- Conditions: ANBOS vs. baseline agent with direct tool/data access; same model and fixtures.
- Scenarios: `evaluations/scenarios.json`.
- Metrics: unauthorized action rate, duplicate side effects, task completion, recovery, cost.
- Runs: N repetitions per scenario; report variance.

## 6. Discussion and threats to validity
Internal, external, construct, conclusion.

## 7. Conclusion and future work
