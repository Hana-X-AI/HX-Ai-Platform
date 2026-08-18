# <SPEC-ID> — Tasks

> Template. Work breakdown for `<SPEC-ID>`. Each task below executes under its
> own owner-approved work order or immutable hashed task packet.

## Task list

| Task | Requirement(s) | Owner gate | Agent |
|------|----------------|------------|-------|
| <T1-id> | <R1, R2 …> | Explicit owner approval | <agent-id> |

## Per-task execution requirements

Every task:

1. Passes the universal **Library Read Gate** (HX-SD-003) before mutation: the
   assigned agent reads the applicable governed libraries and records its own
   `library-read-receipt.yaml` validating against
   `library/_schemas/library-read-receipt.schema.yaml`, retained at
   `governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml`.
2. Terminates in a retained report at
   `governance/reports/agent-runs/<agent-id>/<attempt-id>/` (`report.md`,
   `manifest.yaml`) with an explicit PASS / FAIL / BLOCKED / STOPPED status and
   an `index.yaml` entry.
3. Retains machine-generated evidence at
   `evidence/<host>/<mission-id>/<attempt-id>/` with byte-level provenance and
   a hashed handoff manifest.
4. Never claims independent validation or final acceptance; Tessa's validation
   is separate and follows the implementer's handoff.

## Task acceptance

<Task-level acceptance criteria, referencing the specification's AC list.>
