"""Check 13 — control_registry: CI control registry completeness
(HX-SD-CI-001 v2.4 Part 4.1; K30) and the governed risk register (S13).

Every registered check must carry the full Part 4.1 field set; the
Internal/Private profile rationale must be present (D-2); the registry must
point at the risk register; every accepted risk must carry the S13.2 field
set; and the root README must expose the risk register (S13.1). Smoke-asserts
its inputs (S8.5).
"""
import os

from tests.repository.lib import common

PART_4_1_FIELDS = (
    "name", "expected_source", "expected_app", "producing_workflow",
    "producing_job", "trigger_classes", "permission_summary", "control_owner",
    "exception_reference", "last_verified", "verification_status",
    "required_in_branch_protection",
)
S13_2_FIELDS = (
    "condition", "impact", "rationale", "owner", "acceptance_date",
    "review_date", "retirement_or_reversal",
)


def check(repo):
    registry_path = os.path.join(repo, "governance", "registries", "ci-control-registry.yaml")
    risk_path = os.path.join(repo, "governance", "registries", "risk-register.yaml")
    readme_path = os.path.join(repo, "README.md")

    # Smoke-assert inputs (S8.5).
    for label, p in (("ci-control-registry.yaml", registry_path),
                     ("risk-register.yaml", risk_path),
                     ("README.md", readme_path)):
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            return [f"control_registry: required input missing or empty: {label}"]

    errors = []
    try:
        registry = common.load_yaml(registry_path)
    except (ValueError, OSError) as e:
        return [f"control_registry: registry unreadable: {e}"]
    if registry.get("schema") != "ci-control-registry@1":
        errors.append("control_registry: registry schema field is not ci-control-registry@1")

    repo_block = registry.get("repository") or {}
    for k in ("identity", "default_branch", "protected_branches", "visibility"):
        if not repo_block.get(k):
            errors.append(f"control_registry: repository block missing field {k}")

    profiles = registry.get("applicability_profiles") or {}
    selected = profiles.get("selected") or []
    for p in ("Core", "HX Infrastructure", "AI Review", "Internal/Private"):
        if p not in selected:
            errors.append(f"control_registry: applicability profile not selected: {p}")
    not_applicable = profiles.get("not_applicable") or []
    public_entry = next((e for e in not_applicable if str(e.get("profile", "")).startswith("Public")), None)
    if public_entry is None:
        errors.append("control_registry: Public / OSS NOT APPLICABLE determination missing")
    else:
        rationale = public_entry.get("rationale", "")
        obligation = public_entry.get("stage5b_obligation", "")
        if "purpose" not in rationale and "not maturity" not in rationale:
            errors.append("control_registry: Public / OSS rationale must be on purpose grounds (D-2)")
        if "stop BLOCKED" not in obligation:
            errors.append("control_registry: Public / OSS Stage 5B obligation must fail closed")

    registered = registry.get("registered_checks") or []
    if [c.get("name") for c in registered] != ["hx-repository-validation", "hx-secret-scan",
                                               "hx-test-suite", "hx-aggregate-gate"]:
        errors.append("control_registry: registered check names do not match the D-5 registry")
    for c in registered:
        name = c.get("name")
        for f in PART_4_1_FIELDS:
            if c.get(f) in (None, "", []):
                errors.append(f"control_registry: registered check {name} missing Part 4.1 field {f}")
        if c.get("expected_source") != "first-party GitHub Actions":
            errors.append(f"control_registry: {name} expected_source must be first-party")
    agg = next((c for c in registered if c.get("name") == "hx-aggregate-gate"), None)
    if agg is not None:
        if agg.get("run_condition") != "if: always()":
            errors.append("control_registry: hx-aggregate-gate run_condition must be if: always()")
        if (agg.get("expected_subordinates") or []) != ["hx-repository-validation",
                                                        "hx-secret-scan", "hx-test-suite"]:
            errors.append("control_registry: hx-aggregate-gate expected_subordinates mismatch")
        for cond in ("missing", "failed", "cancelled", "neutral", "unexpectedly skipped", "inconclusive"):
            if cond not in (agg.get("fail_conditions") or []):
                errors.append(f"control_registry: hx-aggregate-gate fail_conditions missing {cond}")

    third = registry.get("third_party_review") or {}
    if not third:
        errors.append("control_registry: third-party review adoption record missing")
    else:
        if third.get("autofix_direct_branch") != "disabled":
            errors.append("control_registry: CodeRabbit direct-branch Autofix must be disabled")
        if third.get("required_check") is not False:
            errors.append("control_registry: CodeRabbit must not be recorded as a required check")

    if registry.get("risk_register") != "governance/registries/risk-register.yaml":
        errors.append("control_registry: risk_register must point at governance/registries/risk-register.yaml")

    try:
        risks = common.load_yaml(risk_path)
    except (ValueError, OSError) as e:
        return errors + [f"control_registry: risk register unreadable: {e}"]
    if risks.get("schema") != "risk-register@1":
        errors.append("control_registry: risk register schema field is not risk-register@1")
    entries = risks.get("accepted_risks") or []
    if not entries:
        errors.append("control_registry: risk register declares no accepted risks")
    for r in entries:
        rid = r.get("id")
        for f in S13_2_FIELDS:
            if r.get(f) in (None, ""):
                errors.append(f"control_registry: accepted risk {rid} missing S13.2 field {f}")

    # S13.1: the README must expose the governed risk register.
    try:
        readme = open(readme_path, encoding="utf-8").read()
    except OSError as e:
        errors.append(f"control_registry: cannot read README: {e}")
        readme = ""
    if "risk-register" not in readme:
        errors.append("control_registry: README does not expose the governed risk register (S13.1)")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] control_registry")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] control_registry")


if __name__ == "__main__":
    main()
