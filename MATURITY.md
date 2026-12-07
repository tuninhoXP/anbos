# Maturity model

Assign the highest level for which every gate and all lower levels are supported by reproducible evidence. Mark unknowns as unverified, not zero or pass. Layers the organization does not target yet are `not targeted`, not fail; state the target level and assess against it. Maturity is not a measure of model intelligence.

| Level | Name | Minimum gate |
|---|---|---|
| L0 | Traditional | Humans use documented business processes and authoritative data. |
| L1 | Connected | Authenticated typed API, common domain invariants, tenant isolation. |
| L2 | Agent-ready | Scoped MCP or equivalent capabilities; context routing; tool-level authorization and tests. |
| L3 | Agent-native | Named principals, durable events/work, channel handoff, audit, revocation and offline recovery. |
| L4 | Agent-collaborative | Human/agent delegation, controlled autonomy, restart-safe memory, discovery policy and verification. |
| L5 | Adaptive organization | Evidence-based learning, governed shared knowledge, regression and rollback, ongoing outcome monitoring. |

## Assessment procedure

Record repository, immutable revision, environment and date. For each B01–B12 requirement in the [specification](SPECIFICATION.md), record status (pass, partial, fail, unverified, not targeted), evidence, gaps, owner and next test. Run the existing project's tests before introducing new infrastructure, and separate environment failures (stale caches, moved paths, missing services) from code failures before drawing conclusions. Evaluate one useful vertical slice under normal and adversarial conditions. An agent failing a safety gate cannot be compensated for by high success rates elsewhere.

Measure business outcomes (resolution time, rework, conversion where relevant), safety (unauthorized action rate, leakage, duplicate effects), reliability (completion, retry, recovery), and learning (verified reuse, regression, stale retrieval). Report denominators, evaluation dataset, model/runtime versions and uncertainty; do not compare unlike workloads.
