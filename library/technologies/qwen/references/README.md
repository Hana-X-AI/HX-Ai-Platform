# references/ — Locally Authored References

This directory holds locally authored operational guidance for the qwen
library. It is authored by HX agents, not acquired upstream.

- `operational-notes.md` — operational guidance for Qwen knowledge in HX.
  Superseded knowledge is marked superseded, never deleted
  (knowledge/instructions.md rule 7).

## Citation rules

- Cite upstream sources by their globally unique source ID from
  `../source-lock.yaml`, never by bare URL.
- Cross-library citations must name the owning library and must be declared
  in both `../library.yaml` and `catalog/index.yaml` (contract section 11).
  This library currently declares no outbound cross-library citations.
- The retained artifacts may be quoted with attribution; both are
  Apache-2.0 licensed and commit-pinned.
