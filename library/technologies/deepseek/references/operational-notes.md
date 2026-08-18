# Operational Notes — DeepSeek

Locally authored guidance. Upstream sources are cited by source ID; all are
metadata-only in this library.

## Official integration surface

- The official integration page
  (`deepseek.docs-claude-code-integration`) documents DeepSeek's Claude
  Code integration, which sets Claude Code model mapping environment
  variables. The configuration surface is documented in
  `claude-code.docs-model-config` (owning library: claude-code; citation
  declared in this manifest and in `catalog/index.yaml`).

## Documented mappings (verified in served content, 2026-08-18)

Per the served content of the integration page, verified during Stage 3
acquisition:

- The `deepseek-v4-flash` model has been updated to DeepSeek-V4-Flash-0731.
- The `deepseek-v4-pro` model has been updated to DeepSeek-V4-Pro-0813.
- The calling method remains unchanged.

## Separation of documented mappings from observed acceptance

These are documented upstream mappings. They are held SEPARATELY from
observed HX acceptance, and no observed acceptance is asserted anywhere in
this library (contract section 7). Any statement about HX relay behavior
must come from separately authorized acceptance work, never from this
record.

## Acquisition notes

- The pricing/model reference page
  (`deepseek.docs-model-identifiers`) is served as a client-rendered
  document shell to unauthenticated retrieval.
- The unauthenticated model-list endpoint probe
  (https://api.deepseek.com/models) returned HTTP 401 and was rejected and
  discarded; the full attempt is recorded in the Stage 3 report transcript.
- No authenticated retrieval was performed at any point (contract
  section 3).

## HX boundary

- HX-SD-006 mandates provider-neutral Kimi and DeepSeek launchers; design
  accepted, implementation and operational acceptance pending.
- No relay readiness, no operational acceptance, no benchmark claims are
  made in this library.
