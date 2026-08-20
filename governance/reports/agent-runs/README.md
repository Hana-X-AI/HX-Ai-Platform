# governance/reports/agent-runs/ — Retained Agent Reports

Stage 4 plane of FOUNDATION-0001 (R6). This directory holds durable,
human-reviewable agent reports suitable for Git review and controlled sharing.

## Attempt-directory contract

Every assigned task terminates in one immutable attempt directory:

```
governance/reports/agent-runs/<agent-id>/<attempt-id>/
```

- Attempt id format: `<yyyymmddTHHMMSSZ>-<task-slug>`.
- Each attempt directory contains `report.md` and `manifest.yaml`, plus
  `library-read-receipt.yaml` where the task's Library Read Gate completed,
  `plan.md` where the task was planned through `hx-plan`, and a frozen copy of
  `GATES.md` where the plan declared acceptance gates.
- The gates ledger is **mutable while work proceeds** and lives outside this
  plane, in the external state plane. `hx-verify` freezes a copy in here at the
  end and records its digest in `manifest.yaml`. Nothing in an attempt directory
  rewrites itself; that is what makes the word *immutable* above true rather
  than aspirational.
- Reports are append-only after handoff; corrections require a new attempt or
  a clearly linked amendment.
- Every task — PASS, FAIL, BLOCKED, or STOPPED — creates exactly one attempt
  directory. A task without a report is incomplete and cannot be handed off
  or accepted (HX-SD-004).

## Required report contents

1. Executive outcome
2. Truth state: PASS, FAIL, BLOCKED, or STOPPED
3. Agent identity and ownership boundary
4. Provider and requested model route
5. Task, specification, and acceptance identifiers
6. Start and completion times in UTC
7. Authority and instructions reviewed
8. Complete Library Read Receipt
9. Preconditions and entry-gate results
10. Actions performed
11. Commands executed, with secrets redacted
12. Files created or changed
13. Validation and acceptance results
14. Evidence paths and hashes where appropriate
15. Decisions, assumptions, blockers, and deviations
16. Rollback status
17. Explicit unsupported claims or unavailable evidence
18. Handoff recipient and exact next action

## Index contract

`index.yaml` registers every retained report with: attempt_id, agent_id,
task_id, specification_id, provider, model, status, started_at, completed_at,
report_path, evidence_path, handoff_to, supersedes, notes. No report is
acceptance evidence without an explicit status. Invented historical runs are
never populated.

## Report and evidence boundary

- This directory contains durable, human-reviewable reports.
- `evidence/<host>/<mission-id>/<attempt-id>/` contains machine-generated
  execution evidence.
- Reports reference evidence by repository-relative path; they do not
  duplicate large raw output.
- Reports and evidence must never contain API keys, tokens, passwords,
  private keys, authorization headers, or secret-bearing environment output.
- An implementer must not modify or overwrite Tessa's report; Tessa creates
  her own independent attempt directory.

## Permanent agent directories

One directory per permanent agent (governance/registries/agent-catalog.yaml):

- `hx-meta-agent/`
- `owen-ubuntu-platform/`
- `craig-ollama/`
- `quincy-model-portfolio/`
- `tessa-independent-validation/`
- `hx-bootstrap-implementer/` — the temporary bootstrap execution identity
  (ADR-0004); produces reports, receipts, and evidence manifests only; no
  permanent contract, no catalog entry.

Governance: FOUNDATION-0001 (R6, AC-04);
governance/policy/agent-execution-and-reporting.md; HX-SD-001 through
HX-SD-006.
