# ANBOS specification — v0.1.0 (draft)

The words MUST, MUST NOT, SHOULD and MAY denote proposed conformance requirements, not an external standard. See [maturity](MATURITY.md) for assessment. No implementation is certified by this repository.

## 1. Vocabulary and boundaries

- **Business OS:** source of truth for business data, policy, work and communication.
- **Principal:** authenticated human, agent or service, with tenant, identity and scoped authority.
- **Digital colleague:** named agent with stable identity, role, capabilities, accountable human owner, state and evaluation history.
- **Capability:** bounded domain operation with schema, preconditions, authorization, result and audit semantics.
- **Agent Home:** navigable context workspace derived from ICM; not a second transactional database.
- **Runtime:** replaceable agent execution environment. A model produces reasoning and language; the runtime manages sessions, tools and execution.
- **Work item:** durable unit of responsibility with assignee, deadlines, state and completion evidence.
- **Learning candidate:** untrusted proposed change to memory or a skill, awaiting validation and policy-controlled promotion.

## 2. Layer contract

| ID | Layer | Required behavior |
|---|---|---|
| B01 | Business Core | Domain services enforce invariants identically across UI, API, MCP and automation. |
| B02 | Data | Tenant-scoped authority and durable business truth; no direct agent database writes. |
| B03 | Capabilities | Typed REST and/or internal service contracts; semantic MCP tools with bounded outputs. |
| B04 | Context | Scoped navigation, source provenance, documented rules and versioned procedure references. |
| B05 | Workforce | Stable agent IDs, individual credentials, owner, status, role, scopes, budgets and revocation. |
| B06 | Communication | Normalize channel events; persist before dispatch; enforce consent and identity verification. |
| B07 | Events | Durable occurrence envelope, dedupe, retries, explicit failure handling. |
| B08 | Work | Durable assignment, leases, bounded attempts, cancellation and human escalation. |
| B09 | Cognition | Scoped memory, capability discovery and evidence-based learning. |
| B10 | Governance | Server-side authorization, approval, audit and pause; no prompt-only security. |
| B11 | Evaluation | Reproducible scenarios, observable runs, costs and regression gates. |
| B12 | Portability | Export appropriate identity/context/skills; revoke runtime access independently. |

## 3. Authority and identity

The backend MUST resolve tenant and principal from verified credentials. A contact sending a message is not authenticated merely by supplying a name or phone number. Channel identity binding and access to a particular business record MUST be checked separately. Each operation MUST authorize scope, resource, field and context. An agent MUST NOT create or expand its own authority. Policy updates require a separate authorized workflow. Store actor ID, delegated user if applicable, tool/action, target, timestamp, correlation ID and outcome; exclude secrets and unnecessary private content.

Autonomy profile: A0 observe; A1 advise; A2 draft; A3 perform explicitly allowlisted low-risk actions; A4 coordinate bounded work. Levels are not additive permissions. Approvals MUST bind the tenant, actor, exact action and normalized parameters, expiry and single-use nonce; recheck state and authority at execution. Human takeover pauses autonomous outbound communication for that conversation.

## 4. Capability contract

Each capability SHOULD declare `name`, `version`, `description`, `inputSchema`, `outputSchema`, scopes, risk class, side effects, pagination, idempotency policy and expected errors. MCP tool listings MUST filter by scope; execution MUST repeat the checks. Use stable business verbs, not an unrestricted SQL or shell tool. Use OpenAPI for HTTP contract discovery; use MCP for task-oriented calls. Both MUST share the application service and validation. Read tools return bounded, purpose-limited projections. Mutation retries reuse the same idempotency key; reuse with a different body fails.

## 5. Event and work contract

An event describes an occurrence, not a command. Suggested envelope: `id`, `type`, `version`, `tenant_id`, `occurred_at`, `subject`, `correlation_id`, `causation_id`, `data`. Events carry references rather than sensitive content. The domain mutation and outbox insert MUST be atomic when the event is essential; if storage cannot guarantee this, document and test reconciliation. Delivery is at least once: consumers dedupe by tenant, event and consumer; ordering is only claimed per explicitly supported key. Authenticate ingress and check replay windows. Webhook acceptance is not work completion.

