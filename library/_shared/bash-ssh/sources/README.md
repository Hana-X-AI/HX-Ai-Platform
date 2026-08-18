# sources/ — Retention Boundary

## What may be retained locally

Currently nothing: this library holds no local artifacts. Both governed
sources are metadata-only external references by contract (Stage 3
contract section 7): the bash-ssh library is locally authored, and its
external references are recorded as metadata.

## What remains metadata-only

Both sources (`bash-ssh.gnu-bash-manual`, `bash-ssh.openssh-man-pages`)
are verified official and reachable, but remain metadata-only by design.

## Licensing and redistribution boundary

- GNU Bash manual: GNU Free Documentation License. The manual is
  redistributable under GFDL terms, but the library retains no local copy
  because the contract defines bash-ssh external references as
  metadata-only; no local retention is required for HX operation.
- OpenSSH manual pages: BSD-licensed content on man.openbsd.org. Same
  metadata-only treatment.

## Source-lock relationship

Every file in this directory must be declared exactly once in
`../source-lock.yaml` with `retention_mode: local_artifact` and a
`local_path` resolving to it. A file present here without such a declaration
is an undeclared file and fails acceptance. Conversely, a declaration
without a matching file fails acceptance.

## Prohibited content

Binaries, installers, model weights, and credentials are never retained in
this directory or anywhere in the library plane. SSH keys and
authorization material are never stored here.

## Current versus historical treatment

- `current`: both external references are actively maintained upstream.
- `rolling`: upstream content that changes over time.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. This library currently holds no historical
  sources.
