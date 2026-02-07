# Repository Guidelines

## Project Structure & Ownership
- `backend/` is the Python API service.
- `backend/app/agents/universal/agents.py` is the universal-agent service entrypoint.
- `backend/app/agents/universal/core/` contains graph, models, enums, prompts, LLM adapters, orchestrator, SGR schemas, tools, and utils.
- `frontend/` is the Next.js web app and agent playground.
- `infra/` contains local Docker Compose setup.
- `docs/` contains architecture, policy, and process docs.
- `codex/` contains Codex prompts, subagent templates, and skill playbooks.

## Commands
- `make setup`: install backend/frontend deps and git hooks.
- `make backend-dev`: run FastAPI dev server.
- `make backend-agent-smoke`: run sample POST request against the universal-agent endpoint.
- `make frontend-dev`: run Next.js dev server.
- `make compose-up`: run postgres + backend + frontend in Docker.
- `make compose-down`: stop local Docker stack.
- `make backend-test`: run backend pytest suite.
- `make frontend-test`: run frontend vitest suite.
- `make check`: run full quality gates locally.

## Quality Gates
- Commit gates: sanity/format hooks via pre-commit.
- Push gates: backend and frontend lint/type/test suites.
- CI must match local gates and block merges on failures.

## Coding Standards
- Python: PEP 8, 4-space indentation, strict typing.
- TypeScript: strict mode, explicit public types.
- Keep modules focused and avoid large mixed-responsibility files.
- Prefer SOLID-oriented design for new/changed business logic.
- Apply SOLID pragmatically: do not force abstractions for simple, stable code.

## Codex Operating Rules
- Follow `docs/process/codex-operating-model.md`.
- Follow `docs/architecture/universal-agent.md` for default agent structure.
- Use prompts from `codex/prompts/` for standard scenarios.
- Use role templates from `codex/subagents/` and skills from `codex/skills/`.
- Use `codex/scripts/install_local_skills.sh` to link local skills into `$CODEX_HOME/skills` when needed.

## Decision-Gate Rule (Important)
Codex must not autonomously implement decisions that significantly change user flow or user experience.

Approval-gated categories:
- authentication and onboarding UX
- major navigation / CJM flow
- role/permission behavior visible to users
- destructive action confirmations
- pricing/paywall presentation

Autonomous categories:
- internal architecture and refactoring
- tests, linting, typing, and tooling
- infra/dev-environment implementation details

## Documentation Rule
When adding commands, directories, env vars, workflows, or policies:
1. update `README.md`
2. update `AGENTS.md`
3. update affected docs under `docs/` and/or `codex/`
