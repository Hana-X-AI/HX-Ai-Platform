# sources/ — Retention Boundary

## What may be retained locally

Currently nothing: this library holds no local artifacts. All four governed
sources are metadata-only. If future governed acquisition affirmatively
verifies redistribution terms, a retained copy may be added here only as a
declared `local_artifact`.

## What remains metadata-only

All four sources (`toolkit-docs`, `install-guide-linux`, `driver-docs`,
`compat-matrix`) are verified official and reachable, but remain
metadata-only because NVIDIA documentation terms do not authorize local
retention.

## Licensing and redistribution boundary

NVIDIA documentation carries NVIDIA proprietary terms. The contract's
fail-closed rule applies: no redistribution right is asserted unless
affirmatively verified. Metadata-only entries record their licensing
condition in `license_or_terms`.

## Source-lock relationship

Every file in this directory must be declared exactly once in
`../source-lock.yaml` with `retention_mode: local_artifact` and a
`local_path` resolving to it. A file present here without such a declaration
is an undeclared file and fails acceptance. Conversely, a declaration
without a matching file fails acceptance.

## Prohibited content

Binaries, installers, model weights, and credentials are never retained in
this directory or anywhere in the library plane. NVIDIA driver installers
and CUDA runfiles are never stored here.

## Current versus historical treatment

- `current`: actively maintained official documentation.
- `rolling`: upstream content that changes over time (toolkit releases,
  compatibility windows) — re-check before decisions.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. This library currently holds no historical
  sources.
