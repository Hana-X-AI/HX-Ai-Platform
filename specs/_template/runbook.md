# <SPEC-ID> — Runbook

> Template. Operational runbook for work under `<SPEC-ID>`. Runbooks describe
> how; they grant no authority.

## Preconditions

<Preconditions: baselines, clean-tree requirements, pre-existing paths,
preflight digests.>

## Sequence

1. **Library Read Gate (HX-SD-003)** — before any mutation, read the
   applicable governed libraries (`library/README.md`,
   `library/catalog/index.yaml`, each applicable library's `library.yaml`,
   `source-lock.yaml`, and required references) and record an individual
   `library-read-receipt.yaml` validating against
   `library/_schemas/library-read-receipt.schema.yaml`. Write it to
   `governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml`.
   A failed gate halts with BLOCKED before mutation.
2. <Step>
3. <Step>

## Evidence retention

- Machine-generated evidence goes to `evidence/<host>/<mission-id>/<attempt-id>/`.
- Session captures are mode `0600`; session directories mode `0700`. Mode
  changes alter no bytes; digests must be unchanged by any mode normalization.
- Imported artifacts are copied byte-identically and verified by full SHA-256;
  imported content is never reformatted, re-hashed, normalized, or merged.

## Report-out

Every execution terminates in a retained report at
`governance/reports/agent-runs/<agent-id>/<attempt-id>/` (`report.md`,
`manifest.yaml`) with an explicit PASS / FAIL / BLOCKED / STOPPED status, and
an entry in `governance/reports/agent-runs/index.yaml`.

## Rollback / recovery

<Recovery procedures, if any. Rollback is never automatic and never
implementer-initiated; a blocked or failed attempt halts in place and
reports.>

## Safety boundaries

<Secret handling, host-contact prohibitions, mutation boundaries.>
