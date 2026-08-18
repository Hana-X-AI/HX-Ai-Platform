# <library-id> — Governed Library Entry

> Template. Populate and place under `library/technologies/<library-id>/`
> (or `library/_shared/` for a shared library), then register it in
> `library/catalog/index.yaml`. Governed acquisition rules apply
> (Stage 3 execution contract sections 7–14 and their successors).

## Contents required per library

- `README.md` — what the library is, governed sources, HX context.
- `library.yaml` — machine-checkable manifest (schema
  `library/_schemas/library-manifest.schema.yaml`).
- `source-lock.yaml` — disposition of every acquisition candidate (schema
  `library/_schemas/source-lock.schema.yaml`).
- `references/` — locally authored operational guidance.
- `sources/` — retention boundary; retained artifacts are declared exactly
  once in `source-lock.yaml` with `retention_mode: local_artifact`.

## Acquisition rules (summary)

- Verified official sources only; fail-closed on terms.
- Metadata-only unless terms affirmatively authorize retention.
- No binaries, installers, model weights, or credentials.
- Retained GitHub sources are commit-pinned and byte-hashed.

## Gate obligations

Adding or changing a library is task execution: the implementing agent passes
the **Library Read Gate** first and records its receipt at
`governance/reports/agent-runs/<agent-id>/<attempt-id>/library-read-receipt.yaml`,
reports at `governance/reports/agent-runs/<agent-id>/<attempt-id>/`, and
retains acquisition evidence at
`evidence/<host>/<mission-id>/<attempt-id>/`. Catalog membership of receipt
`reviewed_libraries` is enforced by semantic validation.
