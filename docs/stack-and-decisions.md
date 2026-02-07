# Stack and Decision Boundaries

## Fixed stack
- Backend: FastAPI, LangGraph, SQLAlchemy 2.0, Alembic, PostgreSQL, pytest, ruff, mypy
- Frontend: Next.js (App Router), TypeScript, TanStack Query, Zod, React Hook Form
- Infra: Docker Compose (local), containerized services

## Default architecture
- Universal agent graph with:
  - ReAct-style orchestrator
  - Schema-Guided Reasoning (SGR) planning schemas for orchestration
  - Configurable LLM runtime (`mock` default, `openai` optional)
  - MCP-style tool gateway (default `think` tool)
  - Generating subagent nodes
- Reference: `docs/architecture/universal-agent.md`

## Core Codex scenarios
1. Build or extend the universal-agent graph from template.
2. Add agent capabilities (tools/subagents/orchestration) with autonomous delivery.
3. Review/debug/refactor agent loops with strict quality gates.

## Important decisions (approval required)
- Authentication UX and account lifecycle.
- Onboarding flow and major navigation changes.
- Permission model and role behavior visible to users.
- Destructive action UX and confirmation patterns.
- Pricing/paywall/plan presentation behavior.

## Autonomous decisions (Codex can execute)
- Internal architecture and refactoring of agent/runtime modules.
- Testing strategy and quality-gate implementation.
- MCP connector internals and tool wiring.
- Infrastructure scripts and local automation.

## Decision gate protocol
1. Codex detects a gated decision.
2. Codex presents 2-3 options with tradeoffs using `codex/prompts/decision-gate-template.md`.
3. User explicitly approves one option.
4. Codex implements only the approved option.
