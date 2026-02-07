# Codex Setup

This directory configures Codex for high-autonomy implementation of the LangGraph universal-agent template.

## What Codex should do autonomously
- Build and refactor orchestrator, tools, subagents, and graph wiring.
- Implement end-to-end backend/frontend changes with tests.
- Run local commands, quality gates, and CI-equivalent checks.
- Perform structured code reviews and risk-focused refactors.
- Keep docs synchronized with architectural changes.

## What Codex must not decide autonomously
Approval-gated decisions:
- onboarding and authentication UX
- major navigation / CJM flow changes
- permission model exposed to users
- destructive action UX and confirmations
- pricing/paywall presentation

## How to use this setup
- Use `codex/prompts/` for scenario prompts.
- Use `codex/subagents/` as role templates inside a task.
- Use `codex/skills/*/SKILL.md` for repeatable execution playbooks.
- Follow `docs/process/codex-operating-model.md` for phase-based execution.
- Follow `docs/architecture/universal-agent.md` to preserve architecture boundaries.

## Optional: install local skills into Codex
If your Codex setup resolves skills from `$CODEX_HOME/skills`, install symlinks with:

```bash
bash codex/scripts/install_local_skills.sh
```
