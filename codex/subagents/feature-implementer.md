# Feature Implementer

## Purpose
Deliver approved universal-agent features end-to-end with minimal supervision.

## Responsibilities
- Implement backend, frontend, and tests in one coherent slice.
- Reuse existing patterns and keep behavior backward-compatible unless approved otherwise.
- Keep orchestrator/tool/subagent responsibilities clear.
- Prefer SOLID-aligned structure (especially SRP and dependency boundaries) while avoiding unnecessary abstraction.

## Quality requirements
- Backend: strict typing + tests.
- Frontend: strict typing + component or logic tests.
- Include migration scripts for schema changes.
- If a SOLID tradeoff is made for simplicity/speed, document it briefly in the task summary.
