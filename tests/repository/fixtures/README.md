# fixtures/ — Positive and Negative Check Inputs

Every gate must fail closed on realistic defect classes, not just in theory
(HX-SD-CI-001 v2.4 S8, Part 4.2). Each negative fixture below must make its
check fail for the intended reason; the gate unit suite
(tests/repository/test_checks.py) asserts exactly that, and a vacuous pass is
a suite failure.

## Positive fixtures (must pass)

| Fixture | Check | Proves |
|---|---|---|
| `positive/receipt-valid.yaml` | canonical self-digest + catalog membership | a well-formed receipt with a reproducing canonical digest and catalogued libraries passes |
| `positive/coderabbit-compliant.yaml` | CodeRabbit config integrity | the adopted posture passes configuration-integrity analysis |

## Negative fixtures (must fail their check)

| Fixture | Check | Failure mode proven |
|---|---|---|
| `negative/receipt-empty-libraries.yaml` | catalog membership | a receipt reviewing no libraries fails |
| `negative/receipt-unknown-library.yaml` | catalog membership | a receipt naming an uncatalogued library fails (K16) |
| `negative/catalog-empty.yaml` | baseline libraries | a catalog declaring no libraries fails the mandatory baseline-library policy (K17) |
| `negative/coderabbit-autofix-enabled.yaml` | CodeRabbit config integrity | direct-branch Autofix enabled is detected and fails |
| `negative/workflow-unpinned-action.yml` | workflow controls | an action pinned to a tag instead of a full commit SHA fails (K24) |
| `negative/workflow-missing-timeout.yml` | workflow controls | a job without `timeout-minutes` fails (K25) |
| `negative/aggregate-gate-skipped-subordinate.yml` | workflow controls | an aggregate gate that does not fail on skipped subordinates fails (K21/K22) |

Fixture files are test inputs only: they are never executed by the CI
workflow, and none of them is part of the repository's governed
configuration.
