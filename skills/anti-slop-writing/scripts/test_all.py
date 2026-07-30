#!/usr/bin/env python3
"""Run portable skill, OKF, coverage, fixture, and source-boundary tests."""

from __future__ import annotations

import argparse
import json
import py_compile
import re
import subprocess
import sys
import tempfile
from pathlib import Path


LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def run(command: list[str], expected: int = 0) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != expected:
        joined = " ".join(command)
        raise AssertionError(
            f"unexpected exit {result.returncode}, expected {expected}: {joined}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    return result


def parse_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise AssertionError(f"{path}: missing frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise AssertionError(f"{path}: unterminated frontmatter") from exc
    fields: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("'\"")
    return fields


def validate_skill_entry(root: Path) -> None:
    skill = root / "SKILL.md"
    fields = parse_frontmatter(skill)
    assert fields.get("name") == "anti-slop-writing"
    assert fields.get("description")
    assert "disable-model-invocation" not in fields

    agent_metadata = root / "agents" / "openai.yaml"
    metadata_text = agent_metadata.read_text(encoding="utf-8")
    assert re.search(r"^\s*allow_implicit_invocation:\s*false\s*$", metadata_text, re.M)
    assert "$anti-slop-writing" in metadata_text

    text = skill.read_text(encoding="utf-8")
    assert "Run this skill only after the user explicitly invokes" in text
    assert "STE conformance: not claimed" in text
    assert len(text.splitlines()) <= 190, "SKILL.md should remain a compact router"

    for target in LINK_RE.findall(text):
        clean = target.split("#", 1)[0]
        if not clean or clean.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (skill.parent / clean).resolve()
        assert resolved.exists(), f"SKILL.md broken link: {target}"


def validate_portability(root: Path) -> None:
    # Build markers so this validator does not flag its own source text.
    banned = ("/" + "Users/", "file" + "://", "tmp/" + "pdfs/")
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".py", ".json"}:
            continue
        text = path.read_text(encoding="utf-8")
        for token in banned:
            assert token not in text, f"{path}: non-portable path token {token!r}"


def compile_scripts(root: Path) -> None:
    with tempfile.TemporaryDirectory(prefix="anti-slop-writing-compile-") as output:
        output_root = Path(output)
        for path in sorted((root / "scripts").glob("*.py")):
            py_compile.compile(
                str(path),
                cfile=str(output_root / f"{path.stem}.pyc"),
                doraise=True,
            )


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-pdf", type=Path)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    root = Path(__file__).resolve().parents[1]
    python = sys.executable

    validate_skill_entry(root)
    validate_portability(root)
    compile_scripts(root)

    coverage = run([python, str(root / "scripts" / "validate_coverage.py")])
    bundle = run(
        [
            python,
            str(root / "scripts" / "validate_bundle.py"),
            str(root / "references" / "knowledge"),
            "--strict",
        ]
    )

    good_procedure = run(
        [
            python,
            str(root / "scripts" / "check_text.py"),
            str(root / "fixtures" / "good" / "procedure.md"),
            "--kind",
            "procedure",
            "--strict",
            "--fail-on-warning",
            "--format",
            "json",
        ]
    )
    assert json.loads(good_procedure.stdout)["summary"] == {"hard": 0, "warning": 0}

    good_description = run(
        [
            python,
            str(root / "scripts" / "check_text.py"),
            str(root / "fixtures" / "good" / "description.md"),
            "--kind",
            "description",
            "--strict",
            "--fail-on-warning",
            "--format",
            "json",
        ]
    )
    assert json.loads(good_description.stdout)["summary"] == {"hard": 0, "warning": 0}

    bad_procedure = run(
        [
            python,
            str(root / "scripts" / "check_text.py"),
            str(root / "fixtures" / "bad" / "procedure.md"),
            "--kind",
            "procedure",
            "--strict",
            "--format",
            "json",
        ],
        expected=2,
    )
    bad_payload = json.loads(bad_procedure.stdout)
    bad_codes = {item["code"] for item in bad_payload["findings"]}
    assert {"PUNCT-SEMICOLON", "SENT-CONTRACTION", "COUNT-SENTENCE"} <= bad_codes

    slop = run(
        [
            python,
            str(root / "scripts" / "check_text.py"),
            str(root / "fixtures" / "bad" / "slop.md"),
            "--kind",
            "general-technical",
            "--fail-on-warning",
            "--format",
            "json",
        ],
        expected=3,
    )
    slop_codes = {item["code"] for item in json.loads(slop.stdout)["findings"]}
    assert "SLOP-RAPID-LANDSCAPE" in slop_codes
    assert "SLOP-ABSTRACT-PRAISE" in slop_codes

    run(
        [
            python,
            str(root / "scripts" / "source_lookup.py"),
            "--pdf",
            str(root / "fixtures" / "missing.pdf"),
            "use",
        ],
        expected=2,
    )

    source_status = "not run"
    if args.source_pdf:
        lookup = run(
            [
                python,
                str(root / "scripts" / "source_lookup.py"),
                "--pdf",
                str(args.source_pdf),
                "use",
                "ensure",
                "definitelynotaword",
            ]
        )
        assert "use\tapproved\tUSE (v)" in lookup.stdout
        assert "ensure\tnot-approved\tensure (v)" in lookup.stdout
        assert "definitelynotaword\tnot-found" in lookup.stdout
        source_status = "pass"

    print(validate_skill_entry.__name__ + ": pass")
    print(coverage.stdout.strip())
    print(bundle.stdout.strip())
    print("fixtures: 2 good pass; procedure failure and slop warnings detected")
    print(f"source lookup: {source_status}")
    print("all tests pass")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
