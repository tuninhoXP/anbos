# OpenBot reference integration

Upstream: [repository](https://github.com/nightly-labs/openbot), [automation](https://github.com/nightly-labs/openbot/blob/main/docs/automation.md), [webhooks](https://github.com/nightly-labs/openbot/blob/main/docs/webhooks.md), [providers](https://github.com/nightly-labs/openbot/blob/main/docs/architecture/providers.md).

1. Select pinned deployment and supported provider; create one named agent and an isolated workspace/profile.
2. Bind agent's scoped MCP token through runtime secret mechanism, not committed context. Verify read-only initialize/list/call.
3. Use supported signed webhook/routine or local automation bridge to wake the assigned agent with a minimal task ID. Confirm event acceptance and runtime result separately.
4. Agent reads task and calls semantic tools; report evidence via authenticated business capability. A durable task lease and idempotency remain in the system.
5. Pause runtime or revoke token; test offline recovery and no duplicate effect. If runtime cannot isolate agent profiles, isolate processes or deployments.

No endpoint or config key is asserted here without deployment inspection. The gateway, dispatcher and task API in ANBOS are proposed contracts, not existing OpenBot endpoints.
