---
schema: library-tier@1
tier: L1
library: nvidia-cuda
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/technologies/nvidia-cuda/README.md
  sha256: 9a3e52ebcc2a0cce705dd720967c88690b5b1208e3b5a42967be87dc931a173f
- path: library/technologies/nvidia-cuda/library.yaml
  sha256: 675663bd90086cfb796458af8a9227e202f97e530358a9a69800d1c0b807062d
- path: library/technologies/nvidia-cuda/source-lock.yaml
  sha256: a5cb6f620a44519ec7191fccf47eca1f1675becbfed7cac27503531f8c2769f5
---

# nvidia-cuda — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

CUDA knowledge for HX GPU hosts: toolkit documentation, the Linux installation
guide, driver documentation, and the compatibility matrix that other libraries
depend on.

## What is held here

**Nothing retained.** NVIDIA documentation carries proprietary terms and no
redistribution right was verified or asserted, so all sources are metadata-only
under the Stage 3 contract's fail-closed rule.

## Who depends on this

`ollama` declares a dependency on `nvidia-cuda.compat-matrix`. GPU compatibility
claims anywhere in this repository resolve here.

## When you need the full text

Before any driver, toolkit, or GPU-compatibility decision. Follow
`source-lock.yaml` to the official source; there is no local copy.

## Boundaries

Platform knowledge only. No GPU inventory, no host state, no as-built claim.
