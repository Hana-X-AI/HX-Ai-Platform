"""Check 04 — receipts: Library Read Receipt shape, canonical self-digest, and
baseline-relative digest verification (HX-SD-003; erratum 2.1.2 reading B;
contract 1.1.0 first-party validator requirements).

Every library-read-receipt.yaml under the report plane must:
  1. sit at the governed path shape governance/reports/agent-runs/<agent-id>/
     <attempt-id>/library-read-receipt.yaml with the receipt's agent_id and
     task_id matching the directory names;
  2. carry a receipt_sha256 equal to the canonical-JSON digest computed with
     the self-hash key excluded (erratum 2.1.2);
  3. have every repo-relative recorded digest verified against the receipt's
     own operational_baseline commit — never against working-tree HEAD — or
     be reconciled through schema-supersession.yaml.

Paths recorded outside the repository (absolute paths, or relative paths that
normalize outside it, including the Stage 3 /tmp staging paths, historical
defect F1) are external provenance records and are not content-verified.
"""
import os
import re

from tests.repository.lib import common

ATTEMPT_RE = re.compile(r"^\d{8}T\d{6}Z-[a-z0-9][a-z0-9-]*$")
SUPERSESSION_REL = ("governance", "reports", "agent-runs", "hx-bootstrap-implementer",
                    "20260818T124500Z-stage3-schema-generalization",
                    "schema-supersession.yaml")


def _find_receipts(repo):
    base = os.path.join(repo, "governance", "reports", "agent-runs")
    out = []
    if not os.path.isdir(base):
        return out
    for agent in sorted(os.listdir(base)):
        agent_dir = os.path.join(base, agent)
        if not os.path.isdir(agent_dir):
            continue
        for attempt in sorted(os.listdir(agent_dir)):
            p = os.path.join(agent_dir, attempt, "library-read-receipt.yaml")
            if os.path.isfile(p):
                out.append(p)
    return out


def _load_supersession(repo):
    p = os.path.join(repo, *SUPERSESSION_REL)
    try:
        return common.load_yaml(p)
    except (ValueError, OSError):
        return {}


def _is_external(repo, path):
    """True when a recorded path does not denote repository content at the
    receipt's own baseline: absolute paths and paths that normalize outside
    the repository."""
    if os.path.isabs(path):
        return True
    norm = os.path.normpath(os.path.join(repo, path))
    return not norm.startswith(os.path.abspath(repo) + os.sep)


def check_receipt(repo, receipt_path):
    """Validate one receipt file. Returns a list of error strings."""
    errors = []
    label = os.path.relpath(receipt_path, repo)
    try:
        receipt = common.load_yaml(receipt_path)
    except (ValueError, OSError) as e:
        return [f"receipts: {label} unreadable: {e}"]
    if receipt is None or not isinstance(receipt, dict):
        return [f"receipts: {label} does not parse to a mapping"]

    # 1. Path shape and identity agreement.
    parts = label.split(os.sep)
    if len(parts) != 6 or parts[-1] != "library-read-receipt.yaml":
        return [f"receipts: {label} violates the governed receipt path shape"]
    agent_dir, attempt_dir = parts[3], parts[4]
    r = receipt.get("receipt") or {}
    if r.get("agent_id") != agent_dir:
        errors.append(f"receipts: {label} receipt.agent_id does not match directory {agent_dir}")
    if r.get("task_id") != attempt_dir:
        errors.append(f"receipts: {label} receipt.task_id does not match attempt directory {attempt_dir}")
    if not ATTEMPT_RE.match(attempt_dir):
        errors.append(f"receipts: {label} attempt directory does not match the attempt-id shape")

    # 2. Shape fields (receipt schema subset enforced deterministically here).
    for k in ("agent_id", "task_id", "specification_id", "contract_revision",
              "mode", "review_utc", "operational_baseline", "reviewed_libraries"):
        if k not in r:
            errors.append(f"receipts: {label} receipt missing field {k}")
    if r.get("mode") not in ("full-gate", "bootstrap-sequencing-exception"):
        errors.append(f"receipts: {label} receipt.mode invalid: {r.get('mode')}")
    if not isinstance(r.get("reviewed_libraries"), list) or not r.get("reviewed_libraries"):
        errors.append(f"receipts: {label} reviewed_libraries missing or empty")
    if not re.fullmatch(r"[0-9a-f]{40}", str(r.get("operational_baseline") or "")):
        errors.append(f"receipts: {label} operational_baseline is not a 40-hex commit")
    baseline = r.get("operational_baseline")
    for arr_key in ("pre_creation_reads", "post_creation_reads"):
        arr = receipt.get(arr_key)
        if not isinstance(arr, list):
            errors.append(f"receipts: {label} {arr_key} missing or not a list")

    # 3. Canonical self-digest (erratum 2.1.2 reading B).
    recorded = receipt.get("receipt_sha256")
    computed = common.receipt_canonical_digest(receipt)
    if recorded != computed:
        errors.append(f"receipts: {label} receipt_sha256 does not match canonical digest "
                      f"(recorded {recorded}, computed {computed})")

    # 4. Baseline-relative digest verification, with supersession reconciliation.
    supersession = _load_supersession(repo)
    schema_entries = {s.get("path"): s for s in (supersession.get("schemas") or [])}
    for arr_key in ("pre_creation_reads", "post_creation_reads"):
        for entry in receipt.get(arr_key) or []:
            path = entry.get("path", "")
            recorded_sha = entry.get("sha256", "")
            if _is_external(repo, path):
                continue  # external provenance record; not content-verified here
            blob = common.git_show(repo, baseline, path)
            if blob is None:
                errors.append(f"receipts: {label} recorded path absent at baseline "
                              f"{baseline[:12]}…: {path}")
                continue
            actual = common.sha256_bytes(blob)
            if actual != recorded_sha:
                # Reconciliation: the schema-generalization supersession records
                # the only two legitimate states of the generalized schemas.
                se = schema_entries.get(path)
                if se and recorded_sha in (se.get("previous_sha256"), se.get("current_sha256")):
                    continue
                errors.append(f"receipts: {label} digest mismatch at baseline {baseline[:12]}… "
                              f"for {path} (recorded {recorded_sha}, baseline {actual})")

    return errors


def check(repo):
    receipts = _find_receipts(repo)

    # Smoke-assert inputs (S8.5): the report plane must exist and contain
    # receipts; an empty scan is a failure, not a silent skip.
    base = os.path.join(repo, "governance", "reports", "agent-runs")
    if not os.path.isdir(base):
        return ["receipts: required input missing: governance/reports/agent-runs/"]
    if not receipts:
        return ["receipts: no receipts found under governance/reports/agent-runs/"]

    errors = []
    for p in receipts:
        errors.extend(check_receipt(repo, p))
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] receipts")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] receipts")


if __name__ == "__main__":
    main()
