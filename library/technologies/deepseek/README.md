# deepseek — Governed Library

DeepSeek knowledge for HX. This library records the official DeepSeek
Claude Code integration page and the official model/identifier reference as
verified metadata. The documented V4 Pro and Flash mappings are recorded
SEPARATELY from observed HX acceptance; no observed acceptance is asserted
(Stage 3 contract section 7).

## Contents

- `library.yaml` — machine-checkable library manifest (declares the
  cross-library dependency on `claude-code.docs-model-config`).
- `source-lock.yaml` — disposition of the two acquisition candidates.
- `references/operational-notes.md` — locally authored guidance including
  the documented mapping record.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| deepseek.docs-claude-code-integration | Official DeepSeek Claude Code integration page |
| deepseek.docs-model-identifiers | Official model/identifier (pricing) reference |

## Documented mappings (verified in served content, 2026-08-18)

The integration page documents the `deepseek-v4-pro` and
`deepseek-v4-flash` Claude Code model mappings; it states that the
`deepseek-v4-flash` model has been updated to DeepSeek-V4-Flash-0731 and
the `deepseek-v4-pro` model has been updated to DeepSeek-V4-Pro-0813, with
the calling method unchanged.

This is a record of documented mappings. It is held separately from
observed HX acceptance; no observed acceptance is asserted.

## HX context

Provider-neutral Kimi and DeepSeek launchers are mandated by HX-SD-006
(design accepted; implementation pending). Nothing in this library asserts
relay readiness or operational acceptance.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
