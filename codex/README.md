# Codex Setup

This directory contains the operating setup for using Codex as a high-autonomy engineering agent with explicit decision gates.

## What Codex can do
- Implement end-to-end features across backend, frontend, tests, and infra.
- Run local commands, linters, tests, migrations, and CI-relevant checks.
- Perform structured code reviews (including `/review` workflows), identify risks, and propose fixes.
- Refactor code while preserving behavior and keeping tests green.
- Maintain project docs and enforce repository standards.

## What Codex should not decide autonomously
Codex must not independently decide user-flow-critical behavior.

Approval-gated decisions:
- onboarding and authentication UX
- major navigation / CJM flow changes
- permission model exposed to users
- destructive action UX and confirmations

## How to use this setup
- Use `codex/prompts/` for scenario prompts.
- Use `codex/subagents/` as role templates inside a task.
- Use `codex/skills/*/SKILL.md` for repeatable execution playbooks.
- Follow `docs/process/codex-operating-model.md` for phase-based execution.

## Optional: install local skills into Codex
If your Codex setup resolves skills from `$CODEX_HOME/skills`, install symlinks with:

```bash
bash codex/scripts/install_local_skills.sh
```
