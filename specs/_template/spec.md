---
id: <SPEC-ID>
title: <Title>
status: Draft — awaiting owner ratification
version: 0.1.0
ratified: <YYYY-MM-DD or pending>
---

# <SPEC-ID> — <Title>

> Template. Copy this file into `specs/<mission-id>/` and replace every
> `<…>` placeholder before ratification. A specification with undefined
> placeholders is not ratifiable.

## Owner Intent

<Restate the owner's intent for this specification.>

## Scope

<What is in scope and what is explicitly out of scope.>

## Authoritative Architecture / Requirements

| ID | Requirement | Implemented by |
|----|-------------|----------------|
| R1 | <Requirement> | <path> [stage] |

## Execution Controls

<Stage model, approval gates, prohibited work.>

## Acceptance Criteria

- AC-01: <Criterion>

## Out of Scope

<Prohibited or deferred work.>

## Authority

<Who implements, who validates, who accepts. Latest explicit owner direction
governs.>

## References

<List of referenced repository artifacts, each marked present or pending.>

## Change History

| Date | Version | Change |
|------|---------|--------|
| <YYYY-MM-DD> | 0.1.0 | Initial draft |

## Library Read Gate (mandatory for every execution task)

Every task executed against this specification requires the universal
Library Read Gate (HX-SD-003): the assigned agent reads the applicable
governed libraries and records an individual
`library-read-receipt.yaml` validating against
`library/_schemas/library-read-receipt.schema.yaml`, retained in the task's
attempt directory under `governance/reports/agent-runs/<agent-id>/<attempt-id>/`.

## Governed report and evidence paths (mandatory)

Every task terminating under this specification must produce:

- a retained report at
  `governance/reports/agent-runs/<agent-id>/<attempt-id>/` with `report.md`
  and `manifest.yaml`;
- retained evidence at `evidence/<host>/<mission-id>/<attempt-id>/` with a
  hashed handoff manifest;
- an entry in `governance/reports/agent-runs/index.yaml`.

No report, no handoff, no acceptance. Independent Tessa validation is never
claimed by an implementer.
