# Operational Notes — Kimi

Locally authored guidance. Upstream sources are cited by source ID; all are
metadata-only in this library.

## Official integration surface

- The official guide (`kimi.docs-claude-code-kimi`) documents the Kimi
  Claude Code integration and, per contract section 7.1, recommends
  `kimi-k3[1m]` for all Claude Code model mappings.
- The integration configures the Claude Code model-configuration surface
  documented in `claude-code.docs-model-config` (owning library:
  claude-code; citation declared in this manifest and in
  `catalog/index.yaml`).

## Stage 3 acceptance record (contract section 7.1) — PARTIAL

| Path | Result | Evidence |
|---|---|---|
| Primary inference, bare `kimi-k3` | PASS | `hx-claude-kimi -p` returned expected output, exit 0, 2026-08-18 |
| `generate_session_title` auxiliary request, bare `kimi-k3` | FAIL / WARN | `[claude-code:unrecognized_model] {"model":"kimi-k3","query_source":"generate_session_title"}` |
| `kimi-k3[1m]` | ATTEMPTED — inconclusive | Same class of title-generation warning; overall request timed out. Not "untested". |
| Official guidance | Recommends `kimi-k3[1m]` for all Claude Code model mappings | platform.kimi.ai/docs/guide/claude-code-kimi |

Neither identifier is fully accepted for HX relay operation. Overall Kimi
status: PARTIAL.

## Future relay acceptance criteria (recorded for a later stage — not Stage 3 work)

These criteria were recorded per contract section 7.1 as future relay
acceptance criteria; they are NOT executed here:

- Deterministic `--name` usage, so session identity does not depend on a
  model-generated title.
- Separate capture of stdout and stderr, so auxiliary-path warnings are
  recorded without contaminating structured output.

## Prohibited here

- The structured-output compatibility probe MUST NOT be executed during
  Stage 3 (contract section 7.1). It remains a separately authorized
  action.
- No new Kimi acceptance testing is performed as part of library
  maintenance.

## HX boundary

- HX-SD-006 mandates provider-neutral Kimi and DeepSeek launchers; design
  accepted, implementation and operational acceptance pending.
- No relay readiness, no operational acceptance, no benchmark claims are
  made in this library.
