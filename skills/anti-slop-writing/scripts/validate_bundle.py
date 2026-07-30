#!/usr/bin/env python3
"""Validate the embedded OKF v0.2 bundle and its operational route."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path


LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
TOP_LEVEL_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:\s*(.*))?$")


def split_frontmatter(text: str) -> tuple[dict[str, str], str, bool]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, False
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, text, False
    fields: dict[str, str] = {}
    for line in lines[1:end]:
        if line.startswith((" ", "\t")):
            continue
        match = TOP_LEVEL_KEY_RE.match(line)
        if match:
            fields[match.group(1)] = (match.group(2) or "").strip().strip("'\"")
    return fields, "\n".join(lines[end + 1 :]), True


def resolve_link(source: Path, target: str, bundle_root: Path) -> Path | None:
    clean = target.split("#", 1)[0].strip()
    if not clean or clean.startswith(("http://", "https://", "mailto:")):
        return None
    if clean.startswith("/"):
        return bundle_root / clean.lstrip("/")
    return (source.parent / clean).resolve()


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "bundle_root",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "references" / "knowledge",
    )
    parser.add_argument("--strict", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    root = args.bundle_root.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not root.is_dir():
        print(f"format error: bundle root not found: {root}", file=sys.stderr)
        return 2

    markdown = sorted(root.rglob("*.md"))
    root_index = root / "index.md"
    if not root_index.is_file():
        errors.append("missing root index.md")
    else:
        fields, _, valid = split_frontmatter(root_index.read_text(encoding="utf-8"))
        if not valid:
            errors.append("root index.md needs parseable frontmatter")
        if fields.get("okf_version") != "0.2":
            errors.append("root index.md must declare okf_version: \"0.2\"")

    concepts: set[Path] = set()
    indexed_targets: set[Path] = set()
    today = date.today()

    for path in markdown:
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        fields, _, has_frontmatter = split_frontmatter(text)
        reserved = path.name in {"index.md", "log.md"}

        if not reserved:
            concepts.add(path.resolve())
            if not has_frontmatter:
                errors.append(f"{rel}: concept has no frontmatter")
            if not fields.get("type"):
                errors.append(f"{rel}: concept type is empty")
            for recommended in ("title", "description", "status", "generated"):
                if recommended not in fields:
                    warnings.append(f"{rel}: missing recommended field {recommended}")
            stale_after = fields.get("stale_after")
            if stale_after:
                try:
                    stale_date = date.fromisoformat(stale_after)
                except ValueError:
                    errors.append(f"{rel}: invalid stale_after {stale_after!r}")
                else:
                    if today >= stale_date:
                        warnings.append(f"{rel}: concept is stale as of {stale_after}")
        elif path.name == "index.md" and path != root_index and has_frontmatter:
            errors.append(f"{rel}: only the root index.md can have frontmatter")

        if path.name == "log.md":
            headings = re.findall(r"^## (.+)$", text, re.MULTILINE)
            for heading in headings:
                try:
                    date.fromisoformat(heading)
                except ValueError:
                    errors.append(f"{rel}: invalid log date heading {heading!r}")

        for raw_target in LINK_RE.findall(text):
            target = resolve_link(path, raw_target, root)
            if target is None:
                continue
            target = target.resolve()
            try:
                target.relative_to(root)
            except ValueError:
                # Links outside the bundle are valid support references.
                continue
            if not target.exists():
                errors.append(f"{rel}: broken link {raw_target}")
            if path.name == "index.md" and target.suffix == ".md":
                indexed_targets.add(target)

    unindexed = sorted(concepts - indexed_targets)
    for path in unindexed:
        warnings.append(f"{path.relative_to(root)}: concept is not linked from an index")

    if errors:
        for message in errors:
            print(f"format error: {message}", file=sys.stderr)
    if warnings:
        for message in warnings:
            print(f"route warning: {message}", file=sys.stderr)

    if errors or (args.strict and warnings):
        print(
            f"bundle fail: format_errors={len(errors)} route_warnings={len(warnings)}",
            file=sys.stderr,
        )
        return 2

    print(
        f"bundle pass: concepts={len(concepts)} format_errors=0 "
        f"route_warnings={len(warnings)} strict={str(args.strict).lower()}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
