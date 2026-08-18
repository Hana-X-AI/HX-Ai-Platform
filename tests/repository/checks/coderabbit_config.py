"""Check 09 — coderabbit_config: CodeRabbit configuration integrity
(HX-SD-CI-001 v2.4 S4.3.4, Part 3.1).

The repository's .coderabbit.yaml must match the adopted posture: assertive
profile, automatic review without drafts, GitHub Checks analysis enabled,
request_changes_workflow disabled, direct-branch Autofix disabled, and no
custom finishing-touch write recipes. The configuration must be protected by
CODEOWNERS, and the first-party gate must remain present. Prohibited
capabilities must remain disabled (negative fixture:
coderabbit-autofix-enabled.yaml).
"""
import os

from tests.repository.lib import common


def analyze_coderabbit(path):
    """Return error strings for one CodeRabbit configuration file."""
    errors = []
    try:
        doc = common.load_yaml(path)
    except (ValueError, OSError) as e:
        return [f"coderabbit_config: unreadable: {e}"]
    if doc is None or not isinstance(doc, dict):
        return ["coderabbit_config: configuration does not parse to a mapping"]

    reviews = doc.get("reviews")
    if not isinstance(reviews, dict):
        return ["coderabbit_config: reviews section missing or not a mapping"]

    if reviews.get("profile") != "assertive":
        errors.append("coderabbit_config: reviews.profile must be assertive")
    if reviews.get("request_changes_workflow") is not False:
        errors.append("coderabbit_config: reviews.request_changes_workflow must be false")

    auto = reviews.get("auto_review") or {}
    if auto.get("enabled") is not True:
        errors.append("coderabbit_config: reviews.auto_review.enabled must be true")
    if auto.get("drafts") is not False:
        errors.append("coderabbit_config: reviews.auto_review.drafts must be false")

    finishing = reviews.get("finishing_touches") or {}
    autofix = finishing.get("autofix") or {}
    if autofix.get("enabled") is not False:
        errors.append("coderabbit_config: finishing_touches.autofix.enabled must be false "
                      "(direct-branch Autofix disabled)")
    if finishing.get("custom_finishing_touches") not in (None, [], {}):
        errors.append("coderabbit_config: custom finishing-touch write recipes must be absent or empty")

    tools = reviews.get("tools") or {}
    ghc = tools.get("github-checks") or {}
    if ghc.get("enabled") is not True:
        errors.append("coderabbit_config: reviews.tools.github-checks.enabled must be true")

    return errors


def check(repo):
    config_path = os.path.join(repo, ".coderabbit.yaml")
    codeowners_path = os.path.join(repo, ".github", "CODEOWNERS")
    workflow_path = os.path.join(repo, ".github", "workflows", "ci.yml")

    # Smoke-assert inputs (S8.5).
    for label, p in ((".coderabbit.yaml", config_path),
                     (".github/CODEOWNERS", codeowners_path),
                     (".github/workflows/ci.yml", workflow_path)):
        if not os.path.isfile(p) or os.path.getsize(p) == 0:
            return [f"coderabbit_config: required input missing or empty: {label}"]

    errors = analyze_coderabbit(config_path)

    # S4.3.2: the configuration file must be protected by CODEOWNERS.
    try:
        codeowners = open(codeowners_path, encoding="utf-8").read()
    except OSError as e:
        errors.append(f"coderabbit_config: cannot read CODEOWNERS: {e}")
        codeowners = ""
    if ".coderabbit.yaml" not in codeowners:
        errors.append("coderabbit_config: .coderabbit.yaml is not protected by CODEOWNERS")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] coderabbit_config")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] coderabbit_config")


if __name__ == "__main__":
    main()
