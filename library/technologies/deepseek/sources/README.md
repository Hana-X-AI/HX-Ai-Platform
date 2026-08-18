# sources/ — Retention Boundary

## What may be retained locally

Currently nothing: this library holds no local artifacts. Both governed
sources are metadata-only. DeepSeek documentation terms do not authorize
local retention, and no redistribution right was verified during
acquisition.

## What remains metadata-only

Both sources (`deepseek.docs-claude-code-integration`,
`deepseek.docs-model-identifiers`) are verified official and reachable at
api-docs.deepseek.com, but remain metadata-only.

## Licensing and redistribution boundary

DeepSeek documentation carries DeepSeek proprietary terms. The contract's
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
this directory or anywhere in the library plane. DeepSeek API keys are
never stored in the library or in reports.

## Current versus historical treatment

- `current`: the integration page, actively maintained by DeepSeek.
- `rolling`: the model/identifier reference — identifiers and mappings
  change upstream (e.g. V4-Pro-0813 / V4-Flash-0731 updates); re-check at
  decision time.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. This library currently holds no historical
  sources.
