# sources/ — Retention Boundary

## What may be retained locally

Currently nothing: this library holds no local artifacts. All seven
governed sources are metadata-only. Anthropic documentation terms do not
authorize local retention, and no redistribution right was verified during
acquisition.

## What remains metadata-only

All seven sources (`docs-settings`, `docs-model-config`, `docs-headless`,
`docs-hooks`, `docs-agent-sdk`, `docs-remote-control`,
`docs-github-actions`) are verified official and reachable at
code.claude.com/docs, but remain metadata-only.

## Licensing and redistribution boundary

Anthropic documentation carries Anthropic proprietary terms. The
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

- `current`: actively maintained official documentation (all seven
  entries).
- `rolling`: upstream content that changes over time — re-check before
  decisions that depend on exact configuration syntax.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. This library currently holds no historical
  sources.
