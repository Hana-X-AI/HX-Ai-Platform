"""Check 11 — workflows: CI workflow controls (HX-SD-CI-001 v2.4 S1, S3, S5,
S12; contract 1.1.0; K19-K26).

Static verification of .github/workflows/ci.yml:

  - the four registered job identifiers and check names appear exactly as
    registered in the CI control registry (D-5);
  - the aggregate gate runs `if: always()`, consumes the complete expected
    subordinate set through `needs`, and fails on missing or any non-success
    result — with no applicability condition authorizing skips and no
    unconditional-success fallback;
  - workflow-level `permissions: contents: read`;
  - `timeout-minutes` on every job;
  - concurrency with `cancel-in-progress`;
  - every action pinned to a full 40-hex commit SHA;
  - GitHub-hosted runners only — no self-hosted runner and no HXS host or
    hxs-cp referenced as a runner (S5.3).

PyYAML parses the `on:` key as boolean True under YAML 1.1; the analyzer
normalizes that key back to "on". Negative fixtures:
workflow-unpinned-action.yml, workflow-missing-timeout.yml,
aggregate-gate-skipped-subordinate.yml.
"""
import os
import re

from tests.repository.lib import common

REGISTERED_JOB_IDS = ("repository_validation", "secret_scan", "test_suite", "aggregate_gate")
SUBORDINATES = ("repository_validation", "secret_scan", "test_suite")
CHECK_NAMES = {
    "repository_validation": "hx-repository-validation",
    "secret_scan": "hx-secret-scan",
    "test_suite": "hx-test-suite",
    "aggregate_gate": "hx-aggregate-gate",
}
SHA_USES_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")


def analyze_workflow(path):
    """Return error strings for one workflow file (no registry required)."""
    errors = []
    try:
        doc = common.load_yaml(path)
    except (ValueError, OSError) as e:
        return [f"workflows: unreadable: {e}"]
    if doc is None or not isinstance(doc, dict):
        return ["workflows: workflow does not parse to a mapping"]

    # PyYAML 1.1 parses the trigger key `on:` as boolean True.
    if True in doc:
        doc = dict(doc)
        doc["on"] = doc.pop(True)

    triggers = doc.get("on")
    if not isinstance(triggers, dict):
        errors.append("workflows: on: trigger mapping missing")
    else:
        if "pull_request" not in triggers:
            errors.append("workflows: on: pull_request trigger missing")
        push = triggers.get("push")
        if not isinstance(push, dict) or "main" not in (push.get("branches") or []):
            errors.append("workflows: on: push trigger must target the default branch main")

    perm = doc.get("permissions") or {}
    if perm.get("contents") != "read":
        errors.append("workflows: permissions.contents must be read")

    conc = doc.get("concurrency") or {}
    if conc.get("cancel-in-progress") is not True:
        errors.append("workflows: concurrency.cancel-in-progress must be true")

    jobs = doc.get("jobs") or {}
    if not jobs:
        errors.append("workflows: no jobs declared")
    for job_id, job in jobs.items():
        if not job.get("timeout-minutes") or not isinstance(job.get("timeout-minutes"), int):
            errors.append(f"workflows: job {job_id} missing integer timeout-minutes")
        runs_on = job.get("runs-on")
        if runs_on is None:
            errors.append(f"workflows: job {job_id} missing runs-on")
        else:
            if "self-hosted" in str(runs_on):
                errors.append(f"workflows: job {job_id} uses a self-hosted runner")
            if re.search(r"hxs", str(runs_on), re.I):
                errors.append(f"workflows: job {job_id} references an HXS host as a runner (S5.3)")
        for step in job.get("steps") or []:
            uses = step.get("uses", "")
            if uses and not SHA_USES_RE.match(uses):
                errors.append(f"workflows: job {job_id} action not pinned to a full commit SHA: {uses}")

    agg = jobs.get("aggregate_gate")
    if agg is None:
        errors.append("workflows: aggregate_gate job missing")
    else:
        if agg.get("if") != "always()":
            errors.append("workflows: aggregate_gate must run with if: always()")
        if agg.get("continue-on-error"):
            errors.append("workflows: aggregate_gate must not use continue-on-error")
        needs = agg.get("needs") or []
        if set(needs) != set(SUBORDINATES):
            errors.append(f"workflows: aggregate_gate needs must name exactly the expected "
                          f"subordinate set {sorted(SUBORDINATES)}; got {sorted(needs)}")
        script = "\n".join(
            str(s.get("run") or "") for s in agg.get("steps") or [])
        if '!= "success"' not in script:
            errors.append("workflows: aggregate_gate must fail on any non-success subordinate result")
        if not re.search(r"\bmissing\b", script):
            errors.append("workflows: aggregate_gate must fail on a missing subordinate result")

    return errors


def check(repo):
    workflow_path = os.path.join(repo, ".github", "workflows", "ci.yml")
    registry_path = os.path.join(repo, "governance", "registries", "ci-control-registry.yaml")

    # Smoke-assert inputs (S8.5).
    for label, p in ((".github/workflows/ci.yml", workflow_path),
                     ("governance/registries/ci-control-registry.yaml", registry_path)):
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            return [f"workflows: required input missing or empty: {label}"]

    errors = analyze_workflow(workflow_path)
    try:
        registry = common.load_yaml(registry_path)
    except (ValueError, OSError) as e:
        return errors + [f"workflows: registry unreadable: {e}"]

    registered = registry.get("registered_checks") or []
    names = [c.get("name") for c in registered]
    if names != [CHECK_NAMES[k] for k in REGISTERED_JOB_IDS]:
        errors.append(f"workflows: registered check names do not match the D-5 registry: {names}")
    only_required = [c.get("name") for c in registered if c.get("required_in_branch_protection")]
    if only_required != ["hx-aggregate-gate"]:
        errors.append(f"workflows: only hx-aggregate-gate may be proposed as required; got {only_required}")

    try:
        doc = common.load_yaml(workflow_path)
    except (ValueError, OSError):
        return errors
    if True in doc:
        doc = dict(doc)
    jobs = doc.get("jobs") or {}
    if set(jobs) != set(REGISTERED_JOB_IDS):
        errors.append(f"workflows: job identifiers do not equal the registered set: {sorted(jobs)}")
    for job_id, expected_name in CHECK_NAMES.items():
        job = jobs.get(job_id) or {}
        if job.get("name") != expected_name:
            errors.append(f"workflows: job {job_id} name must be {expected_name}")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] workflows")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] workflows")


if __name__ == "__main__":
    main()
