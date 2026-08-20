# tests/ — Deterministic Repository Validation (Stage 5)

The first-party CI/CD implementation plane (HX-SD-CI-001 v2.4 Part 3.2). This
plane contains the deterministic validator and its thirteen checks, the gate
unit tests, the positive and negative fixtures that prove each check fails
closed, and the acceptance-gate checker.

Three surfaces, and they are not interchangeable:

| Surface | What it is | Independent of the task? |
|---|---|---|
| `validate.sh` — 13 checks | repository invariants, authored separately, CI-enforced | **yes** |
| `test_checks.py` — the unit suite | proves each check fails closed on a known-bad input | **yes** |
| `gate-check.py` — acceptance gates | runs the CHECK commands a task declared in its plan | **no** — the implementer specifies them |

The third looks like the first two and is not. `validate.sh` says something
about the repository; a gate ledger says only that an implementer's own stated
check ran and matched. Never report a gate count as though it were validation.

## Entry point

```bash
bash tests/repository/validate.sh          # the thirteen checks
python3 tests/repository/test_checks.py    # the unit suite
```

Acceptance gates for a specific task are run separately, against the ledger that
task's plan declared:

```bash
python3 tests/repository/gate-check.py <path to GATES.md>
```

The working ledger lives in the external state plane under
`~/.local/state/hx-ai-platform/gates/<attempt-id>/`, never in the attempt
directory — an attempt directory is immutable, and the checker rewrites the
ledger on every run. `hx-verify` freezes a copy into the attempt directory at
the end and pins its digest in the manifest.

On success the final line is exactly:

```
HX-Ai-Platform repository validation: PASS
```

and the exit code is 0. Any failing check prints its errors and the exit
code is non-zero. No check is ever silently skipped: each check smoke-asserts
its runtime inputs first and fails closed if they are absent, empty, or
unparseable (HX-SD-CI-001 v2.4 S8.5).

## The thirteen checks

`tests/repository/checks/`:

| Module | Governed concern |
|---|---|
| `structure.py` | Authoritative-tree conformance: every path in the specification tree exists; prohibited top-level names absent |
| `schemas.py` | Schema/syntax conformance of governed library manifests, source locks, the catalog, and registry JSON |
| `agent_contracts.py` | Five permanent agent contracts: mandated frontmatter, Library Read Gate, Report-Out Contract, BLOCKED behavior |
| `receipts.py` | Library Read Receipt shape, canonical self-digest, and baseline-relative digest verification (receipts verified against each attempt's own baseline commit, reconciled through `schema-supersession.yaml`) |
| `catalog_membership.py` | Semantic catalog membership: every receipt's `reviewed_libraries` names only catalogued libraries |
| `baseline_libraries.py` | The mandatory baseline-library set as repository policy (all eight catalog libraries populated) |
| `report_index.py` | Report index contract: attempt directories, index registration, no invented entries |
| `evidence_paths.py` | Evidence path shape: `evidence/<host>/<mission-id>/<attempt-id>/` |
| `coderabbit_config.py` | CodeRabbit configuration integrity: adopted posture, autofix and `request_changes_workflow` disabled, CODEOWNERS protection (S4.3.4) |
| `markup.py` | Markdown/YAML/JSON syntax validity of all governed files; no placeholders |
| `workflows.py` | CI workflow controls: four registered job names, aggregate-gate semantics, permissions, timeouts, concurrency, SHA-pinned actions, runner policy |
| `secrets.py` | First-party secret scan (S2.4) |
| `control_registry.py` | CI control registry completeness (Part 4.1 field set) and risk-register presence (S13) |

## Fixtures

`tests/repository/fixtures/`:

- `positive/` — inputs that must pass their checks.
- `negative/` — inputs that must fail their checks; every negative fixture
  proves a specific gate fails closed (S8, Part 4.2). A vacuous pass is a
  failure of the unit suite.

Each fixture is consumed by `tests/repository/test_checks.py`, the gate unit
tests (S8.5).

## Registered checks and CI wiring

The first-party check registry (governance/registries/ci-control-registry.yaml)
registers exactly four check names: `hx-repository-validation`,
`hx-secret-scan`, `hx-test-suite`, and `hx-aggregate-gate`. Only
`hx-aggregate-gate` is proposed as required. The producing workflow is
`.github/workflows/ci.yml`. Remote enforcement is Stage 5B work and is NOT
VERIFIED until then.

Implementer verification is not independent validation (HX-SD-005, ADR-0003).
