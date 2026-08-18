# Operational Notes — Ollama

Locally authored guidance. Upstream sources are cited by source ID.

## Runtime status in HX

- Ollama is the HX default local inference runtime (HX-SD-001). vLLM is
  reference-only and requires the approved exception process.
- Ollama runtime implementation is owned by Craig (craig-ollama) under
  hx-meta-agent work orders. This library records knowledge, not runtime
  state: no deployment status, benchmarks, or host state is asserted here.

## GPU support

The retained artifact `ollama.repo-docs-mdx-set` (commit-pinned, MIT)
states, as verified during Stage 3 acquisition:

- Ollama supports NVIDIA GPUs with compute capability 5.0+ and driver
  version 550 and newer; compute capability 5.0 through 6.2 requires driver
  version 570 or newer.

Cross-check any driver decision against `nvidia-cuda.compat-matrix`
(owning library: nvidia-cuda; citation declared in this manifest and in
`catalog/index.yaml`). The retained artifact carries NVIDIA card tables;
treat them as upstream information, not HX hardware selection.

## Model operations

- Consult `ollama.docs-modelfile` for Modelfile syntax (FROM, PARAMETER,
  TEMPLATE, SYSTEM) before authoring model configurations.
- Consult `ollama.docs-import` for importing model families; `ollama.docs-
  context-length` governs context configuration.
- API integration work consults `ollama.docs-api` (the /api path issues an
  HTTP 308 to /api/introduction; recorded in the source lock).
- The Qwen3.8 Ollama availability evidence (library page and tags) is owned
  by the qwen library (`qwen.ollama-library-qwen3.8`,
  `qwen.ollama-tags-qwen3.8`).

## Acquisition and retention notes

- Website pages (docs.ollama.com) are metadata-only. The repository .mdx
  documentation set is MIT-licensed; Stage 3 retained one representative
  file, `docs/gpu.mdx` at commit d67ad83426633195089509347ffd4fe795120198.
  Other members of the set remain available at their commit-pinned raw
  URLs and are referenced as metadata.
- Stale path assumptions (docs/faq.md, docs/gpu.md, docs/import.md as
  plain .md at mutable main) are rejected per contract A2; current .mdx
  paths at the pinned commit are authoritative for repository copies.
- The Ollama Linux installation guide (`ollama.docs-linux`) is the
  reference for any future governed Ollama installation work; installation
  itself is separately authorized work, never a library-maintenance action.

## HX boundary

No host state, no benchmark results, no operational acceptance claims.
