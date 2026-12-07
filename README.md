![ANBOS — Agent-Native Business Operating System](assets/banner.svg)

# ANBOS
**Build organizations that learn.** A meta-skill for systems of the future: businesses that run 100% digital and agent-native.

ANBOS is an open architectural methodology and modular meta-skill for business software where named AI agents and humans work together. The business application is their operational home: shared data, trusted capabilities, organizational context, communication, durable work and controlled learning. ANBOS is not an ERP, a model, an agent runtime or a claim of autonomous general intelligence.

> Maximize intelligence. Minimize hardcoded orchestration. Preserve deterministic guarantees.

**Status:** v0.3.0, public design draft. Contracts and examples are reference designs, not a production runtime or certified integrations. Feedback and reproducible experiments are welcome.

## Architecture
![Architecture: humans and AI agents share business services; memory and learning sit behind governed capabilities](assets/architecture.svg)

The business owns operational state. REST and MCP expose the same domain services. Events wake workers; tasks track responsibility. ICM supplies navigable context. OpenBot can host agents using Hermes, which supplies persistent learning capabilities. Each agent remains a distinct principal, regardless of model or runtime. WhatsApp and Instagram enter through provider-neutral communication adapters; official and unofficial providers are allowed subject to explicit operational acceptance and applicable rules.

## Start here

1. Read the [manifesto](MANIFESTO.md), [specification](SPECIFICATION.md) and [maturity model](MATURITY.md).
2. Load [anbos-architect](skills/anbos-architect/SKILL.md). It routes into focused subskills only when needed.
3. For an existing system, start with [migration](skills/anbos-migration/SKILL.md); preserve existing domain rules and stack.
4. Use [the sample organization](examples/club/CONTEXT.md) to understand a vertical slice, then adapt [templates](templates/README.md).
5. Run `python3 scripts/validate.py`. This checks package structure, local links and machine-readable fixtures; it does not certify production behavior.

### Installation
The skills follow the open [Agent Skills format](https://agentskills.io/specification). Install the meta-skill:

```sh
npx skills add tuninhoXP/anbos --skill anbos-architect
```

The meta-skill references sibling skills. Install the selected subskills as needed or install the whole `skills/` collection into your agent's skill directory. For a reliable local checkout, clone the repository and keep the directory tree intact; do not assume a single-skill installer copies sibling files. If the runtime cannot resolve siblings, locate the installed skill by name or request it explicitly. The [skill catalog](skills/README.md) is the routing map.

Prompt example:

> Use anbos-architect to audit this repository and design the smallest agent-native vertical slice. Use ICM Architect for the context workspace, Hermes-inspired memory and learning, and an approved skill-discovery mechanism. Preserve the existing stack and give evidence, tests, and a rollback plan before any production change.

### Companion skills
ANBOS works on its own: [anbos-context](skills/anbos-context/SKILL.md) carries the core of the Interpretable Context Methodology. For the full ICM toolkit (forms, templates, walk test, link-check scripts), also install [ICM Architect](https://github.com/RinDig/icm-architect) (MIT). Keep the folder named `icm-architect` and place it next to the ANBOS skills:

| Agent | Skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` or `.claude/skills/` in a project |
| Codex, Gemini CLI | `~/.agents/skills/` |
| Hermes Agent | `~/.hermes/skills/` |
| Claude apps | zip the folder and upload it under Customize → Skills |

```sh
git clone https://github.com/RinDig/icm-architect ~/.claude/skills/icm-architect
```

When it is installed, ANBOS uses it automatically for context work; when it is missing, ANBOS says so once and continues.

## Learning loop
![Observe, recall, discover, plan, act, verify, reflect, persist](assets/learning-loop.svg)

A missing competency triggers automatic discovery, not blind installation. A learning candidate must contain evidence, scope, provenance, expiration when appropriate and a verification plan. Personal and institutional knowledge are separate; business records remain authoritative. Promotion of a learned skill cannot grant new privileges.

## Research
ANBOS is developed as a Design Science Research artifact. The [paper skeleton](paper/README.md) and the [research skill](skills/anbos-research/SKILL.md) describe the research question, baseline and evaluation protocol. Reproducible evidence reports are the most valuable contribution. Cite with [CITATION.cff](CITATION.cff).

## Resumo em português
ANBOS é uma metodologia aberta para "sistemas do futuro": empresas com operação 100% digital, automatizada e agent-native. Serve para software de negócio onde agentes de IA nomeados e humanos trabalham juntos sobre os mesmos serviços de domínio. O LLM raciocina; serviços determinísticos garantem autorização, integridade e efeitos irreversíveis. Comece pela meta-skill [anbos-architect](skills/anbos-architect/SKILL.md).

## Documents

- [Architecture and normative requirements](SPECIFICATION.md)
- [Maturity and assessment](MATURITY.md)
- [Meta-skill and subskills](skills/README.md)
- [Runtime integration notes](runtimes/README.md)
- [Security and responsible disclosure](SECURITY.md)
- [Upstream references and attribution](REFERENCES.md)
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [License](LICENSE)

ANBOS is independently maintained; it is not affiliated with or endorsed by the upstream projects it references.
