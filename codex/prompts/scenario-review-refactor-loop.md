# Scenario 3 Prompt: Universal-Agent Review + Refactor Loop

```
Goal: Continuously review, debug, and refactor the universal-agent stack toward production quality.

Recommended trigger:
- Run `/review` for code-review-first mode, then execute fixes in priority order.

Review mode:
- Prioritize findings by severity: correctness, security, data integrity, regressions.
- Include precise file references and concrete fixes.
- Verify orchestrator/tool/subagent boundaries remain explicit.

Refactor mode:
- Preserve behavior unless approved otherwise.
- Add regression tests where routing/tool behavior risk exists.
- Re-run quality gates after each meaningful batch.

Loop exit criteria:
- No critical findings remain.
- Quality gates pass.
- Residual risks are explicitly documented.
```
