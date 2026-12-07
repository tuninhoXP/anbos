---
name: anbos-memory
description: "Implement scoped, durable, correctable agent memory (working, episodic, semantic, procedural) where business records stay authoritative, with provenance, expiry, contradiction handling and deletion. Use for memory, recall, retention, personalization or portability of agents."
metadata:
  version: "0.3.0"
---
# anbos-memory

Memory makes an agent a colleague instead of a stranger every morning. Wrong memory makes it a liability. Design both.

## Use when
- Agents should remember preferences, past interactions or how things are done.
- Agents repeat outdated facts or mix data between customers.

## Memory types
| Type | Example | Store | Authority |
|---|---|---|---|
| Working | current task state | run context | ephemeral |
| Episodic | "on 3 Dec customer asked about yoga" | event/run log references | evidence |
| Semantic | "member prefers mornings" | memory store with provenance | advisory |
| Procedural | "how to handle refund requests" | skills/context | reviewed |
| Business facts | price, balance, booking | business system | **authoritative** |

## Procedure
1. **Decide what never goes in memory**: business facts, secrets, credentials, sensitive personal data beyond purpose.
2. **Record schema**: id, scope (agent/tenant/subject), claim, evidence reference, observed_at, confidence, source, version, status (candidate/active/superseded/expired), expiry, owner.
3. **Write path**: memory writes are candidates; low-risk private notes may auto-activate by policy; shared or institutional memory needs review ([anbos-learning](../anbos-learning/SKILL.md)).
4. **Read path**: retrieve by scope first (tenant + agent + subject), then relevance; check freshness and current authority; re-fetch any fact the business system owns.
5. **Contradictions**: new evidence supersedes old with a link; conflicting unverified claims are quarantined, never merged silently.
6. **Shared memory**: explicit readership and owner; institutional knowledge lives in context/skills, not in one agent's notes.
7. **Deletion and retention**: data subject deletion propagates to memory, embeddings, caches and exports; expired records are not retrieved.
8. **Correction UI**: humans can view, correct and delete what an agent remembers about them or the business.
9. **Restart and model change**: memory survives runtime restarts and model swaps; test it.

## Anti-patterns
Everything into one vector DB; memory overriding the system of record; no provenance; agents gossiping customer info across tenants; "memory" as a prompt that grows forever.

## Checks
Stale-memory scenario (current price wins); cross-tenant recall denied; deletion removes from index; restart recall works; correction supersedes.

## Outputs
Memory taxonomy; schema; write/read policies; retention rules; test scenarios.

## Composition
Learning promotion in [anbos-learning](../anbos-learning/SKILL.md); storage in [anbos-agent-home](../anbos-agent-home/SKILL.md); Hermes notes in [runtime](../anbos-runtime/SKILL.md).
