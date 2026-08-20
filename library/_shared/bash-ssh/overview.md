---
schema: library-tier@1
tier: L1
library: bash-ssh
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/_shared/bash-ssh/README.md
  sha256: 794d45ecc717412d39f98b9bee8512254550b93500692df3016dbf1ff9146ced
- path: library/_shared/bash-ssh/library.yaml
  sha256: be11c763e3cf3539f586a3e1436df4727469bd2cb168939b95c073b79b35a665
- path: library/_shared/bash-ssh/source-lock.yaml
  sha256: 74081a29a78c39c2aaef728b449baae3e9e51643330cb4171edf5610741d4536
---

# bash-ssh — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

Bash and SSH are the orchestration baseline for every HX host. HX-SD-002 makes
that a standing directive and prohibits Ansible. Reach for this library before
writing any host-touching automation.

## What is held here

Locally authored operational guidance in `references/operational-notes.md`. The
GNU Bash manual and the OpenSSH manual pages are recorded in `source-lock.yaml`
as verified official metadata and are **not** retained locally.

## When you need the full text

When you are writing or reviewing host orchestration, or when a task claims a
Bash or SSH behaviour that the operational notes do not already settle.

## Boundaries

This library carries guidance, not host state. It asserts nothing about any
host's configuration, and library maintenance never contacts one.
