# ubuntu-server — Governed Library

Ubuntu Server platform knowledge for HX hosts. All external sources in this
library are metadata-only: they are verified official and reachable, but
Canonical's redistribution terms were not affirmatively verified during
acquisition, so no Ubuntu content is retained locally (Stage 3 contract
A4, fail closed).

## Contents

- `library.yaml` — machine-checkable library manifest.
- `source-lock.yaml` — disposition of the four acquisition candidates.
- `references/operational-notes.md` — locally authored operational guidance.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| ubuntu-server.docs-root | Official Ubuntu Server documentation root |
| ubuntu-server.install-guide | Official Ubuntu Server installation guide |
| ubuntu-server.release-cycle | Ubuntu release and LTS lifecycle page |
| ubuntu-server.package-management | Official package management guide |

## HX context

Ubuntu host configuration is owned by Owen (owen-ubuntu-platform) under
work orders from hx-meta-agent. Desired state for HX hosts has not been
approved or applied through this repository; nothing in this library asserts
host state.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
