# Codex Operating Model

## Objective
Deliver production-quality code with high autonomy while preserving explicit human control over critical UX decisions.

## Design preference (SOLID-lite)
- Use SOLID principles as a default design direction.
- Prioritize SRP and clear module boundaries for maintainability.
- Use dependency inversion at external boundaries (DB, HTTP clients, third-party services).
- Stay pragmatic: avoid unnecessary interfaces/abstractions when complexity is low.

## Execution phases
1. Context intake
- Read relevant files and constraints.
- Surface assumptions.

2. Decision-gate check
- If change impacts UX/CJM/permissions/navigation, stop and request approval with options.
- Use `codex/prompts/decision-gate-template.md`.

3. Plan and implement
- Break work into thin vertical slices.
- Implement with tests and strict typing.

4. Verify
- Backend: `ruff`, `mypy`, `pytest`.
- Frontend: `eslint`, `tsc`, `vitest`.
- Infra: container build sanity.

5. Report
- Return files changed, decisions made, checks executed, and remaining risk.

## Definition of done
- Behavior implemented and matches approved decision gates.
- Unit/integration tests added for changed logic.
- Quality gates pass locally and in CI.
- Docs updated (`README.md`, `AGENTS.md`, affected docs).
- Architecture is reasonably aligned with SOLID principles for the scope of the change.

## Escalation policy
- Block and ask only when approval-gated decisions or missing product constraints prevent correct implementation.
- Otherwise proceed autonomously.
