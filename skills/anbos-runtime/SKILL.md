---
name: anbos-runtime
description: "Select and integrate replaceable agent runtimes (OpenBot, Hermes, Claude Agent SDK, LangGraph or others) and models into the business system with isolated profiles, MCP access, event wake-up, budgets, restart safety and portability. Use when choosing, deploying or swapping agent runtimes or models."
metadata:
  version: "0.3.0"
---
# anbos-runtime

Models and runtimes will change every few months. The business, its agents' identities and their memory must not.

## Use when
- Choosing where agents run, which model they use, or migrating between them.

## Procedure
1. **Requirements**: tool calling via MCP, durable sessions or resumable runs, per-agent isolation, event/webhook triggering, budgets, observability hooks, self-host vs managed, data residency, cost.
2. **Adapter boundary**: business system ↔ runtime through MCP (tools), work items (tasks) and a run API; nothing runtime-specific inside the business core.
3. **Profiles**: one isolated profile per agent per tenant (home, memory, skills, credentials); verify the runtime actually isolates them ([Hermes notes](../../runtimes/hermes.md), [OpenBot notes](../../runtimes/openbot.md)).
4. **Model routing**: pick model per task by quality/cost/latency; small models for classification and routing, stronger ones for reasoning; record model version per run; fallback provider on outage.
5. **Wake-up**: runtime leases work items from the event backbone; no long-lived free-running loops without a task.
6. **Limits**: max steps, tokens, time and tool calls per run; cancellation honored.
7. **Restart safety**: kill the runtime mid-run in tests; work resumes or is retried without duplicate effects.
8. **Pin and upgrade**: pin runtime and model versions; upgrade behind the evaluation suite.
9. **Portability**: export identity, approved memory and skills; import into another runtime; verify recall and behavior.

## Anti-patterns
Business logic inside agent framework code; one runtime profile for all agents; unpinned "latest" models in production; runtime holding the only copy of memory.

## Checks
Compatibility experiment from runtime notes; restart and swap-model scenarios; cross-profile access denied.

## Outputs
Runtime decision record; adapter design; profile layout; model routing table; upgrade procedure.

## Composition
Homes in [anbos-agent-home](../anbos-agent-home/SKILL.md); tools in [anbos-mcp](../anbos-mcp/SKILL.md); triggers in [anbos-events](../anbos-events/SKILL.md).
