# CLAUDE.md — HX-Ai-Platform repository guide

Repository: HX-Ai-Platform — the Hana-X agentic AI engineering infrastructure
repository. Control-plane host: hxs-cp. Operator: hxsa.

## Working here

- The repository is specification-driven and stage-governed; each stage
  requires explicit owner approval before execution.
- Every task requires the Library Read Gate (see AGENTS.md and
  governance/policy/agent-execution-and-reporting.md) and a retained report
  under governance/reports/agent-runs/.
- The operating model chain is: owner intent → hx-meta-agent → Owen → Craig
  → Quincy → retained evidence handoff → Tessa → owner / governance
  decision.
- No agent validates its own work; implementers never claim independent
  validation.
- Git boundary: no commits, pushes, or merges without explicit owner
  direction.
- No secrets in tasks, logs, reports, evidence, or Git.

## Structure

Authoritative tree and full scope: specs/repository-foundation/spec.md.
Identity governance: governance/policy/repository-identity.md.
Standing directives: governance/directives/ (HX-SD-001 through HX-SD-006).
