# Scenario 3 Prompt: Review + Refactor Loop

```
Goal: Continuously review, debug, and refactor toward production quality.

Recommended trigger:
- Run `/review` for code-review-first mode, then execute fixes in priority order.

Review mode:
- Prioritize findings by severity: correctness, security, data integrity, regressions.
- Include precise file references and concrete fixes.

Refactor mode:
- Preserve behavior unless approved otherwise.
- Add tests before/with refactors where risk exists.
- Verify with lint/type/test gates after each meaningful batch.

Loop exit criteria:
- No critical findings remain.
- Quality gates pass.
- Residual risks are explicitly documented.
```
