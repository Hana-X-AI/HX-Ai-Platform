# sources/ — Retention Boundary

## What may be retained locally

Currently nothing: this library holds no local artifacts. Both governed
sources are metadata-only. Moonshot AI documentation terms do not
authorize local retention, and no redistribution right was verified during
acquisition.

## What remains metadata-only

Both sources (`kimi.docs-claude-code-kimi`, `kimi.docs-model-reference`)
are verified official and reachable at platform.kimi.ai, but remain
metadata-only.

## Licensing and redistribution boundary

Moonshot AI documentation carries Moonshot proprietary terms. The
contract's fail-closed rule applies: no redistribution right is asserted
unless affirmatively verified. Metadata-only entries record their licensing
condition in `license_or_terms`.

## Source-lock relationship

Every file in this directory must be declared exactly once in
`../source-lock.yaml` with `retention_mode: local_artifact` and a
`local_path` resolving to it. A file present here without such a declaration
is an undeclared file and fails acceptance. Conversely, a declaration
without a matching file fails acceptance.

## Prohibited content

Binaries, installers, model weights, and credentials are never retained in
this directory or anywhere in the library plane.

## Current versus historical treatment

- `current`: the integration guide, actively maintained by Moonshot AI.
- `rolling`: the model identifier reference — identifiers and guidance
  change upstream; re-check before decisions.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. The pre-Stage-3 acceptance observations are
  recorded in the operational notes as dated evidence, not as current
  claims.
