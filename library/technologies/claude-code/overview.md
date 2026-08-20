---
schema: library-tier@1
tier: L1
library: claude-code
authored_utc: '2026-08-20T19:35:25Z'
authored_against: 7eecdecc8ec598858d109a6b2f9a1ef19aa555f1
authored_by: hx-meta-agent (authored, not generated)
summarises:
- path: library/technologies/claude-code/README.md
  sha256: 1e6b11f6f25399c28f7ec6ea85e95e4431d0e70ecebd09e4a25b07eb4ad51b5c
- path: library/technologies/claude-code/library.yaml
  sha256: d23f301823133dad1fb417eb81ec19a55105ba2ada90cea3b814821a292003c7
- path: library/technologies/claude-code/source-lock.yaml
  sha256: fcb0afb2633d6ad926634eb059db2aeebbaf278bea2a30473b0862ee2114e3cf
---

# claude-code — overview (L1)

<!-- L1. Enough to plan with, without reading the full sources. The full text is L2 and lives in this directory's own files and sources/. -->

## What this library is for

Operating Claude Code itself — the harness every agent here runs under.
Configuration, model selection, headless invocation, hooks, the SDK, Remote
Control limits, and CI usage.

## What is held here

Seven official documentation entries, all **metadata-only**. Anthropic's
documentation terms do not authorize local retention, so `source-lock.yaml`
records each source as verified and reachable without a local copy.

## When you need the full text

When configuring a provider route, choosing a model identifier, writing hooks,
or invoking the harness non-interactively. Model identifiers in particular must
be resolved from the live official source, never inferred.

## Boundaries

Metadata-only means the authoritative text lives upstream. A claim about Claude
Code behaviour is sourced from the live documentation at the time it is made,
and the resolution is recorded.
