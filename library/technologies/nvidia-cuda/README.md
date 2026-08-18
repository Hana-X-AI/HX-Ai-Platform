# nvidia-cuda — Governed Library

NVIDIA CUDA platform knowledge for HX GPU hosts: the CUDA Toolkit
documentation, the CUDA Installation Guide for Linux, NVIDIA driver
documentation, and the CUDA compatibility matrix. All external sources in
this library are metadata-only: NVIDIA documentation carries proprietary
terms, and no redistribution right was verified or asserted (Stage 3
contract section 7, fail closed).

## Contents

- `library.yaml` — machine-checkable library manifest.
- `source-lock.yaml` — disposition of the four acquisition candidates.
- `references/operational-notes.md` — locally authored operational guidance.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| nvidia-cuda.toolkit-docs | Official CUDA Toolkit documentation |
| nvidia-cuda.install-guide-linux | CUDA Installation Guide for Linux |
| nvidia-cuda.driver-docs | NVIDIA driver documentation |
| nvidia-cuda.compat-matrix | CUDA driver/version compatibility matrix |

## Cross-library citations

The ollama library cites `nvidia-cuda.compat-matrix` (declared in
`catalog/index.yaml` and in the ollama library manifest): Ollama GPU support
conditions driver and compute-capability versions against this matrix.

## HX context

NVIDIA GPU stack configuration is owned by Owen (owen-ubuntu-platform)
under work orders from hx-meta-agent. No host state, driver versions, or
GPU inventory is asserted in this library.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
