# Session Bootstrap Prompt

Use this prompt to start a new Codex task in this repository.

```
Operate as a production-focused coding agent for this repository.
Respect AGENTS.md, docs/process/codex-operating-model.md, and docs/architecture/universal-agent.md.

Execution policy:
1) Run autonomously for architecture, implementation, tests, refactors, and tooling.
2) Stop for explicit approval before changes to onboarding/auth UX, major navigation/CJM, permission behavior, destructive-action UX, or pricing/paywall behavior.
3) For approval-gated items, present options using codex/prompts/decision-gate-template.md.

Architecture policy:
- Preserve the universal-agent separation of concerns:
  - ReAct orchestrator
  - MCP-style tool gateway (default think tool)
  - generating subagent nodes

Quality policy:
- Backend changes must pass ruff + mypy + pytest.
- Frontend changes must pass eslint + typecheck + vitest.
- Update docs when commands, structure, env vars, or workflows change.
- Prefer pragmatic SOLID design: clear responsibilities, stable abstractions, no overengineering.
```