Work transitions: `queued → leased → running → succeeded | failed | waiting_approval | canceled`. Failed work MAY retry with a bounded backoff; expired leases MAY be reclaimed. Use a fencing token or conditional state update to reject stale workers. Acknowledgment requires persisted evidence; dead-letter unresolved work, surface it to human owners. No indefinite self-delegation; cap depth, tokens, time and external effects.

## 6. Communication

Adapters translate provider messages into the canonical conversation model. The system MUST own inbox, consent/opt-out, recipient identity, delivery states and human handoff. Route on verified connection ownership, never a tenant field in a webhook. Official and unofficial WhatsApp/Instagram implementations MAY be used; record provider, operational risks, applicable terms, privacy obligations, session protection and fallback. Do not circumvent access controls or platform restrictions. Do not send unsolicited bulk messages. Never log session cookies or QR secrets. A provider outage must not corrupt business state. Preserve an uncertain-delivery state rather than blindly resend.

## 7. Context and memory

Apply [ICM Architect](https://github.com/RinDig/icm-architect) to route from a small `CONTEXT.md` to relevant domain procedures and authoritative references. Folder access is not authorization: actual retrieval must enforce tenant and role. Keep live balances, identities, tasks and permissions in the business system. Personal memory is scoped to agent and tenant; shared memory has explicit readership and owner. Candidate records include claim, evidence reference, observed time, confidence, scope, version, status and optional expiry. Do not persist secrets or gratuitous personal information. Contradictions supersede or quarantine prior records, not silently merge them. Retrieval validates current authority and freshness; current domain data beats memory. Retention/deletion propagate to searchable indexes and exports as appropriate.

## 8. Learning and discovery

Before acting, retrieve relevant context and approved skills. On a genuine capability gap, automatically invoke a configured discovery tool (e.g. `find-skills` via Vercel Skills CLI) with a generic non-sensitive query. Candidates are untrusted, reviewed for provenance, license, executable content, exfiltration, privileges, compatibility and pinned version. Discovery may be automatic; activation is policy-controlled and runs with restricted permissions. No uncontrolled installation, network access or secret exposure. If nothing qualifies, research or propose a local skill.

The learning cycle is Observe → Recall/Discover → Plan → Act → Verify → Reflect → Learn → Persist. The agent MUST distinguish observed evidence from inference. Verify using authoritative results, deterministic checks or human feedback. Reusable procedural knowledge becomes a skill candidate; durable facts become memory candidates. No changes to rules, permissions or approvals through learning. Promotion requires policy-based review, regression evaluation and rollback metadata; high-impact or organization-wide changes require authorized review. Rejected candidates remain quarantined or are deleted per policy. No unbounded recursive self-improvement.

## 9. Runtime and deployment

OpenBot and Hermes are reference integrations, not mandatory dependencies. For each deployment, pin runtime versions; test MCP authentication, identity isolation, event invocation, restart recall, learning behavior and export/revocation. Do not assume a shared Hermes home is safe for multiple agents or tenants. Keep provider/runtime credentials outside the context tree; use dedicated service accounts or isolated runtime profiles verified against actual versions. Prefer a modular monolith, durable database outbox and simple worker before additional infrastructure. See [runtime notes](runtimes/README.md).

## 10. Evidence and conformance

An assessment MUST cite code paths, commit, environment, actual test results and known gaps. Classify each requirement as pass, partial, fail or unverified. A demo is not evidence of production readiness. Test tenant isolation, injection, credential revocation, replay, duplicate side effects, approval tampering, offline recovery, stale memory, untrusted skill and learning rollback. Production data is never required for fixtures. Record remaining risk and responsible human owner. A conformance claim is voluntary, version-specific and must disclose its evidence.
