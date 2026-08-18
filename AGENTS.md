# AGENTS.md — HX-Ai-Platform agent instructions

Every agent working in this repository must follow these instructions before,
during, and after every task.

## Library Read Gate

No library review → no execution. Before every task, the agent must read
AGENTS.md, .specify/memory/constitution.md, knowledge/instructions.md, the
active specification and task, and every applicable library README, manifest,
and source lock, then record its own Library Read Receipt. Prior memory is
not evidence of a current review. A failed gate produces a BLOCKED report.
Full rules: governance/policy/agent-execution-and-reporting.md.

## Report-Out Contract

Every task terminates in a retained report (PASS, FAIL, BLOCKED, or STOPPED)
under governance/reports/agent-runs/. A task without a report is incomplete
and cannot be handed off or accepted.
Full rules: governance/policy/agent-execution-and-reporting.md.

## Operating Model

Owner intent → hx-meta-agent → Owen (Ubuntu, NVIDIA, storage) → Craig (Ollama
runtime) → Quincy (model portfolio) → retained evidence handoff → Tessa
(independent validation) → owner / governance decision.
Full model: governance/policy/agent-operating-model.md.

## Identity and Boundaries

- Canonical repository identity: HX-Ai-Platform.
- No agent validates its own work; implementer verification is never
  independent validation.
- No commits, pushes, or merges without explicit owner direction.
- No secrets in tasks, logs, reports, evidence, or Git.
- Standing directives: governance/directives/ (HX-SD-001 through HX-SD-006).
