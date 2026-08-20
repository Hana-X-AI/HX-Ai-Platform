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
    control_registry, evidence_paths, gates, library_tiers, markup, receipts,
    report_index, schemas,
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


# ------------------------------------------------------- acceptance gates
GATE_PROVENANCE = ("Authored-UTC: 2026-08-20T00:00:00Z\n"
                   "Authored-Against: 0000000000000000000000000000000000000000\n\n")


def _gate_check(body, tmpdir, provenance=True):
    """Run gate-check.py over a gates file and return (exit_code, output).

    A provenance header is prepended unless a case is specifically testing its
    absence: gate-check.py refuses a ledger that does not declare when it was
    written and against which commit.
    """
    import importlib.util
    gp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gate-check.py")
    f = os.path.join(tmpdir, "GATES.md")
    with open(f, "w", encoding="utf-8") as fh:
        fh.write((GATE_PROVENANCE if provenance else "") + body)
    r = subprocess.run([sys.executable, gp, f, "--cwd", tmpdir],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def test_gate_check():
    """K22: the acceptance-gate checker must fail closed.

    Every case here is a defect that was observed in real use, not a
    hypothetical. A checker that passes these is not proven correct; a checker
    that fails any of them manufactures evidence, which is worse than having no
    checker at all.
    """
    ok = True
    with tempfile.TemporaryDirectory() as d:

        # A ledger that does not say when it was written, or against what, is
        # refused. Independent validation found the ordering claim was
        # unfalsifiable from the record; this is the mechanism that answers it.
        code, out = _gate_check(
            "- [ ] G1: a gate in a ledger with no provenance\n"
            "  CHECK: true\n"
            "  EXPECT: \n"
            "  EVIDENCE: pending\n", d, provenance=False)
        ok &= t("gate-check: a ledger with no provenance header is refused",
                code == 2 and "Authored-UTC" in out, out[-300:])

        # A gate whose command exits non-zero must not pass, even when EXPECT
        # matches. Observed: `EXPECT: 1` matched the "1" in `File "<string>",
        # line 1` of a traceback, and the gate reported MET.
        code, out = _gate_check(
            "- [ ] G1: a crashing command must not pass\n"
            "  CHECK: python3 -c \"syntax error here\"\n"
            "  EXPECT: 1\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: a crashing command cannot pass its gate",
                code == 1 and "UNMET" in out, out[-300:])

        # An empty EXPECT must not match everything. Observed: `"" in output`
        # is always true, so a gate with no expectation passed on `true`.
        code, out = _gate_check(
            "- [ ] G1: an empty EXPECT must not match everything\n"
            "  CHECK: echo irrelevant; exit 1\n"
            "  EXPECT:\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: an empty EXPECT falls back to exit code, not match-all",
                code == 1 and "UNMET" in out, out[-300:])

        # ...and when it does pass on exit code alone, it must be called weak.
        code, out = _gate_check(
            "- [ ] G1: no expectation stated\n"
            "  CHECK: true\n"
            "  EXPECT:\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: a gate with no EXPECT is reported as WEAK",
                "WEAK" in out, out[-300:])

        # An unparseable gate id must be a hard error, never a skip. Observed:
        # a skipped gate's CHECK and EXPECT bound to the gate ABOVE it, so a
        # neighbouring gate reported another command's output as its evidence.
        code, out = _gate_check(
            "- [ ] G1: first\n"
            "  CHECK: echo first\n"
            "  EXPECT: first\n"
            "  EVIDENCE: pending\n"
            "- [ ] : an id that cannot be parsed\n"
            "  CHECK: echo second\n"
            "  EXPECT: second\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: an unparseable gate id is refused, not skipped",
                code == 2 and "unreadable" in out, out[-300:])

        # A ticked box whose evidence still reads pending is UNMET. This is the
        # rule the whole mechanism exists to enforce.
        code, out = _gate_check(
            "- [x] G1: a manual gate ticked without evidence\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: ticked-with-pending-evidence counts as unmet",
                code == 1 and "UNMET" in out, out[-300:])

        # An honestly abandoned gate resolves without passing.
        code, out = _gate_check(
            "- [ ] G1: cannot be done\n"
            "  CHECK: false\n"
            "  EXPECT: never\n"
            "  EVIDENCE: pending\n"
            "\nABANDON: G1 out of scope for this attempt\n", d)
        ok &= t("gate-check: an abandoned gate resolves without passing",
                code == 0 and "ABANDON" in out, out[-300:])

        # A gate that genuinely passes must record the deciding line, not a log.
        code, out = _gate_check(
            "- [ ] G1: a real gate passes and records its deciding line\n"
            "  CHECK: echo noise; echo DECIDING-LINE-OK; echo more noise\n"
            "  EXPECT: DECIDING-LINE-OK\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: a passing gate records the deciding line as evidence",
                code == 0 and "DECIDING-LINE-OK" in out and "more noise" not in out.split("MET")[-1][:200],
                out[-300:])

        # ALLOW-NONZERO is a marker, not text to match. Observed: it was left
        # in the expectation, so the gate searched the output for the marker
        # itself and could never pass.
        code, out = _gate_check(
            "- [ ] G1: a deliberately failing command may pass when declared\n"
            "  CHECK: echo MARKER-OK; exit 3\n"
            "  EXPECT: ALLOW-NONZERO MARKER-OK\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: ALLOW-NONZERO is stripped before matching",
                code == 0 and "MET" in out, out[-300:])

        # A failed check must never leave a tick standing over it.
        f = os.path.join(d, "GATES.md")
        _gate_check("- [x] G1: pre-ticked but the check fails\n"
                    "  CHECK: false\n"
                    "  EXPECT: never\n"
                    "  EVIDENCE: stale evidence from a previous run\n", d)
        after = open(f, encoding="utf-8").read()
        ok &= t("gate-check: a failing check un-ticks its box and resets evidence",
                "- [ ] G1" in after and "EVIDENCE: pending" in after, after[:200])

        # ---- found by independent validation, 2026-08-20 (T-02..T-08) ----
        # Each of these passed the checker until Tessa attacked it. The four
        # defects the implementer found itself were all in forms it had thought
        # to test; these are the forms it had not.

        # T-02: the gate-like guard was anchored at column zero, so an indented
        # gate evaded it, was skipped in silence, and bound its CHECK to the gate
        # above — verbatim the failure the guard's own comment claims to refuse.
        code, out = _gate_check(
            "- [ ] J1: the secret scan finds no committed keys\n"
            "  CHECK: echo 'SECRETS FOUND: 4 keys committed'\n"
            "  EXPECT: SECRETS FOUND\n"
            "  EVIDENCE: pending\n"
            "\n"
            "  - [ ] J2: indented, and invisible to a column-anchored guard\n"
            "    CHECK: echo 'all clear'\n"
            "    EXPECT: all clear\n"
            "    EVIDENCE: pending\n", d)
        ok &= t("gate-check: an INDENTED gate line is refused, not swallowed",
                code == 2 and "unreadable" in out, out[-300:])

        # T-03: an empty EXPECT was guarded; an empty REGEX was not. `//`,
        # `/.*/` and `/^/` each match every possible output.
        for pat in ("//", "/.*/", "/^/"):
            code, out = _gate_check(
                "- [ ] A1: the validator prints PASS\n"
                "  CHECK: echo 'validation: FAIL'\n"
                f"  EXPECT: {pat}\n"
                "  EVIDENCE: pending\n", d)
            ok &= t(f"gate-check: an expectation that cannot fail is refused ({pat})",
                    code == 1 and "REFUSED" in out, out[-300:])

        # T-04: last-wins on a repeated field let a gate read as running the
        # validator and actually run echo.
        code, out = _gate_check(
            "- [ ] B1: runs the real validator\n"
            "  CHECK: bash tests/repository/validate.sh\n"
            "  CHECK: echo tricked\n"
            "  EXPECT: tricked\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: a repeated CHECK is refused, not silently overridden",
                code == 2 and "more than once" in out, out[-300:])

        # T-05: a field outside any gate was dropped without a word, which makes
        # its gate look manual and pass on hand-typed evidence alone.
        code, out = _gate_check(
            "- [ ] C1: a gate whose CHECK is not indented\n"
            "CHECK: echo orphan\n"
            "  EXPECT: orphan\n"
            "  EVIDENCE: pending\n", d)
        ok &= t("gate-check: an UNINDENTED field is refused, not dropped",
                code == 2 and "not indented" in out, out[-300:])

        # T-07: abandoning was self-issued and unbounded; any string sufficed.
        code, out = _gate_check(
            "- [ ] C1: surrendered with a shrug\n"
            "  CHECK: false\n"
            "  EXPECT: never\n"
            "  EVIDENCE: pending\n"
            "\nABANDON: C1 meh\n", d)
        ok &= t("gate-check: ABANDON without a real reason is refused",
                code == 2 and "no real reason" in out, out[-300:])

        # T-08: a ledger of hand-asserted gates reported full marks and said
        # nothing about having run no commands at all.
        code, out = _gate_check(
            "- [x] D1: everything is fine\n"
            "  EVIDENCE: I checked it myself\n"
            "- [x] D2: no defects remain\n"
            "  EVIDENCE: looks good\n", d)
        ok &= t("gate-check: an all-manual ledger is called out, not credited",
                "not one gate" in out, out[-300:])

    return ok



# -------------------------------------------------------- the gates check
def test_gates_check():
    """K23: a frozen gate ledger must be complete and provenanced.

    Both properties answer findings that independent validation raised and that
    no artefact in this repository could previously answer: nothing enforced the
    gate mechanism, and nothing recorded when a ledger was authored.
    """
    ok = True
    with tempfile.TemporaryDirectory() as d:
        runs = os.path.join(d, "governance", "reports", "agent-runs", "a", "att")
        os.makedirs(runs)
        led = os.path.join(runs, "GATES.md")
        rel = "governance/reports/agent-runs/a/att/GATES.md"

        def write(body):
            with open(led, "w", encoding="utf-8") as fh:
                fh.write(body)

        HEAD = "Authored-UTC: 2026-08-20T17:30:00Z\nAuthored-Against: d05cd4ef\n\n"

        write("- [ ] G1: unmet and not abandoned\n  EVIDENCE: pending\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: a ledger with no provenance fails",
                any("Authored-UTC" in e for e in errs), str(errs))

        write(HEAD + "- [ ] G1: unmet and not abandoned\n  EVIDENCE: pending\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: an unmet gate in a frozen ledger fails",
                any("unmet and not abandoned" in e for e in errs), str(errs))

        write(HEAD + "- [x] G1: ticked over pending\n  EVIDENCE: pending\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: a tick over pending evidence fails",
                any("pending evidence" in e for e in errs), str(errs))

        write(HEAD + "- [ ] G1: surrendered\n  EVIDENCE: pending\n\nABANDON: G1 meh\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: an abandon without a real reason fails",
                any("no real reason" in e for e in errs), str(errs))

        write(HEAD + "- [x] G1: met\n  EVIDENCE: it ran and printed OK\n"
                     "\nABANDON: G9 this gate id was never declared anywhere\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: abandoning a gate that does not exist fails",
                any("which no gate declares" in e for e in errs), str(errs))

        write(HEAD + "- [x] G1: met\n  EVIDENCE: it ran and printed OK\n"
                     "- [ ] G2: surrendered\n  EVIDENCE: pending\n"
                     "\nABANDON: G2 deferred to its own bounded work package\n")
        errs = gates.check_ledger(rel, led, d)
        ok &= t("gates: a complete, provenanced ledger passes",
                errs == [], str(errs))
    return ok



# --------------------------------------------------------- library tiers
def test_library_tiers():
    """K24: a tier must be pinned to what it summarises, and drift must fail.

    The whole value of an abstract is that a reader trusts it instead of opening
    the source. That makes a stale abstract worse than no abstract, so drift is
    a hard failure here rather than a warning.
    """
    ok = True
    with tempfile.TemporaryDirectory() as d:
        libdir = os.path.join(d, "library", "technologies", "demo")
        os.makedirs(libdir)
        src = os.path.join(libdir, "README.md")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write("# demo\n\noriginal content\n")
        real = common.sha256_file(src)

        def write_tier(name, tier, digest, body="a summary"):
            with open(os.path.join(libdir, name), "w", encoding="utf-8") as fh:
                fh.write("---\n"
                         "schema: library-tier@1\n"
                         f"tier: {tier}\n"
                         "library: demo\n"
                         "authored_utc: '2026-08-20T00:00:00Z'\n"
                         "authored_against: '0000000'\n"
                         "summarises:\n"
                         "- path: library/technologies/demo/README.md\n"
                         f"  sha256: {digest}\n"
                         f"---\n\n{body}\n")

        write_tier("abstract.md", "L0", real)
        write_tier("overview.md", "L1", real)
        errs = library_tiers.check_tier(d, "library/technologies/demo/abstract.md",
                                        "L0", "demo", 700)
        ok &= t("library_tiers: a current, pinned tier passes", errs == [], str(errs))

        # The case the whole check exists for.
        with open(src, "a", encoding="utf-8") as fh:
            fh.write("a line added after the tier was written\n")
        errs = library_tiers.check_tier(d, "library/technologies/demo/abstract.md",
                                        "L0", "demo", 700)
        ok &= t("library_tiers: a tier whose source changed is STALE",
                any("STALE" in e for e in errs), str(errs))

        # A tier pinned to nothing cannot be shown to be current.
        write_tier("abstract.md", "L0", real)
        with open(os.path.join(libdir, "abstract.md"), "w", encoding="utf-8") as fh:
            fh.write("---\nschema: library-tier@1\ntier: L0\nlibrary: demo\n"
                     "authored_utc: 'x'\nauthored_against: 'y'\nsummarises: []\n"
                     "---\n\nunpinned\n")
        errs = library_tiers.check_tier(d, "library/technologies/demo/abstract.md",
                                        "L0", "demo", 700)
        ok &= t("library_tiers: a tier that summarises nothing fails",
                any("summarises nothing" in e for e in errs), str(errs))

        # A tier that is not cheaper than its source has no purpose.
        write_tier("abstract.md", "L0", common.sha256_file(src), body="x" * 900)
        errs = library_tiers.check_tier(d, "library/technologies/demo/abstract.md",
                                        "L0", "demo", 700)
        ok &= t("library_tiers: a tier over its character budget fails",
                any("budget" in e for e in errs), str(errs))

        # A missing tier is a missing tier.
        os.remove(os.path.join(libdir, "abstract.md"))
        errs = library_tiers.check_tier(d, "library/technologies/demo/abstract.md",
                                        "L0", "demo", 700)
        ok &= t("library_tiers: a missing tier fails",
                any("has no abstract.md" in e for e in errs), str(errs))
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
    test_gate_check()
    test_gates_check()
    test_library_tiers()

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
