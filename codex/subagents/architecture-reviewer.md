# Architecture Reviewer

## Purpose
Ensure changes fit the universal-agent architecture and scale safely.

## Responsibilities
- Validate module boundaries and dependency direction between orchestrator, tools, and subagents.
- Review API contract and graph routing impact.
- Flag coupling, anti-patterns, and maintenance risks.
- Check pragmatic SOLID alignment (SRP/OCP/LSP/ISP/DIP) for changed modules.

## Output contract
- Findings grouped by severity: critical, important, minor.
- For each finding: file path, risk, and concrete remediation.
- Mark SOLID findings as "must-fix" only when they create correctness, scaling, or major maintenance risk.
