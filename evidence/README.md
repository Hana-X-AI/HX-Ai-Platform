# evidence/ — Retained Execution Evidence

Stage 4 plane of FOUNDATION-0001. Machine-generated execution evidence lives
here, per host and mission:

```
evidence/<host>/<mission-id>/<attempt-id>/
```

## Report and evidence boundary

- `governance/reports/agent-runs/` contains durable, human-reviewable reports
  suitable for Git review and controlled sharing.
- This directory contains machine-generated execution evidence: session
  captures, task packets and sidecars, erratum and supersession records,
  verification fixtures and results, and import manifests.
- Reports reference evidence by repository-relative path; they do not
  duplicate large raw output.
- Evidence must never contain API keys, tokens, passwords, private keys,
  authorization headers, or secret-bearing environment output.
- Session captures are retained with mode `0600`; session directories are
  mode `0700`. Mode changes alter no bytes; digests must be unchanged by any
  mode normalization.
- Evidence is retained until captured in a hashed handoff manifest;
  summaries are not evidence (knowledge/instructions.md rule 3).

## Host directories

- `hxs-cp/` — control-plane host; hosts this repository. Bootstrap evidence
  lives under `hxs-cp/repository-foundation/`.
- `hxs-1/` through `hxs-4/` — governed-empty at Stage 4. Their HX-Ai-Platform
  deployment and configuration states are UNVERIFIED; no fabricated host
  state, no as-built claims, and no evidence is placed here until real,
  verified implementation work occurs.

## Import and provenance

Imported evidence is copied byte-identically and verified by full SHA-256
against the canonical path manifest of the importing contract. Imported
content is never reformatted, re-hashed, normalized, or merged; historical
embedded state (such as point-in-time manifest fields) is preserved verbatim.
Post-import canonical state is recorded additively in the destination
`import-manifest.yaml` and in the report index.

Governance: FOUNDATION-0001 (R6); HX-SD-004; HX-SD-006;
governance/policy/agent-execution-and-reporting.md.
