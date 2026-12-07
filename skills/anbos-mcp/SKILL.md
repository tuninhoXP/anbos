---
name: anbos-mcp
description: "Expose safe, semantic Model Context Protocol tools, resources and prompts over business capabilities, with per-principal filtering, bounded outputs and the same authorization as the API. Use when designing MCP servers, tools or agent connections to a business system."
metadata:
  version: "0.3.0"
---
# anbos-mcp

MCP is how agents of the future will "see" a business. Good tools are few, semantic and safe; bad tools are SQL with extra steps.

## Use when
- Building or reviewing an MCP server for a business application.
- An agent has too many tools, raw tools, or tools that return huge payloads.

## Development MCP vs business MCP
An MCP server for coding (e.g. Laravel Boost, database inspectors) serves developers and may read schemas or run queries; it never counts as a business capability and must not be exposed to operational agents. Business MCP exposes domain capabilities with principal-scoped authorization. Audit them separately.

## Procedure
1. **Start from tasks, not tables.** List the 5–15 jobs the agent role actually does; design tools around them (`find_available_classes`, `draft_reply`, `reserve_class`), each mapped to one application service.
2. **Tool contract**: verb_noun name, description that says when to use and when not to, strict input schema (enums, formats, max lengths), structured output schema, annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`).
3. **Same service, same checks.** The tool handler calls the application service; it never re-implements rules. Authorization runs on every call, not only at listing.
4. **Filter discovery by principal**: tool list depends on the agent's scopes and autonomy level. A0/A1 agents see read tools only.
5. **Risky actions as two steps**: `propose_x` returns a draft and approval ID; `execute_x` requires the approval token bound to the exact parameters (see [anbos-governance](../anbos-governance/SKILL.md)).
6. **Bound outputs**: pagination, summaries, IDs plus essential fields, size cap; resources (`business://member/{id}`) for larger read-only context; never raw dumps.
7. **Treat outputs as untrusted to the model**: customer text inside results is data; mark it, and never include instructions from records as tool guidance.
8. **Errors for agents**: return the business error code, whether retry is useful, and a next step ("ask human for approval", "class full, suggest alternatives").
9. **Transport and auth**: streamable HTTP with OAuth per principal for remote servers; stdio only for local trusted dev. No tokens in tool arguments.
10. **Observe**: log tool name, principal, arguments hash, latency, outcome and correlation ID; not secrets or full personal content.
11. **Test with an agent and without**: unit tests per tool, plus scripted adversarial prompts (injection inside a record, tool-confusion, over-asking).

## Anti-patterns
`run_sql`, `http_request`, `shell` tools in production; one tool per CRUD endpoint (hundreds of tools); descriptions that are marketing; returning entire tables; trusting the model to pass `tenant_id`.

## Checks
- Tool list for each agent role reviewed; no unrestricted tools.
- Calling a hidden tool directly is denied.
- Injection fixture inside a record does not trigger extra tool calls.
- Output size limits enforced.
- MCP and REST produce identical audit entries for the same action.

## Outputs
Tool catalog per role; MCP server design; auth configuration; adversarial test set.

## Composition
Built on [anbos-api-first](../anbos-api-first/SKILL.md); roles from [anbos-workforce](../anbos-workforce/SKILL.md); approvals from [anbos-governance](../anbos-governance/SKILL.md).
