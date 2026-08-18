# <SPEC-ID> — Acceptance

> Template. Acceptance criteria and verification strategy for `<SPEC-ID>`.
> Implementer verification is never independent validation.

## Acceptance classes

1. **Implementer verification** — deterministic structural checks performed by
   the implementer during task execution.
2. **Independent validation** — a separate Tessa attempt with her own Library
   Read Receipt, independent reproduction, evidence review, and a PASS, FAIL,
   BLOCKED, or STOPPED verdict.
3. **Governance acceptance** — the owner / governance decision, taken only
   after Tessa's verdict.

## Acceptance checks

| ID | Check |
|----|-------|
| C01 | <Check> |

## Required gate evidence

Every accepted task must show:

- a valid `library-read-receipt.yaml` at
  `governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml`
  (HX-SD-003; validating against
  `library/_schemas/library-read-receipt.schema.yaml`). Each task begins with
  the universal **Library Read Gate** — no library review, no execution;
- a retained report at
  `governance/reports/agent-runs/<agent-id>/<attempt-id>/` with an explicit
  status and an `index.yaml` entry;
- retained evidence at `evidence/<host>/<mission-id>/<attempt-id>/` with
  hashes.

No Library Read Receipt, no report, no handoff, no acceptance.

## Out of scope for implementers

Independent validation and final acceptance. Tessa validates; the owner
accepts.
