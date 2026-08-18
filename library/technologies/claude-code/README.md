# claude-code — Governed Library

Claude Code knowledge for HX: the seven official documentation entries
required by the Stage 3 contract (settings, model configuration,
headless/programmatic execution, hooks, Agent SDK, Remote Control
limitations, GitHub Actions). All are verified official and reachable;
Anthropic documentation terms do not authorize local retention, so all
seven are metadata-only.

## Contents

- `library.yaml` — machine-checkable library manifest.
- `source-lock.yaml` — disposition of the seven acquisition candidates.
- `references/operational-notes.md` — locally authored operational guidance.
- `sources/README.md` — retention boundary (no retained artifacts).

## Governed sources

| Source ID | What it is |
|---|---|
| claude-code.docs-settings | Official settings reference |
| claude-code.docs-model-config | Official model configuration reference |
| claude-code.docs-headless | Official headless / programmatic execution reference |
| claude-code.docs-hooks | Official hooks reference |
| claude-code.docs-agent-sdk | Official Agent SDK documentation |
| claude-code.docs-remote-control | Official Remote Control documentation (incl. limitations) |
| claude-code.docs-github-actions | Official GitHub Actions integration documentation |

All seven resolved at code.claude.com/docs during acquisition (2026-08-18).

## Cross-library citations

The kimi and deepseek libraries cite `claude-code.docs-model-config`
(declared in `catalog/index.yaml` and in both citing library manifests):
their official Claude Code integrations configure Claude Code model
mappings, and this reference is the authoritative surface description.

## HX context

The Kimi and DeepSeek Claude Code integrations are governed by their own
libraries (kimi, deepseek). Nothing in this library asserts relay
acceptance, provider behavior, or operational state.

Governance: FOUNDATION-0001 (R10/AC-03); HX-SD-001 through HX-SD-006;
Stage 3 execution contract revision 2.1.1; operational baseline
0d5cbcfa736d9a44158e28c4e7dd62967b987973.
