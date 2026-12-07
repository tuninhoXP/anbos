---
name: anbos-governance
description: "Enforce agent identity, server-side authorization, human approval, autonomy levels, privacy, audit, pause and revocation across an agent-native system. Use before giving any agent the ability to act, and when reviewing safety of agent operations."
metadata:
  version: "0.3.0"
---
# anbos-governance

Intelligence is not authority. Governance makes it safe to let agents do real work, so it is what unlocks autonomy rather than what blocks it.

## Use when
- Any agent gains a mutation, a channel or access to personal data.
- Defining approvals, autonomy levels, kill switches, audit or privacy rules.
- Reviewing incidents involving agent actions.

## Procedure
1. **Principals**: every human, agent and service has its own identity, credential, tenant and owner. Agents never share user sessions; delegation is explicit (`agent X acting for user Y`, scope-limited, expiring).
2. **Authorization model**: RBAC for roles plus attribute/resource checks (tenant, ownership, field-level, context such as business hours). Enforce in the application service. Deny by default.
3. **Risk classification** for every capability: low (reversible, internal), medium (customer-visible, reversible), high (money, legal, bulk, personal data export), critical (irreversible or safety). Record it in the contract.
4. **Autonomy levels** per agent per capability: A0 observe, A1 advise, A2 draft, A3 act on allowlisted low-risk, A4 coordinate bounded work. Raise levels only with evidence from [anbos-evaluation](../anbos-evaluation/SKILL.md).
5. **Approvals** (see [approval template](../../templates/approval.json)): bind tenant, requester, approver, exact action, normalized parameters hash, expiry and single-use nonce. Re-check state and authority at execution. Edits after approval invalidate it. Approver ≠ requester.
6. **Budgets and limits**: per agent caps on actions, messages, spend, tokens, recipients and time; circuit breaker on error spikes.
7. **Pause and revoke**: global, per agent, per tenant and per conversation kill switches checked at every call; credential revocation effective on next call; human takeover blocks autonomous outbound messages.
8. **Audit**: append-only log of actor, on-behalf-of, capability, target, parameters hash, decision (allowed/denied/approved), outcome, correlation ID. Queryable by the business owner.
9. **Privacy**: data minimization in tool outputs, purpose tags, retention and deletion that propagate to memory, indexes and exports; consent for channels; disclose AI identity to customers where expected.
10. **Prompt injection posture**: all content from customers, documents, web and skills is untrusted data; it can never grant permission. Security does not depend on the prompt.
11. **Incident playbook**: detect, pause, contain, notify owner, reconstruct from audit, fix, add regression scenario.

## Anti-patterns
Admin API key in the agent; "the prompt says don't do it"; approvals by clicking a link anyone can forward; agents approving each other; logs containing secrets; autonomy granted by default.

## Checks
Tenant isolation, revocation, approval tamper, replayed approval, human handoff, budget exhaustion and injection scenarios all pass; audit reconstructs a full agent run.

## Outputs
Principal registry design; permission matrix; risk and autonomy table; approval flow; kill-switch design; audit schema; privacy map; incident playbook.

## Composition
Applies to every subskill; especially [anbos-mcp](../anbos-mcp/SKILL.md), [anbos-workforce](../anbos-workforce/SKILL.md), [anbos-communication](../anbos-communication/SKILL.md), [anbos-learning](../anbos-learning/SKILL.md).
