# Scenario 1 Prompt: Build Universal-Agent MVP

```
Goal: Build or extend an MVP starting from the universal-agent template.

Rules:
- Implement autonomously by default.
- Pause and request approval for any UX/CJM-critical decisions.
- Propose 2-3 options with tradeoffs for each approval-gated decision.

Deliverables:
1) Orchestrator logic updates (routing + ReAct flow).
2) MCP tool additions/changes.
3) Generating subagent nodes.
4) API and frontend integration.
5) Tests for all changed behavior.
6) Updated docs and run commands.

Definition of done:
- `make check` passes (or provide exact blocker + remediation).
- All approval-gated decisions are explicitly recorded with chosen option.
```
