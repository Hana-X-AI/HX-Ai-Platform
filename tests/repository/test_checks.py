"""Gate unit tests (HX-SD-CI-001 v2.4 S8.5; K15, K14, K16, K17, K18, K21).

Every check module is exercised; every negative fixture must fail its check
for the intended reason (a vacuous pass is a failure of this suite); every
positive fixture must pass; the checks smoke-assert their runtime inputs; the
aggregate-gate evaluation logic embedded in ci.yml is executed directly with
mocked result sets.

Run: python3 tests/repository/test_checks.py (from the repository root;
validate.sh sets PYTHONPATH for its own runs).
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from tests.repository.lib import common
from tests.repository.checks import (
    agent_contracts, baseline_libraries, catalog_membership, coderabbit_config,
    control_registry, evidence_paths, markup, receipts, report_index, schemas,
    secrets, structure, workflows,
)

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
POS = os.path.join(FIX, "positive")
NEG = os.path.join(FIX, "negative")

PASSED = []
FAILED = []


def t(name, cond, detail=""):
    if cond:
        PASSED.append(name)
    else:
        FAILED.append((name, detail))
    return cond


def load(p):
    with open(p, encoding="utf-8") as f:
        return common.load_yaml(p)


def repo():
    return common.repo_root()


# ---------------------------------------------------------------- fixtures
def test_fixtures_present():
    ok = True
    for name in ("receipt-valid.yaml", "coderabbit-compliant.yaml"):
        ok &= t(f"positive fixture present: {name}",
                os.path.isfile(os.path.join(POS, name)))
    for name in ("receipt-empty-libraries.yaml", "receipt-unknown-library.yaml",
                 "catalog-empty.yaml", "coderabbit-autofix-enabled.yaml",
                 "workflow-unpinned-action.yml", "workflow-missing-timeout.yml",
                 "aggregate-gate-skipped-subordinate.yml"):
        ok &= t(f"negative fixture present: {name}",
                os.path.isfile(os.path.join(NEG, name)))
    return ok


def test_receipt_fixtures():
    ok = True
    catalog = load(os.path.join(repo(), "library", "catalog", "index.yaml"))

    valid = load(os.path.join(POS, "receipt-valid.yaml"))
    computed = common.receipt_canonical_digest(valid)
    ok &= t("positive receipt fixture: canonical digest self-consistent",
            computed == valid.get("receipt_sha256"),
            f"{computed} vs {valid.get('receipt_sha256')}")
    ok &= t("positive receipt fixture: catalog membership passes",
            catalog_membership.check_membership(valid, catalog) == [])

    empty = load(os.path.join(NEG, "receipt-empty-libraries.yaml"))
    errs = catalog_membership.check_membership(empty, catalog)
    ok &= t("negative receipt-empty-libraries: membership fails",
            any("empty" in e for e in errs), str(errs))

    unknown = load(os.path.join(NEG, "receipt-unknown-library.yaml"))
    errs = catalog_membership.check_membership(unknown, catalog)
    ok &= t("negative receipt-unknown-library: uncatalogued library rejected (K16)",
            any("not in catalog" in e for e in errs), str(errs))
    return ok


def test_catalog_fixture():
    doc = load(os.path.join(NEG, "catalog-empty.yaml"))
    errs = baseline_libraries.check_library_set(repo(), doc)
    return t("negative catalog-empty: baseline-library policy fails on empty catalog (K17)",
             any("declares no libraries" in e for e in errs), str(errs))


def test_coderabbit_fixtures():
    ok = True
    ok &= t("positive coderabbit-compliant: passes config-integrity analysis",
            coderabbit_config.analyze_coderabbit(os.path.join(POS, "coderabbit-compliant.yaml")) == [])
    errs = coderabbit_config.analyze_coderabbit(os.path.join(NEG, "coderabbit-autofix-enabled.yaml"))
    ok &= t("negative coderabbit-autofix-enabled: autofix detected",
            any("autofix" in e for e in errs), str(errs))
    return ok


def test_workflow_fixtures():
    ok = True
    errs = workflows.analyze_workflow(os.path.join(NEG, "workflow-unpinned-action.yml"))
    ok &= t("negative workflow-unpinned-action: SHA pinning enforced (K24)",
            any("full commit SHA" in e for e in errs), str(errs))
    errs = workflows.analyze_workflow(os.path.join(NEG, "workflow-missing-timeout.yml"))
    ok &= t("negative workflow-missing-timeout: timeout-minutes enforced (K25)",
            any("timeout-minutes" in e for e in errs), str(errs))
    errs = workflows.analyze_workflow(os.path.join(NEG, "aggregate-gate-skipped-subordinate.yml"))
    ok &= t("negative aggregate-gate-skipped-subordinate: aggregate must fail on skipped (K21/K22)",
            any("non-success" in e or "missing" in e for e in errs), str(errs))
    return ok


# --------------------------------------------------- aggregate gate behavior
def test_aggregate_gate_logic():
    """Execute the aggregate-gate evaluation embedded in ci.yml with mocked
    needs result sets (K20, K21 behavior evidence)."""
    ok = True
    wf_path = os.path.join(repo(), ".github", "workflows", "ci.yml")
    doc = load(wf_path)
    if True in doc:
        doc = dict(doc)
        doc.pop(True)
    agg = doc.get("jobs", {}).get("aggregate_gate", {})
    run_text = next((str(s.get("run") or "") for s in agg.get("steps", []) if s.get("run")), "")
    if not run_text:
        return t("aggregate gate script extractable", False, "no run text found")
    # The script is everything after the heredoc marker.
    marker = run_text.find("python3 - <<'PY'")
    script = run_text[marker + len("python3 - <<'PY'"):].rstrip().rstrip("PY").rstrip()

    def run(results):
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
            f.write(script)
            tmp = f.name
        env = dict(os.environ)
        env["RESULTS"] = json.dumps(results)
        p = subprocess.run([sys.executable, tmp], capture_output=True, text=True, env=env)
        os.unlink(tmp)
        return p

    all_ok = {"repository_validation": {"result": "success"},
              "secret_scan": {"result": "success"},
              "test_suite": {"result": "success"}}
    p = run(all_ok)
    ok &= t("aggregate gate: complete success set passes", p.returncode == 0, p.stdout + p.stderr)

    for bad_result in ("failure", "cancelled", "skipped", "neutral"):
        bad = dict(all_ok)
        bad["secret_scan"] = {"result": bad_result}
        p = run(bad)
        ok &= t(f"aggregate gate: subordinate {bad_result} fails the gate",
                p.returncode != 0 and "hx-aggregate-gate: FAIL" in p.stdout,
                f"exit={p.returncode} out={p.stdout}")

    missing = dict(all_ok)
    del missing["test_suite"]
    p = run(missing)
    ok &= t("aggregate gate: missing subordinate fails the gate",
            p.returncode != 0 and "missing" in p.stdout, f"exit={p.returncode} out={p.stdout}")
    return ok


# --------------------------------------------------------- retained receipts
def test_retained_receipts():
    """K18: receipt digests verified against each attempt's own baseline; the
    Stage 3 receipt must yield zero false failures."""
    ok = True
    s3 = os.path.join(repo(), "governance", "reports", "agent-runs", "hx-bootstrap-implementer",
                      "20260818T101138Z-stage3-library-population", "library-read-receipt.yaml")
    errs = receipts.check_receipt(repo(), s3)
    ok &= t("Stage 3 receipt: zero false failures under baseline-relative verification (K18)",
            errs == [], str(errs))
    sg = os.path.join(repo(), "governance", "reports", "agent-runs", "hx-bootstrap-implementer",
                      "20260818T124500Z-stage3-schema-generalization", "library-read-receipt.yaml")
    errs = receipts.check_receipt(repo(), sg)
    ok &= t("schema-generalization receipt: supersession reconciliation works",
            errs == [], str(errs))
    s4 = os.path.join(repo(), "governance", "reports", "agent-runs", "hx-bootstrap-implementer",
                      "20260818T171623Z-stage4-reporting-evidence-templates", "library-read-receipt.yaml")
    errs = receipts.check_receipt(repo(), s4)
    ok &= t("Stage 4 receipt: zero false failures under baseline-relative verification",
            errs == [], str(errs))
    return ok


def test_canonical_digest_vector():
    s4 = os.path.join(repo(), "governance", "reports", "agent-runs", "hx-bootstrap-implementer",
                      "20260818T171623Z-stage4-reporting-evidence-templates", "library-read-receipt.yaml")
    doc = load(s4)
    return t("canonical digest reproduces the retained Stage 4 digest (erratum 2.1.2)",
             common.receipt_canonical_digest(doc)
             == "76c2854e84debdd986f087e4608e7699ebe07c6bca74f90eb553a2ba619842c9")


# ------------------------------------------------------- smoke-assert inputs
def test_smoke_assertions():
    """Every check fails closed on missing inputs instead of silently passing."""
    ok = True
    ok &= t("structure smoke-assert: bogus repo fails closed",
            len(structure.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("receipts smoke-assert: bogus repo fails closed",
            len(receipts.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("catalog_membership smoke-assert: bogus repo fails closed",
            len(catalog_membership.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("baseline_libraries smoke-assert: bogus repo fails closed",
            len(baseline_libraries.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("report_index smoke-assert: bogus repo fails closed",
            len(report_index.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("evidence_paths smoke-assert: bogus repo fails closed",
            len(evidence_paths.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("coderabbit_config smoke-assert: bogus repo fails closed",
            len(coderabbit_config.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("markup smoke-assert: bogus repo fails closed",
            len(markup.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("workflows smoke-assert: bogus repo fails closed",
            len(workflows.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("secrets smoke-assert: bogus repo fails closed",
            len(secrets.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("control_registry smoke-assert: bogus repo fails closed",
            len(control_registry.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("agent_contracts smoke-assert: bogus repo fails closed",
            len(agent_contracts.check("/nonexistent-bogus-repo")) > 0)
    ok &= t("schemas smoke-assert: bogus repo fails closed",
            len(schemas.check("/nonexistent-bogus-repo")) > 0)
    return ok


def main():
    test_fixtures_present()
    test_receipt_fixtures()
    test_catalog_fixture()
    test_coderabbit_fixtures()
    test_workflow_fixtures()
    test_aggregate_gate_logic()
    test_retained_receipts()
    test_canonical_digest_vector()
    test_smoke_assertions()

    print(f"test_checks: {len(PASSED)} passed, {len(FAILED)} failed")
    for name, detail in FAILED:
        print(f"  [FAIL] {name}\n         {detail}")
    if FAILED:
        print("test_checks: FAIL")
        raise SystemExit(1)
    print("test_checks: PASS")
    raise SystemExit(0)


if __name__ == "__main__":
    main()
