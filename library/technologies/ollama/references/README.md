# references/ — Locally Authored References

This directory holds locally authored operational guidance for the ollama
library. It is authored by HX agents, not acquired upstream.

- `operational-notes.md` — operational guidance for the HX Ollama runtime
  work. Superseded knowledge is marked superseded, never deleted
  (knowledge/instructions.md rule 7).

## Citation rules

- Cite upstream sources by their globally unique source ID from
  `../source-lock.yaml`, never by bare URL.
- Cross-library citations must name the owning library and must be declared
  in both `../library.yaml` and `catalog/index.yaml` (contract section 11).
  The citation of `nvidia-cuda.compat-matrix` is declared in both.
- The retained artifact (`ollama.repo-docs-mdx-set`) may be quoted with
  attribution; it is MIT-licensed and commit-pinned.
