# library/ — Governed Local Knowledge Library

Stage 3 plane of FOUNDATION-0001, created 2026-08-18 by
hx-bootstrap-implementer under the owner-approved Stage 3 execution contract
revision 2.1.1. Operational baseline:
0d5cbcfa736d9a44158e28c4e7dd62967b987973.

## What this plane is

The library/ plane is the single source of truth for technology knowledge in
the HX-Ai-Platform repository: what each governed technology is, where its
official documentation lives, what may be retained locally, and what must be
consulted upstream. It is governed, not a free-form wiki: every library below
carries a machine-checkable manifest (library.yaml), a source lock
(source-lock.yaml) recording the disposition of every acquisition candidate,
locally authored operational guidance (references/), and a retention
boundary (sources/).

## Structure

- `_schemas/` — deterministic JSON Schemas governing library manifests,
  source locks, the catalog, and Library Read Receipts.
- `catalog/index.yaml` — the global registry: all eight libraries, every
  source identifier, and all cross-library dependency declarations.
- `technologies/` — the seven governed technology libraries: ubuntu-server,
  nvidia-cuda, ollama, qwen, claude-code, kimi, deepseek.
- `_shared/bash-ssh` — the eighth governed library: locally authored
  Bash/SSH orchestration guidance (HX-SD-002) with metadata-only external
  references.

## Reading and gate

The Library Read Gate (HX-SD-003;
governance/policy/agent-execution-and-reporting.md) requires every agent to
read the applicable library README, library.yaml, and source-lock.yaml
before every task, and to record its own Library Read Receipt. Receipts
validate against `_schemas/library-read-receipt.schema.yaml`.

## Retention boundary

- Retained artifacts live under each library's `sources/` and are declared
  exactly once in that library's `source-lock.yaml` with
  `retention_mode: local_artifact`. Nothing else may exist under `sources/`.
- Everything else is metadata-only: the source is verified official and
  reachable, but its terms do not authorize local retention.
- Binaries, installers, model weights, and credentials are never retained.
- Retained GitHub sources are commit-pinned and byte-hashed.

## Governance

- Spec: specs/repository-foundation/spec.md (FOUNDATION-0001, R10/AC-03).
- Directives: HX-SD-001 through HX-SD-006 (governance/directives/).
- Source acquisition controls: Stage 3 execution contract sections 7–14.
- Baseline: 0d5cbcfa736d9a44158e28c4e7dd62967b987973. No other commit is an
  operational baseline for this plane.
