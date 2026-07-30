#!/usr/bin/env python3
"""Validate complete, single-owner source-rule coverage."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


SECTION_COUNTS = {1: 14, 2: 2, 3: 7, 4: 5, 5: 5, 6: 6, 7: 3, 8: 7, 9: 4}


def expected_ids() -> list[str]:
    formal = [
        f"{section}.{number}"
        for section, count in SECTION_COUNTS.items()
        for number in range(1, count + 1)
    ]
    return formal + [f"GR-{number}" for number in range(1, 9)]


def parse_source_rule_ids(text: str) -> set[str]:
    match = re.search(r"^source_rule_ids:\s*\[([^\]]*)\]\s*$", text, re.MULTILINE)
    if not match:
        return set()
    return {
        item.strip().strip("'\"")
        for item in match.group(1).split(",")
        if item.strip()
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--skill-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    root = args.skill_root.resolve()
    map_path = root / "data" / "rule-coverage.json"
    knowledge = root / "references" / "knowledge"
    errors: list[str] = []

    if not map_path.is_file():
        print(f"coverage error: missing {map_path}", file=sys.stderr)
        return 2

    payload = json.loads(map_path.read_text(encoding="utf-8"))
    mappings = payload.get("mappings", [])
    ids = [item.get("id") for item in mappings]
    concepts = [item.get("concept") for item in mappings]
    expected = expected_ids()

    if payload.get("expected", {}).get("formal_rules") != 53:
        errors.append("expected.formal_rules must be 53")
    if payload.get("expected", {}).get("general_recommendations") != 8:
        errors.append("expected.general_recommendations must be 8")
    if payload.get("expected", {}).get("total") != 61:
        errors.append("expected.total must be 61")
    if len(mappings) != 61:
        errors.append(f"mapping count is {len(mappings)}, expected 61")

    duplicate_ids = sorted(key for key, count in Counter(ids).items() if count > 1)
    if duplicate_ids:
        errors.append(f"duplicate IDs: {', '.join(duplicate_ids)}")

    missing = sorted(set(expected) - set(ids))
    extra = sorted(set(ids) - set(expected))
    if missing:
        errors.append(f"missing IDs: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected IDs: {', '.join(extra)}")

    concept_cache: dict[str, str] = {}
    mapped_by_concept: dict[str, set[str]] = {}
    for item in mappings:
        rule_id = item.get("id")
        concept = item.get("concept")
        page = item.get("page")
        if not isinstance(rule_id, str) or not isinstance(concept, str):
            errors.append(f"invalid mapping record: {item!r}")
            continue
        if not isinstance(page, str) or not re.fullmatch(r"1-[1-9]-\d+", page):
            errors.append(f"{rule_id}: invalid logical page {page!r}")
        target = knowledge / f"{concept}.md"
        if not target.is_file():
            errors.append(f"{rule_id}: missing concept target {target}")
            continue
        text = concept_cache.setdefault(concept, target.read_text(encoding="utf-8"))
        if not re.search(rf"^### {re.escape(rule_id)}\s*$", text, re.MULTILINE):
            errors.append(f"{rule_id}: target {concept} has no exact heading anchor")
        mapped_by_concept.setdefault(concept, set()).add(rule_id)

    for concept, mapped_ids in mapped_by_concept.items():
        frontmatter_ids = parse_source_rule_ids(concept_cache[concept])
        if frontmatter_ids != mapped_ids:
            missing_in_frontmatter = sorted(mapped_ids - frontmatter_ids)
            extra_in_frontmatter = sorted(frontmatter_ids - mapped_ids)
            if missing_in_frontmatter:
                errors.append(
                    f"{concept}: source_rule_ids missing "
                    + ", ".join(missing_in_frontmatter)
                )
            if extra_in_frontmatter:
                errors.append(
                    f"{concept}: source_rule_ids has unmapped "
                    + ", ".join(extra_in_frontmatter)
                )

    all_rule_files = sorted((knowledge / "rules").glob("*.md"))
    discovered: list[str] = []
    for path in all_rule_files:
        if path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8")
        discovered.extend(
            re.findall(r"^### ((?:[1-9]\.\d+)|(?:GR-[1-8]))\s*$", text, re.MULTILINE)
        )
    duplicate_anchors = sorted(
        key for key, count in Counter(discovered).items() if count > 1
    )
    if duplicate_anchors:
        errors.append(f"duplicate rule anchors: {', '.join(duplicate_anchors)}")
    if set(discovered) != set(expected):
        errors.append("rule headings do not exactly match the expected 61 IDs")

    source = payload.get("source", {})
    if source.get("pages") != 434:
        errors.append("source page count must be 434 for the recorded Issue 9 source")
    if not re.fullmatch(r"[0-9a-f]{64}", str(source.get("sha256", ""))):
        errors.append("source SHA-256 is missing or invalid")

    if errors:
        for error in errors:
            print(f"coverage error: {error}", file=sys.stderr)
        return 2

    print(
        "coverage pass: 53 formal rules + 8 recommendations = 61 unique mappings; "
        f"{len(set(concepts))} concept owners"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
