"""Check 10 — markup: syntax validity of governed Markdown, YAML, and JSON
files (HX-SD-CI-001 v2.4 Part 3.2 item 3), plus the no-placeholder rule.

Every .yaml/.yml file must parse as YAML; every .json file must parse as
JSON; machine-consumed YAML/JSON must be free of angle-bracket placeholders
(documentation Markdown may legitimately show format templates such as
`<task-slug>`); every .md/.mdx file must be non-empty and free of structural
defects. The scan is repository-wide, excluding .git. Smoke-asserts its
inputs (S8.5).
"""
import os
import re

from tests.repository.lib import common

PLACEHOLDER_RE = re.compile(r"<[A-Za-z][A-Za-z0-9_]*>")


def check(repo):
    # Smoke-assert inputs (S8.5): the repository must contain governed files.
    files = list(common.walk_files(repo, exclusions={".git"}))
    if not files:
        return ["markup: required input empty: no files found to scan"]

    errors = []
    yaml_count = json_count = md_count = 0
    for abs_path, rel in files:
        try:
            with open(abs_path, "rb") as f:
                raw = f.read()
        except OSError as e:
            errors.append(f"markup: cannot read {rel}: {e}")
            continue
        text = raw.decode("utf-8", errors="replace")
        ext = os.path.splitext(rel)[1].lower()
        if ext in (".yaml", ".yml"):
            yaml_count += 1
            if PLACEHOLDER_RE.search(text):
                errors.append(f"markup: angle-bracket placeholder in {rel}")
            try:
                common.load_yaml(abs_path)
            except (ValueError, OSError) as e:
                errors.append(f"markup: {rel}: {e}")
        elif ext == ".json":
            json_count += 1
            if PLACEHOLDER_RE.search(text):
                errors.append(f"markup: angle-bracket placeholder in {rel}")
            try:
                common.load_json(abs_path)
            except (ValueError, OSError) as e:
                errors.append(f"markup: {rel}: {e}")
        elif ext in (".md", ".mdx"):
            md_count += 1
            if len(text.strip()) == 0:
                errors.append(f"markup: empty markdown file: {rel}")
            if "\x00" in text:
                errors.append(f"markup: NUL byte in markdown file: {rel}")
    if yaml_count == 0:
        errors.append("markup: no YAML files found to validate")
    if json_count == 0:
        errors.append("markup: no JSON files found to validate")
    if md_count == 0:
        errors.append("markup: no Markdown files found to validate")
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] markup")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] markup")


if __name__ == "__main__":
    main()
