# LangGraph Universal Agent Template

Production-minded starter for building custom LLM agents with a default universal-agent architecture.

## Universal Agent Architecture (default)

```text
             +--------------------+
             | User / App Layer   |
             +--------------------+
                       ↓
              +------------------+
              | Orchestrator     |
              | (ReAct + Routing)|
              +------------------+
          ↙                ↓            ↘
   Subagent A           MCP Tools       Subagent B
 (analysis logic)      / Services      (generation logic)
                      / Connectors
```

### Components
- Orchestrator (high-level agent): decides whether to ask for clarification, call a tool, or route to a generating subagent.
- Tools (MCP-style): includes a default Claude-inspired `think` tool for explicit intermediate reasoning.
- Generating subagents: two starter nodes (`analyst`, `composer`) tuned for general chatbot behavior.
- LLM runtime: configurable provider-backed inference (`mock` default, `openai` optional).

### Schema-Guided Reasoning (SGR)
- The orchestrator uses SGR-style schema planning (Cascade + Routing + Cycle) from `backend/app/agents/universal/core/sgr.py`.
- Generating nodes also use optional SGR output schemas to keep subagent outputs predictable and machine-auditable.
- SGR docs: [Schema-Guided Reasoning](https://abdullin.com/schema-guided-reasoning/)
- High-signal examples reviewed for alignment:
  - [vamplabAI/sgr-agent-core](https://github.com/vamplabAI/sgr-agent-core) (979 stars, checked February 7, 2026)
  - [vakovalskii/sgr-deep-research](https://github.com/vakovalskii/sgr-deep-research) (271 stars in cached snapshot)

## Fixed stack
- Backend: FastAPI, LangGraph, SQLAlchemy, Alembic, PostgreSQL
- Frontend: Next.js (App Router), TypeScript, TanStack Query, Zod, React Hook Form
- Local infra: Docker Compose
- Quality gates: pre-commit, ruff, mypy, pytest, eslint, tsc, vitest

## Repository structure

```text
.
├── backend/                                      # FastAPI service and universal agent
│   └── app/agents/universal/
│       ├── __init__.py                           # Public package exports
│       ├── agents.py                             # UniversalAgentService entrypoint
│       └── core/
│           ├── graph.py                          # LangGraph orchestration graph
│           ├── models.py                         # Shared state and decision models
│           ├── enums.py                          # NodeEnum, ToolEnum, OrchestratorAction
│           ├── prompts.py                        # System and task prompts
│           ├── llm.py                            # LLM provider adapter + structured output
│           ├── orchestrator.py                   # SGR-aware routing orchestrator
│           ├── sgr.py                            # SGR schemas and planner
│           ├── tools/                            # MCP tools package
│           └── utils/                            # Internal helpers
├── frontend/                             # Next.js playground for the universal agent
├── infra/                                # Docker compose setup
├── docs/                                 # Architecture and process docs
├── codex/                                # Codex prompts, subagents, skills
├── .pre-commit-config.yaml
├── Makefile
└── AGENTS.md
```

## Quick start

### 1) Prerequisites
- Python 3.12+
- `uv`
- Node.js 22+
- Docker + Docker Compose

### 2) Bootstrap
```bash
make setup
```

### 3) Configure env files
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local
```

### 4) Run locally
- Terminal 1: `make backend-dev`
- Terminal 2: `make frontend-dev`

### 5) Smoke-test universal agent endpoint
```bash
make backend-agent-smoke
```

### 6) Run in containers
```bash
make compose-up
```
Stop containers:
```bash
make compose-down
```

## Core API endpoint
- `POST /api/v1/agent/run`
- Request:
```json
{
  "message": "Think through architecture tradeoffs for my custom agent"
}
```

## Agent runtime configuration (`backend/.env`)
- `UNIVERSAL_AGENT_MAX_STEPS`: max orchestrator iterations before forced finalization.
- `UNIVERSAL_AGENT_LLM_PROVIDER`: `mock` (default) or `openai`.
- `UNIVERSAL_AGENT_LLM_MODEL`: model id used by the provider (for example `gpt-4.1-mini`).
- `UNIVERSAL_AGENT_LLM_TEMPERATURE`: generation temperature in `[0, 2]`.
- `OPENAI_API_KEY`: required when `UNIVERSAL_AGENT_LLM_PROVIDER=openai`.
- `CORS_ORIGINS`: comma-separated allowed origins.
- `DATABASE_URL`: preserved from base template for persistence-related extensions.

## Frontend runtime configuration (`frontend/.env.local`)
- `NEXT_PUBLIC_API_URL`: backend API base URL (default `http://localhost:8000`).

## Useful make targets
- `make backend-test`: run backend pytest suite.
- `make frontend-test`: run frontend vitest suite.
- `make check`: run full local quality gates.

## Quality gates
Install hooks:
```bash
uv sync --group dev
uv run --group dev pre-commit install --install-hooks --hook-type pre-commit --hook-type pre-push
```

Run all checks:
```bash
make check
```

## Codex setup
- Operating model: `docs/process/codex-operating-model.md`
- Universal-agent architecture: `docs/architecture/universal-agent.md`
- Session bootstrap: `codex/prompts/session-bootstrap.md`
- Scenarios:
  - Universal-agent MVP build: `codex/prompts/scenario-mvp-build.md`
  - Agent feature delivery: `codex/prompts/scenario-feature-delivery.md`
  - Agent review/refactor loop: `codex/prompts/scenario-review-refactor-loop.md`
- Decision gate template: `codex/prompts/decision-gate-template.md`
- Role templates: `codex/subagents/`
- Skills: `codex/skills/`
- Optional skill install script: `codex/scripts/install_local_skills.sh`

## Decision boundaries
Approval-gated decisions:
- onboarding/auth UX
- major navigation/CJM changes
- user-visible permission model
- destructive action UX
- pricing/paywall presentation

Codex-autonomous decisions:
- internal architecture/refactoring
- tests and quality tooling
- infra/dev-environment implementation details

## License
MIT - see `LICENSE`.
