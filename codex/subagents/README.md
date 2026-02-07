# Subagent Templates

Codex does not require hard process-level subagents for this repo; instead, these files define role prompts you can apply within a task.

## Recommended roles
- `product-gatekeeper.md`: guards UX/CJM decisions and approval gates.
- `architecture-reviewer.md`: validates system fit and long-term maintainability.
- `feature-implementer.md`: executes full-stack feature delivery.
- `quality-guardian.md`: enforces tests, typing, linting, and regression checks.
- `debug-refactor-specialist.md`: root-cause analysis and safe refactoring loop.

## Usage
- Use one role for focused tasks.
- Chain multiple roles for complex work (gatekeeper -> implementer -> quality-guardian).
