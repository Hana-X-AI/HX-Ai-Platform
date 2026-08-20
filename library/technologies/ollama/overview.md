---
schema: library-tier@1
tier: L1
library: ollama
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/technologies/ollama/README.md
  sha256: 189b9f208da02d4d3f0a5d2050208546306431cee27aea0924b8f55acf942de6
- path: library/technologies/ollama/library.yaml
  sha256: 2f012808898edcb5b0dcbf9bd9aeadceb6fe51c9a464ceaaa2db012404e1a868
- path: library/technologies/ollama/source-lock.yaml
  sha256: 2c8eafa27c2080d40c9c78e1a8bdac31d3c88522059b9bc4fa4d66c34b219ed5
---

# ollama — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

Ollama is the HX default local inference runtime under HX-SD-001. This library
covers running it, and the GPU support constraints that govern where it can run.

## What is held here

Seven official pages as verified metadata, plus one retained artifact —
`sources/ollama-docs-gpu-d67ad834.mdx`, commit-pinned, retained under the
project's MIT license verified at acquisition.

## Cross-library dependency

Declares a dependency on `nvidia-cuda.compat-matrix`. GPU claims resolve through
that matrix; this library does not restate it.

## When you need the full text

When planning a runtime deployment, or when a GPU compatibility question arises
that the retained GPU document does not settle.

## Boundaries

Runtime knowledge only. No HXS host is described here, and no deployment state
is asserted.
