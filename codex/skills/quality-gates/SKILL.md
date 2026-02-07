# Skill: Quality Gates

## Trigger
Use before marking any task complete.

## Checklist
- Backend ruff check
- Backend mypy strict checks
- Backend pytest suite
- Frontend eslint
- Frontend typecheck
- Frontend vitest

## Failure policy
- Do not claim done with failing gates.
- Provide smallest safe fix and re-run checks.
