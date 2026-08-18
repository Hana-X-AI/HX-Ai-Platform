# kimi — Governed Library

Kimi knowledge for HX. This library records the official Kimi Claude Code
integration guide and the official model/identifier reference as verified
metadata, and carries the Stage 3 contract's Kimi acceptance record
(section 7.1): acceptance status PARTIAL. It does not assert relay
readiness.

## Contents

- `library.yaml` — machine-checkable library manifest (declares the
  cross-library dependency on `claude-code.docs-model-config`).
- `source-lock.yaml` — disposition of the two acquisition candidates.
- `references/operational-notes.md` — locally authored guidance including
  the acceptance record and future relay acceptance criteria.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| kimi.docs-claude-code-kimi | Official Kimi guide for Claude Code integration |
| kimi.docs-model-reference | Official model/identifier reference (docs overview) |

## Acceptance status (Stage 3 contract section 7.1)

Kimi acceptance for HX relay operation is PARTIAL:

- Primary inference with bare `kimi-k3`: PASS (exit 0, 2026-08-18).
- `generate_session_title` auxiliary request with bare `kimi-k3`: FAIL /
  WARN (`[claude-code:unrecognized_model] {"model":"kimi-k3",...}`).
- `kimi-k3[1m]`: ATTEMPTED — inconclusive (same title-generation warning
  class; request timed out). Not untested.
- Official guidance recommends `kimi-k3[1m]` for all Claude Code model
  mappings.

The separately authorized structured-output compatibility probe was NOT
executed during Stage 3, per contract.

## HX context

Provider-neutral Kimi and DeepSeek launchers are mandated by HX-SD-006
(design accepted; implementation pending). Nothing in this library asserts
relay readiness or operational acceptance.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
