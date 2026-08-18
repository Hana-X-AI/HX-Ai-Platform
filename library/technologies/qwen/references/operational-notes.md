# Operational Notes — Qwen

Locally authored guidance. Upstream sources are cited by source ID.

## Identity (verified, rolling)

- The Qwen3.8 open model series is the current generation described by the
  official repository (`qwen.repo-qwen3.8`, pinned at commit
  2ea10dc725823bf7c3e21ce8557cbe15245132ae, retrieved 2026-08-18). The
  retained README is the pinned source of truth for what Qwen3.8 is.
- The Qwen3.8-27B model identity is verified from the official model card
  (`qwen.model-card-qwen3.8-27b`, pinned at Hugging Face revision
  1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0, lastModified
  2026-08-14T15:00:01Z per the Hugging Face API). The card frontmatter
  declares `license: apache-2.0` and the repository LICENSE (verified) is
  Apache License 2.0.
- The QwenLM/Qwen repository reference is replaced by QwenLM/Qwen3.8 per
  the Stage 3 contract; the superseded reference is not retained.

## Ollama availability (verified, rolling)

- The official Ollama library hosts the qwen3.8 family
  (`qwen.ollama-library-qwen3.8`) with the Qwen3.8-27B entry present.
- The published tag set verified on 2026-08-18 (`qwen.ollama-tags-
  qwen3.8`) includes: `qwen3.8:latest`, `qwen3.8:27b`,
  `qwen3.8:27b-q8_0`, `qwen3.8:27b-q4_K_M`, `qwen3.8:27b-bf16`,
  `qwen3.8:27b-nvfp4`, `qwen3.8:27b-mxfp8`, `qwen3.8:27b-mlx`,
  `qwen3.8:27b-mlx-bf16`, `qwen3.8:27b-mtp-bf16`,
  `qwen3.8:27b-mtp-q8_0`, and `qwen3.8:27b-mtp-q4_K_M`.
- Tag sets are rolling upstream information: re-check the tags page before
  any pull-policy decision.

## Not verified

- Hardware fit for specific HX hosts, preferred quantization, sustained
  performance, and operational acceptance are NOT verified by this
  library. Artifact existence does not imply any of these; per the
  contract, identifiers, sizes, and timestamps are recorded, and no
  benchmark or acceptance claim is made.

## Practice

- Model portfolio decisions are owned by Quincy (quincy-model-portfolio);
  this library supplies cited upstream evidence only.
- Before referencing Qwen3.8 capabilities in HX documentation, read the
  pinned README and model card rather than relying on memory.
- New upstream revisions supersede pinned artifacts only through governed
  acquisition; do not re-pin during unrelated tasks.

## HX boundary

No host state, no benchmark results, no operational acceptance claims.
