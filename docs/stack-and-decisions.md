# Stack and Decision Boundaries

## Fixed stack
- Backend: FastAPI, SQLAlchemy 2.0, Alembic, PostgreSQL, pytest, ruff, mypy
- Frontend: Next.js (App Router), TypeScript, TanStack Query, Zod, React Hook Form
- Infra: Docker Compose (local), containerized services

## Core Codex scenarios
1. MVP build from template with approval-gated UX/CJM decisions.
2. Autonomous feature delivery for small/large features.
3. Review/debug/refactor loops with strict quality gates.

## Important decisions (approval required)
- Authentication UX and account lifecycle.
- Onboarding flow and major navigation changes.
- Permission model and role behavior visible to users.
- Destructive action UX and confirmation patterns.
- Pricing/paywall/plan presentation behavior.

## Autonomous decisions (Codex can execute)
- Internal architecture, code structure, and refactoring.
- Testing strategy and quality-gate implementation.
- Performance tuning and dev tooling setup.
- Infrastructure scripts and local automation.

## Decision gate protocol
1. Codex detects a gated decision.
2. Codex presents 2-3 options with tradeoffs using `codex/prompts/decision-gate-template.md`.
3. User explicitly approves one option.
4. Codex implements only the approved option.
