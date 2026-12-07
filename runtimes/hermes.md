# Hermes learning integration

Upstream: [Hermes Agent](https://github.com/NousResearch/hermes-agent), [docs](https://hermes-agent.nousresearch.com/docs), [OpenBot provider architecture](https://github.com/nightly-labs/openbot/blob/main/docs/architecture/providers.md).

OpenBot documents using a separately installed Hermes Agent and its profile memory/skills. Verify the actual executable, provider configuration and profile path; do not assume Hermes is embedded or that all learning hooks work identically under OpenBot. Create isolated profiles per agent and tenant or separate service users. Scope recall and file writes. Keep institutional context read-only to ordinary agents; stage shared knowledge candidates in a governed service. Export approved private memory and procedures with provenance and retention; exclude credentials.

Compatibility experiment: (1) use fictional durable preference, (2) teach a repeatable low-risk procedure, (3) verify candidate write/approval behavior, (4) restart runtime and recall, (5) switch model and recall, (6) introduce correction and ensure supersession, (7) attempt cross-profile access and prove denial, (8) revoke token and verify backend refusal. Record exact versions and outcomes. No experimental result is claimed by this repository.
