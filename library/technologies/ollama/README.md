# ollama — Governed Library

Ollama knowledge for the HX default local inference runtime (HX-SD-001).
Seven official documentation pages are held as verified metadata, and one
commit-pinned repository source (docs/gpu.mdx from the ollama/ollama
repository) is retained as a local artifact under the repository's
MIT license, verified during acquisition.

## Contents

- `library.yaml` — machine-checkable library manifest (declares the
  cross-library dependency on `nvidia-cuda.compat-matrix`).
- `source-lock.yaml` — disposition of the eight acquisition candidates.
- `sources/ollama-docs-gpu-d67ad834.mdx` — retained artifact: GPU support
  reference from the ollama/ollama repository at commit
  d67ad83426633195089509347ffd4fe795120198, byte-hashed.
- `references/operational-notes.md` — locally authored operational guidance.
- `sources/README.md` — retention boundary.

## Governed sources

| Source ID | What it is |
|---|---|
| ollama.docs-faq | Official FAQ (docs.ollama.com) |
| ollama.docs-gpu | Official GPU support page (docs.ollama.com/gpu) |
| ollama.docs-import | Official model import guide |
| ollama.docs-context-length | Official context-length reference |
| ollama.docs-linux | Official Linux installation guide |
| ollama.docs-modelfile | Official Modelfile reference |
| ollama.docs-api | Official API reference (docs.ollama.com/api → /api/introduction) |
| ollama.repo-docs-mdx-set | Commit-pinned repository .mdx documentation set (representative file retained) |

## Acquisition notes

The stale `docs/faq.md`, `docs/gpu.md`, `docs/import.md` path assumptions
are rejected (contract A2). Current paths were resolved from the official
sitemap and the commit-pinned repository tree during acquisition.

## HX context

Ollama runtime implementation is owned by Craig (craig-ollama) under
hx-meta-agent work orders. No runtime state, benchmarks, or deployment
status is asserted in this library.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
