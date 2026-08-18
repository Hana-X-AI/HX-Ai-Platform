# Governance Agents — Instructions

This file governs agents working in the governance plane of HX-Ai-Platform
(catalog: governance/registries/agent-catalog.yaml).

## Library Read Gate

No library review → no execution. Every governance-plane task requires an
individual Library Read Receipt per
governance/policy/agent-execution-and-reporting.md. One agent's receipt
cannot satisfy another agent's gate. A failed gate produces a BLOCKED report.

## Report-Out Contract

Every task terminates in a retained report under
governance/reports/agent-runs/ with PASS, FAIL, BLOCKED, or STOPPED status.
No report, no handoff, no acceptance.

## Standing Directives

- HX-SD-001 — Ollama default runtime
- HX-SD-002 — Bash/SSH orchestration baseline (Ansible prohibited)
- HX-SD-003 — Universal Library Read Gate
- HX-SD-004 — Retained evidence and report-out
- HX-SD-005 — Independent validation
- HX-SD-006 — Agent Work Exchange Standard

## Boundaries

Governance records are owner-ratified; agents record, they do not decide. No
commits, pushes, or merges without explicit owner direction. No agent
validates its own work; implementer verification is never independent
validation.
