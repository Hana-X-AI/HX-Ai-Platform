# sources/ — Retention Boundary

## What may be retained locally

- `ollama-docs-gpu-d67ad834.mdx` — the GPU support reference from the
  ollama/ollama repository docs .mdx set, commit-pinned at
  d67ad83426633195089509347ffd4fe795120198, byte-hashed, retained under the
  repository's MIT license (verified during acquisition).
- Nothing else. Any future retention requires an affirmatively verified
  license and a declaration in `../source-lock.yaml`.

## What remains metadata-only

The seven docs.ollama.com pages (`docs-faq`, `docs-gpu`, `docs-import`,
`docs-context-length`, `docs-linux`, `docs-modelfile`, `docs-api`) are
verified official and reachable but remain metadata-only: the website copy
carries Ollama's own terms and no redistribution right was verified for
it. The remaining members of the repository .mdx set beyond the retained
representative file are referenced at their commit-pinned raw URLs.

## Licensing and redistribution boundary

- Retained repository artifact: MIT License, Copyright (c) Ollama; the
  pinned LICENSE was retrieved and verified during acquisition
  (2026-08-18). Attribution is preserved by the source lock entry and by
  this README.
- Website copy: Ollama website terms; metadata-only.

## Source-lock relationship

Every file in this directory must be declared exactly once in
`../source-lock.yaml` with `retention_mode: local_artifact` and a
`local_path` resolving to it. The retained artifact is declared by entry
`ollama.repo-docs-mdx-set`. A file present here without a matching
declaration, or a declaration without a matching file, fails acceptance.

## Prohibited content

Binaries, installers, model weights, and credentials are never retained in
this directory or anywhere in the library plane. Ollama installers, model
blobs, and GGUF files are never stored here.

## Current versus historical treatment

- `current`: actively maintained official documentation (all seven website
  pages and the pinned repository artifact).
- `rolling`: upstream content that changes over time.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. The superseded stale-path assumptions
  (docs/faq.md, docs/gpu.md, docs/import.md at mutable main) are rejected
  per contract A2 and are not retained.
