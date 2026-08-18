# references/ — Locally Authored References

This directory holds locally authored operational guidance for the
claude-code library. It is authored by HX agents, not acquired upstream.

- `operational-notes.md` — operational guidance for Claude Code knowledge
  in HX. Superseded knowledge is marked superseded, never deleted
  (knowledge/instructions.md rule 7).

## Citation rules

- Cite upstream sources by their globally unique source ID from
  `../source-lock.yaml`, never by bare URL.
- Cross-library citations must name the owning library and must be declared
  in both `../library.yaml` and `catalog/index.yaml` (contract section 11).
  The kimi and deepseek libraries cite `claude-code.docs-model-config`;
  those citations are declared in the catalog and in the citing manifests.
