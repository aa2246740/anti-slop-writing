#!/usr/bin/env python3
"""Look up Issue 9 dictionary headwords in a verified local source PDF.

This is a lookup aid. It does not validate meanings, sentence construction,
project terminology, or full ASD-STE100 conformance.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path


EXPECTED_SHA256 = "d1f4ea9e7cd6e46b47aa9057209f99e78c0e9cfc4e27a5b07895b05c1a166431"
POS = r"(?:n|v|adj|adv|pron|art|prep|conj)"


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def classify(headword: str) -> str:
    letters = "".join(char for char in headword if char.isalpha())
    if letters and letters == letters.upper():
        return "approved"
    return "not-approved"


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("words", nargs="+")
    parser.add_argument(
        "--allow-different-source",
        action="store_true",
        help="Search a different PDF without treating it as the recorded Issue 9 source.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    if not args.pdf.is_file():
        print(f"source error: file not found: {args.pdf}", file=sys.stderr)
        return 2
    tool = shutil.which("pdftotext")
    if not tool:
        print("source error: pdftotext is required for PDF lookup", file=sys.stderr)
        return 2

    actual_sha = file_sha256(args.pdf)
    if actual_sha != EXPECTED_SHA256 and not args.allow_different_source:
        print(
            "source error: checksum does not match the recorded Issue 9 PDF; "
            "identify the source or pass --allow-different-source",
            file=sys.stderr,
        )
        return 2

    result = subprocess.run(
        [
            tool,
            "-f",
            "149",
            "-l",
            "434",
            "-layout",
            str(args.pdf),
            "-",
        ],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        print(f"source error: pdftotext failed: {result.stderr.strip()}", file=sys.stderr)
        return 2

    lines = result.stdout.splitlines()
    for requested in args.words:
        escaped = re.escape(requested)
        pattern = re.compile(
            rf"^\s*({escaped})\s+\(({POS})\)(?:,|\s{{2,}}|$)",
            re.IGNORECASE,
        )
        matches: list[tuple[str, str, str]] = []
        for line in lines:
            match = pattern.search(line)
            if match:
                headword = match.group(1)
                part = match.group(2)
                matches.append((classify(headword), headword, part))

        if not matches:
            print(
                f"{requested}\tnot-found\t"
                "Check split entries, technical-term categories, or a different source issue."
            )
            continue
        unique = list(dict.fromkeys(matches))
        for status, headword, part in unique:
            print(f"{requested}\t{status}\t{headword} ({part})")

    print(
        "note: status alone is insufficient; verify the approved meaning, form, "
        "examples, and project terminology in the source.",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
