"""Check 03 — agent_contracts: dynamic scan of the permanent agent contracts
(FOUNDATION-0001 R4, AC-02).

Every .claude/agents/*.md contract must carry the mandated frontmatter fields
with their mandated values, the exact Library Read Gate and Report-Out
Contract sections, and explicit BLOCKED behavior. The scan is dynamic: it
reads the directory, and the expected roster is repository policy
(ADR-0004), not a hardcoded directory listing elsewhere.
"""
import os
import re

from tests.repository.lib import common


def _norm(s):
    """Collapse whitespace so line wrapping cannot cause false failures."""
    return re.sub(r"\s+", " ", s).strip()

ROSTER = (
    "hx-meta-agent",
    "owen-ubuntu-platform",
    "craig-ollama",
    "quincy-model-portfolio",
    "tessa-independent-validation",
)

GATE_SECTION = "## Library Read Gate"
REPORT_SECTION = "## Report-Out Contract"
GATE_TEXT = ("No task execution may begin until the applicable local technology "
            "libraries, manifests, source locks, and required retained references "
            "have been read and recorded in the task's Library Read Receipt.")
REPORT_TEXT = ("Every assigned task terminates in a retained agent report with "
               "PASS, FAIL, BLOCKED, or STOPPED status. A task without a report is "
               "incomplete and cannot be handed off or accepted.")


def check(repo):
    errors = []
    agents_dir = os.path.join(repo, ".claude", "agents")

    # Smoke-assert inputs (S8.5).
    if not os.path.isdir(agents_dir):
        return ["agent_contracts: required input missing: .claude/agents/"]
    contracts = sorted(f for f in os.listdir(agents_dir) if f.endswith(".md"))
    if not contracts:
        return ["agent_contracts: required input empty: .claude/agents/ contains no contracts"]

    present = {f[:-3] for f in contracts}
    for name in ROSTER:
        if name not in present:
            errors.append(f"agent_contracts: permanent roster contract missing: {name}")
    for extra in sorted(present - set(ROSTER)):
        errors.append(f"agent_contracts: unrostered agent contract present: {extra}")

    for filename in contracts:
        path = os.path.join(agents_dir, filename)
        try:
            text = open(path, encoding="utf-8").read()
        except OSError as e:
            errors.append(f"agent_contracts: cannot read {filename}: {e}")
            continue
        if not text.startswith("---"):
            errors.append(f"agent_contracts: {filename} missing YAML frontmatter")
            continue
        # Frontmatter fields with mandated values.
        fm_end = text.find("\n---", 3)
        if fm_end == -1:
            errors.append(f"agent_contracts: {filename} unterminated frontmatter")
            continue
        fm = text[3:fm_end]
        fields = {}
        for line in fm.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fields[k.strip()] = v.strip()
        for k in ("name", "description", "library_gate", "library_receipt_required",
                  "report_out", "self_approval"):
            if k not in fields:
                errors.append(f"agent_contracts: {filename} frontmatter missing field {k}")
        if fields.get("library_gate") != "required_before_every_task":
            errors.append(f"agent_contracts: {filename} library_gate must be required_before_every_task")
        if fields.get("library_receipt_required") != "true":
            errors.append(f"agent_contracts: {filename} library_receipt_required must be true")
        if fields.get("report_out") != "required_after_every_task":
            errors.append(f"agent_contracts: {filename} report_out must be required_after_every_task")
        if fields.get("self_approval") != "prohibited":
            errors.append(f"agent_contracts: {filename} self_approval must be prohibited")
        # Exact mandated sections.
        if GATE_SECTION not in text:
            errors.append(f"agent_contracts: {filename} missing Library Read Gate section")
        else:
            gate_body = text.split(GATE_SECTION, 1)[1].split("\n## ", 1)[0]
            if _norm(GATE_TEXT) not in _norm(gate_body):
                errors.append(f"agent_contracts: {filename} Library Read Gate text not verbatim")
        if REPORT_SECTION not in text:
            errors.append(f"agent_contracts: {filename} missing Report-Out Contract section")
        else:
            report_body = text.split(REPORT_SECTION, 1)[1].split("\n## ", 1)[0]
            if _norm(REPORT_TEXT) not in _norm(report_body):
                errors.append(f"agent_contracts: {filename} Report-Out Contract text not verbatim")
        # Explicit BLOCKED behavior.
        if "BLOCKED" not in text:
            errors.append(f"agent_contracts: {filename} has no explicit BLOCKED behavior")

    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] agent_contracts")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] agent_contracts")


if __name__ == "__main__":
    main()
