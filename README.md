# Pet Project Template (FastAPI + Next.js)

Production-minded template for MVP/small apps with explicit decision-gated Codex autonomy.

## Fixed stack
- Backend: FastAPI, SQLAlchemy, Alembic, PostgreSQL
- Frontend: Next.js (App Router), TypeScript, TanStack Query, Zod, React Hook Form
- Local infra: Docker Compose
- Quality gates: pre-commit, ruff, mypy, pytest, eslint, tsc, vitest

## Repository structure

```text
.
├── backend/                    # FastAPI service
├── frontend/                   # Next.js app
├── infra/                      # Docker compose and infra docs
├── docs/                       # Architecture and process docs
│   └── references/             # Imported reference prompts
├── codex/                      # Codex setup: prompts, subagents, skills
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

### 5) Run in containers
```bash
make compose-up
```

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
- Session bootstrap: `codex/prompts/session-bootstrap.md`
- Scenarios:
  - MVP build: `codex/prompts/scenario-mvp-build.md`
  - Feature delivery: `codex/prompts/scenario-feature-delivery.md`
  - Review/refactor loop: `codex/prompts/scenario-review-refactor-loop.md`
- Decision gate template: `codex/prompts/decision-gate-template.md`
- Role templates: `codex/subagents/`
- Skills: `codex/skills/`
- Optional skill install script: `codex/scripts/install_local_skills.sh`

## Use Codex effectively
1. Start each task with `codex/prompts/session-bootstrap.md`.
2. Pick one scenario prompt from `codex/prompts/` (paste it or reference its path in your instruction).
3. For UX/CJM-critical changes, require approval via `codex/prompts/decision-gate-template.md`.
4. Finish only after `make check` passes.


## Decision boundaries
Approval-gated decisions:
- onboarding/auth UX
- major navigation/CJM changes
- user-visible permission model
- destructive action UX

Codex-autonomous decisions:
- architecture/refactoring
- tests and quality tooling
- implementation details and infra scripting

## License
MIT - see `/Users/ostywise/Downloads/Projects/pet_project_setup/LICENSE`.
