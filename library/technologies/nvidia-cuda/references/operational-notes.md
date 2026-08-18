# Operational Notes — NVIDIA CUDA

Locally authored guidance. Upstream sources are cited by source ID; all are
metadata-only in this library.

## Which official page answers what

- CUDA Toolkit documentation and programming guides:
  `nvidia-cuda.toolkit-docs` (rolling — toolkit versions iterate).
- CUDA Installation Guide for Linux: `nvidia-cuda.install-guide-linux`.
- NVIDIA driver documentation: `nvidia-cuda.driver-docs`.
- Driver/toolkit compatibility: `nvidia-cuda.compat-matrix` (rolling —
  re-check before any driver or toolkit version decision).

## Driver and toolkit compatibility practice

- The compatibility matrix is authoritative for pairing driver versions
  with CUDA toolkit versions. Do not hardcode pairings in HX records; cite
  `nvidia-cuda.compat-matrix` at decision time.
- CUDA minor-version compatibility means a newer toolkit can run on an
  older driver within the documented bounds; verify bounds against the
  matrix rather than assuming.

## Ollama linkage

- The retained Ollama GPU support artifact (`ollama.repo-docs-mdx-set`,
  owning library: ollama) states that Ollama supports NVIDIA GPUs with
  compute capability 5.0+ and driver version 550 and newer, with driver
  570+ for compute capability 5.0 through 6.2. These conditions are
  cross-checked against `nvidia-cuda.compat-matrix`; the citation is
  declared in the ollama manifest and in `catalog/index.yaml`.

## Acquisition notes

- docs.nvidia.com serves content-bearing pages to unauthenticated
  retrieval, but NVIDIA documentation carries proprietary terms; per the
  contract's fail-closed rule no NVIDIA content is retained locally.
- The driver-docs and compat-matrix retrievals followed official-domain
  redirects; the full chains are recorded in the Stage 3 report.

## HX boundary

- The NVIDIA GPU stack for HX hosts is owned by Owen
  (owen-ubuntu-platform) under hx-meta-agent work orders.
- No host state, driver versions, GPU inventory, or benchmark results are
  asserted in this library.
