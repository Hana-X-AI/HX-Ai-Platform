---
schema: library-tier@1
tier: L1
library: deepseek
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/technologies/deepseek/README.md
  sha256: 4fe786113f796ca5297d99d51d7322f92a6fc935b6ab3d6f45411c72b53da9ab
- path: library/technologies/deepseek/library.yaml
  sha256: de1bb08d5b35d314d3a77f7eb094de34c50f76335cf8e9981b3fdc02b4deb5ec
- path: library/technologies/deepseek/source-lock.yaml
  sha256: c390bde86c123dc8e71d04a6f1009429f3ba461032f3426f17da2599a7d4adb3
---

# deepseek — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

DeepSeek as a provider route for Claude Code, and the model identifiers that
route accepts.

## What is held here

The official Claude Code integration page and the official model identifier
reference, both verified metadata.

## The distinction that matters

Documented V4 Pro and Flash mappings are recorded **separately** from observed
HX acceptance, and no observed acceptance is asserted. Documentation says what a
provider offers; it does not say what this project has seen work.

## Cross-library dependency

Declares a dependency on `claude-code.docs-model-config`.

## Governance note

ADR-0003 records DeepSeek as an implementation provider for this repository
foundation, which disqualifies it from independently validating that foundation.
That is a governance disposition, not a technical judgement.

## Boundaries

Provider knowledge, not provider state.
