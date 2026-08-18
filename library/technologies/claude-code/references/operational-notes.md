# Operational Notes — Claude Code

Locally authored guidance. Upstream sources are cited by source ID; all are
metadata-only in this library.

## Which official page answers what

- Settings (settings.json, environment variables):
  `claude-code.docs-settings`.
- Model configuration and model mapping environment variables:
  `claude-code.docs-model-config`.
- Headless and programmatic execution (`-p`/`--print`, programmatic
  invocation): `claude-code.docs-headless`.
- Hooks lifecycle: `claude-code.docs-hooks`.
- Agent SDK: `claude-code.docs-agent-sdk`.
- Remote Control, including its documented limitations:
  `claude-code.docs-remote-control`.
- GitHub Actions integration: `claude-code.docs-github-actions`.

## Relay integration context

- The Kimi and DeepSeek official integrations configure Claude Code model
  mappings by setting the Claude Code model-configuration environment
  surface documented in `claude-code.docs-model-config`. Both libraries
  declare this citation (catalog/index.yaml).
- HX relay acceptance for those providers is governed by their own
  libraries and by the separately authorized structured-output probe; this
  library records the configuration surface only and asserts no acceptance.

## Practice

- When configuring Claude Code behavior in HX tooling, cite the specific
  page above rather than restating its content; the pages are rolling
  documentation and may change upstream.
- The GitHub README alone is insufficient per the Stage 3 contract; the
  seven entries in `../source-lock.yaml` are the required metadata
  minimum.
- Do not copy Anthropic documentation content into HX records; link and
  cite instead (metadata-only retention boundary).

## HX boundary

No provider acceptance, no relay state, no operational claims.
