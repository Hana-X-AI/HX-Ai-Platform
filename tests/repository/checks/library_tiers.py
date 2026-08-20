"""Check 15 — library_tiers: every library carries a tier, and no tier is stale.

The Library Read Gate obliges an agent to read the applicable libraries before
it may execute. Most of that cost is spent deciding which libraries are
applicable, which means reading files in full to discover they were not needed.

An abstract fixes that — but only if it can be trusted, and an abstract is
exactly the kind of artefact that quietly stops being true. A stale abstract is
worse than none at all: the reader trusts it, and it is wrong.

So a tier is not merely present here. It declares, with digests, the files it
summarises. When any of those files changes, the recorded digest stops matching
and the tier is STALE — a hard failure, not a warning, because a warning about a
document that lies is not a control.

That is also the answer to a gap the receipt plane has always had. A Library Read
Receipt pins the digest of a file that was read. The digest proves the bytes
existed; it proves nothing about whether the content was understood. An abstract
is a claim about meaning that a machine can at least tie to specific bytes.

What this check does NOT do: it does not judge whether an abstract is a *good*
summary. No deterministic check can. It enforces that the abstract was written
against known content and that the content has not moved since. Accuracy remains
a review question, which is why tiers are authored rather than generated.
"""
import os
import re

from tests.repository.lib import common

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)

# L0 is for a relevance decision, so it must stay cheap to read. L1 must stay
# cheaper than the sources it stands in for, or it has no purpose.
L0_MAX_CHARS = 700
L1_MAX_CHARS = 4000

REQUIRED = ("schema", "tier", "library", "authored_utc", "authored_against",
            "summarises")


def parse_tier(path):
    """Return (frontmatter_dict, body). Raises ValueError on a malformed tier."""
    text = open(path, encoding="utf-8").read()
    m = FRONTMATTER_RE.match(text)
    if not m:
        raise ValueError("no frontmatter")
    import yaml
    fm = yaml.safe_load(m.group(1))
    if not isinstance(fm, dict):
        raise ValueError("frontmatter is not a mapping")
    return fm, text[m.end():]


def check_tier(repo, rel, expect_tier, expect_lib, max_chars):
    errors = []
    path = os.path.join(repo, rel)
    if not os.path.isfile(path):
        return [f"library_tiers: {expect_lib} has no {rel.rsplit('/', 1)[-1]}; "
                "every catalogued library carries an abstract and an overview"]
    try:
        fm, body = parse_tier(path)
    except (ValueError, OSError) as e:
        return [f"library_tiers: {rel} is malformed: {e}"]

    for k in REQUIRED:
        v = fm.get(k)
        # An unquoted commit like 0000000 parses as the INTEGER 0, which is
        # falsy — so a present field read as absent. Coerce before judging, and
        # require the identity fields to be strings so a sha cannot silently
        # become a number.
        if v is None or (isinstance(v, str) and not v.strip()) or v == []:
            errors.append(f"library_tiers: {rel} declares no {k}")
        elif k in ("authored_against", "authored_utc", "library", "tier") \
                and not isinstance(v, str):
            errors.append(f"library_tiers: {rel} declares {k} as {type(v).__name__} "
                          f"({v!r}); quote it — an unquoted hex-looking value can "
                          "parse as a number and stop meaning what it says")
    if fm.get("schema") != "library-tier@1":
        errors.append(f"library_tiers: {rel} schema is not library-tier@1")
    if fm.get("tier") != expect_tier:
        errors.append(f"library_tiers: {rel} declares tier {fm.get('tier')!r}, "
                      f"expected {expect_tier}")
    if fm.get("library") != expect_lib:
        errors.append(f"library_tiers: {rel} declares library "
                      f"{fm.get('library')!r}, expected {expect_lib!r}")

    stripped = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
    if len(stripped) > max_chars:
        errors.append(f"library_tiers: {rel} is {len(stripped)} characters, over "
                      f"the {max_chars} budget; a tier that is not cheaper than "
                      "its sources has no purpose")

    summarises = fm.get("summarises") or []
    if not summarises:
        errors.append(f"library_tiers: {rel} summarises nothing; without pinned "
                      "sources a tier cannot be shown to be current")
    for entry in summarises:
        if not isinstance(entry, dict) or not entry.get("path") or not entry.get("sha256"):
            errors.append(f"library_tiers: {rel} has a summarises entry without "
                          f"a path and sha256: {entry}")
            continue
        src = os.path.join(repo, entry["path"])
        if not os.path.isfile(src):
            errors.append(f"library_tiers: {rel} summarises {entry['path']}, "
                          "which does not exist")
            continue
        live = common.sha256_file(src)
        if live != entry["sha256"]:
            errors.append(
                f"library_tiers: {rel} is STALE — {entry['path']} has changed "
                f"since this tier was written (recorded {entry['sha256'][:12]}…, "
                f"now {live[:12]}…). Rewrite the tier and repin it; a stale "
                "abstract is worse than none, because it is trusted.")
    return errors


def check(repo):
    catalog_path = os.path.join(repo, "library", "catalog", "index.yaml")
    if not os.path.isfile(catalog_path) or os.path.getsize(catalog_path) == 0:
        return ["library_tiers: required input missing or empty: "
                "library/catalog/index.yaml"]
    catalog = common.load_yaml(catalog_path)
    libs = catalog.get("libraries") or []
    if not libs:
        # An empty catalog is coherent for a generated project; there is simply
        # nothing to tier. baseline_libraries is what judges emptiness.
        return []

    errors = []
    for lib in libs:
        lid, d = lib.get("id"), lib.get("dir")
        if not lid or not d:
            continue
        errors.extend(check_tier(repo, f"library/{d}/abstract.md", "L0", lid,
                                 L0_MAX_CHARS))
        errors.extend(check_tier(repo, f"library/{d}/overview.md", "L1", lid,
                                 L1_MAX_CHARS))
    return errors


def main():
    repo = common.repo_root()
    errors = check(repo)
    if errors:
        print("[FAIL] library_tiers")
        for e in errors:
            print("  - " + e)
        raise SystemExit(1)
    print("[PASS] library_tiers")


if __name__ == "__main__":
    main()
