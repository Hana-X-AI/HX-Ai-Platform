# sources/ — Retention Boundary

## What may be retained locally

- `qwen3.8-readme-2ea10dc.md` — Qwen3.8 repository README, commit-pinned
  at 2ea10dc725823bf7c3e21ce8557cbe15245132ae, byte-hashed, retained under
  the repository's Apache License 2.0 (verified during acquisition).
- `qwen3.8-27b-card-1d4bf0f.md` — Qwen3.8-27B model card, pinned at
  Hugging Face revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0,
  byte-hashed, retained under Apache License 2.0 (repository LICENSE and
  card frontmatter verified during acquisition).
- Nothing else. Model weights, tokenizers, and configuration files from
  the Hugging Face repository are explicitly NOT retained.

## What remains metadata-only

- `qwen.ollama-library-qwen3.8` and `qwen.ollama-tags-qwen3.8` (ollama.com
  website content) are verified official and reachable but metadata-only:
  the website copy carries Ollama's own terms.

## Licensing and redistribution boundary

- Retained artifacts: Apache License 2.0, verified at the pinned LICENSE
  files during acquisition (2026-08-18). Attribution is preserved by the
  source lock entries and by this README.
- Website copy (ollama.com): Ollama website terms; metadata-only.

## Source-lock relationship

Every file in this directory must be declared exactly once in
`../source-lock.yaml` with `retention_mode: local_artifact` and a
`local_path` resolving to it. The two retained artifacts are declared by
entries `qwen.repo-qwen3.8` and `qwen.model-card-qwen3.8-27b`. A file
present here without a matching declaration, or a declaration without a
matching file, fails acceptance.

## Prohibited content

Binaries, installers, model weights, and credentials are never retained in
this directory or anywhere in the library plane. Safetensors, GGUF, and
quantized model files are never stored here; the model card is retained as
documentation text only.

## Current versus historical treatment

- `current`: actively maintained official documentation.
- `rolling`: the Qwen sources here are version-dependent upstream
  information — identifiers, sizes, and timestamps roll with upstream
  releases; re-check at decision time.
- `historical`: superseded material, marked as such and never silently
  mixed with current guidance. The superseded QwenLM/Qwen repository
  reference is not retained (contract section 7).
