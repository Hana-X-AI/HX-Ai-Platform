# Specifications

## Purpose

`specs/` is the specification plane of HX-Ai-Platform. It holds the
authoritative, owner-ratified specifications that drive all implementation.
Every specification restates owner intent as requirements and acceptance
criteria so that work is verifiable against something other than the
implementer's own description.

## Status Lifecycle

Specifications use these statuses:

| Status | Meaning |
|--------|---------|
| Draft | Written; not yet approved for execution |
| In Progress — Stage N of M | Approved staged execution; stage N active |
| Implemented — pending owner review | Content materialized; not yet accepted |
| Accepted | Independently accepted through the operating model |
| Superseded | Replaced by a later specification; never deleted |

## Template Location

The specification template plane will live at `specs/_template/` (Stage 4).
Until it exists, new specifications follow the structure of
`specs/repository-foundation/spec.md`.

## Rules

1. Implementation requires an approved active specification.
2. A specification restates requirements; it does not itself prove that
   anything was deployed or accepted. Proof lives in retained evidence and
   independent validation verdicts.
3. Specifications are superseded, never deleted; supersession is recorded in
   the change history.
