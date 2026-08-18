# evidence/hxs-cp/ — Control-Plane Host Evidence

Retained execution evidence for `hxs-cp`, the control-plane host that hosts
the HX-Ai-Platform repository.

Layout per the evidence plane contract (`../README.md`):

```
evidence/hxs-cp/<mission-id>/<attempt-id>/
```

Current content:

- `repository-foundation/` — bootstrap mission evidence: Stage 3 library
  population (packet, sidecar, erratum pair, session captures),
  Stage 3 schema-generalization amendment (verification harness, semantic
  checker, fixtures, results, hashes), and the two blocked Stage 4 attempts'
  packets and session captures. The current Stage 4 attempt's own packet,
  envelope, and session captures remain external and are referenced, not
  imported (recursive self-import is prohibited); the bootstrap attempt's
  evidence is imported in Stage 6.

No fabricated host state, no as-built claims. Independent Tessa validation
remains pending and is never claimed by an implementer.
