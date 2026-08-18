# bash-ssh — Governed Library (shared)

The eighth governed library, owner-confirmed 2026-08-18. Bash/SSH is the
HX orchestration baseline (HX-SD-002); Ansible is prohibited. This library
is locally authored with metadata-only external references: the GNU Bash
manual and the OpenSSH manual pages are recorded as verified official
metadata and are not retained locally.

## Contents

- `library.yaml` — machine-checkable library manifest.
- `source-lock.yaml` — disposition of the two acquisition candidates.
- `references/operational-notes.md` — locally authored Bash/SSH
  orchestration guidance for HX.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| bash-ssh.gnu-bash-manual | GNU Bash manual (single-page HTML) |
| bash-ssh.openssh-man-pages | OpenSSH manual pages (OpenBSD man pages) |

## Why this is the eighth library

The specification tree lists seven `technologies/` libraries; R10 and
AC-03 reference "eight libraries". Per the Stage 3 contract section 5,
`_shared/bash-ssh` is the eighth governed library, locally authored with
metadata-only external references, and receives a full `sources/README.md`
on the same terms as the seven technology libraries.

## HX context

Bash/SSH tooling in the platform/ plane follows HX-SD-002. This library
records knowledge, not host state.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
