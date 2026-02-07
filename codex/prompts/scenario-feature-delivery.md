# Scenario 2 Prompt: Autonomous Feature Delivery

```
Goal: Add a feature end-to-end with minimal supervision.

Execution flow:
1) Analyze relevant architecture and existing patterns.
2) Implement backend + frontend + tests in one coherent change set.
3) Run quality gates.
4) Summarize changed files, risks, and follow-ups.

Constraints:
- Do not alter user flow without approval.
- Keep backward compatibility unless explicitly approved.
- Prefer incremental schema changes with Alembic migrations.
```
