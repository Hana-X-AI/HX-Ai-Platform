# Knowledge Instructions and Routing

## Library Read Gate

No library review → no execution. Before every task, read this file,
AGENTS.md, .specify/memory/constitution.md, the active specification and
task, and every applicable technology library (README.md, library.yaml,
source-lock.yaml) and retained reference. Record an individual Library Read
Receipt. A parent's receipt cannot satisfy a child's gate; a prior task's
receipt cannot satisfy a new task's gate. Stop with BLOCKED when required
knowledge is missing, stale, unverifiable, or conflicted.

## Routing Table

| Knowledge class | Canonical location | Producer | Consumer |
|-----------------|--------------------|----------|----------|
| Owner intent | specs/ (restated) | Owner, via hx-meta-agent | All agents |
| Specifications | specs/ | hx-meta-agent, ratified by owner | All agents, Tessa |
| Governance and decisions | governance/ | Owner / hx-meta-agent | All agents |
| Standing directives | governance/directives/ | Owner | All agents |
| Agent contracts | .claude/agents/ | hx-meta-agent, ratified by owner | All agents |
| Technology knowledge libraries | library/ | Governed acquisition | All agents, Tessa |
| Host desired state | platform/ | Implementation plane | Implementers |
| Host records | servers/ | Record plane, evidence-backed | All agents, Tessa |
| Implementation evidence | evidence/<host>/<mission-id>/<attempt-id>/ | Implementers | Tessa (via handoffs) |
| Handoff manifests | evidence/ | Producing agent | hx-meta-agent (structural), Tessa |
| Validation verdicts | Tessa's attempt reports and evidence | Tessa | Owner / governance, hx-meta-agent |
| Agent reports | governance/reports/agent-runs/ | Every agent | Owner, Tessa, hx-meta-agent |

## Rules

1. Single source of truth. Each knowledge class has exactly one canonical
   location; copies are transient and never normative.
2. Spec-first. No implementation without a ratified specification and a work
   order referencing requirement ids.
3. Evidence retention. Evidence is retained on the producing host until
   captured in a hashed handoff manifest; summaries are not evidence.
4. No agent validates its own work. Validation flows forward in the
   operating model; implementer verification is never independent
   validation.
5. No agent modifies another agent's evidence or reports. Tessa's verdicts
   are read-only to implementers.
6. Identity governance. The canonical identity is HX-Ai-Platform; the former
   identity must not reappear.
7. Supersede, never delete. Obsolete knowledge is marked superseded with a
   reference to its successor.
