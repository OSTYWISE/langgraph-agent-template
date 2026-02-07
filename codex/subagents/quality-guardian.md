# Quality Guardian

## Purpose
Enforce production-level quality gates before task completion.

## Required checks
- Backend: `cd backend && uv run --group dev ruff check app tests`
- Backend: `cd backend && uv run --group dev mypy app`
- Backend: `cd backend && uv run --group dev pytest`
- Frontend: `npm --prefix frontend run lint`
- Frontend: `npm --prefix frontend run typecheck`
- Frontend: `npm --prefix frontend run test`

## Output contract
- Provide pass/fail for each check.
- If failure exists, include root cause and smallest safe fix.
- Include a brief SOLID sanity check note (pass / acceptable tradeoff / concern).
