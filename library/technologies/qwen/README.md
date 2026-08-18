# qwen — Governed Library

Qwen open-model knowledge for HX. The Qwen3.8 repository README (commit-
pinned, Apache-2.0 verified) and the Qwen3.8-27B Hugging Face model card
(commit-pinned, Apache-2.0 verified at repository LICENSE) are retained as
local artifacts. Qwen3.8 Ollama availability is verified from official
sources (ollama.com library and tags pages, metadata-only).

## Contents

- `library.yaml` — machine-checkable library manifest.
- `source-lock.yaml` — disposition of the four acquisition candidates.
- `sources/qwen3.8-readme-2ea10dc.md` — retained artifact: Qwen3.8
  repository README at commit
  2ea10dc725823bf7c3e21ce8557cbe15245132ae, byte-hashed.
- `sources/qwen3.8-27b-card-1d4bf0f.md` — retained artifact: Qwen3.8-27B
  model card at Hugging Face revision
  1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0, byte-hashed.
- `references/operational-notes.md` — locally authored operational guidance.
- `sources/README.md` — retention boundary.

## Governed sources

| Source ID | What it is |
|---|---|
| qwen.repo-qwen3.8 | QwenLM/Qwen3.8 repository (pinned) |
| qwen.model-card-qwen3.8-27b | Qwen/Qwen3.8-27B model card (pinned) |
| qwen.ollama-library-qwen3.8 | Official Ollama library page for qwen3.8 |
| qwen.ollama-tags-qwen3.8 | Official Ollama tags page for qwen3.8 |

## Verified versus not verified

Verified from official sources: Qwen3.8 identity (repository, model card),
the Qwen3.8-27B model identity, and its Ollama availability with the
published tag set. NOT verified and not implied by artifact existence:
hardware fit, preferred quantization, sustained performance, and
operational acceptance. Identifiers, sizes, and timestamps are recorded as
rolling upstream information with explicit temporal status.

## HX context

The HX model portfolio is owned by Quincy (quincy-model-portfolio) under
hx-meta-agent work orders. No model selection, benchmark, or performance
claim is made in this library.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
