---
schema: library-tier@1
tier: L1
library: kimi
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/technologies/kimi/README.md
  sha256: 46a9c0bd7c89965fd3fe89407de0336a184b2392cf3b92f098f763ce0cf66e51
- path: library/technologies/kimi/library.yaml
  sha256: 7e330e62b010911cbd4ba702a0d8103d36ad635dbfedab78c804914a11e5b547
- path: library/technologies/kimi/source-lock.yaml
  sha256: b9b8df9c9f4a8d5b93d2d0e87d3dfbbfd79adc52440b9c7ddba4a00fcbc436b7
---

# kimi — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

Kimi as a provider route for Claude Code, and the model identifiers that route
accepts.

## What is held here

The official Claude Code integration guide and the official model identifier
reference, both verified metadata. Also the Stage 3 acceptance record, section
7.1, at status **PARTIAL**.

## The status that matters

PARTIAL means relay readiness is **not** asserted. A task that needs Kimi to
work must verify the route, not cite this library as evidence that it does.

## Cross-library dependency

Declares a dependency on `claude-code.docs-model-config`. Model identifiers
resolve through Claude Code's own configuration documentation.

## Boundaries

Provider knowledge, not provider state. Whether a launcher exists and functions
is an observation recorded elsewhere.
