#!/usr/bin/env python3
"""Heuristic controlled-writing checks.

This tool finds review candidates. It does not certify ASD-STE100 conformance
and it cannot determine whether a statement is true or technically sufficient.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


KINDS = ("procedure", "description", "safety", "general-technical")
LIMITS = {
    "procedure": 20,
    "safety": 20,
    "description": 25,
    "general-technical": 25,
}

CONTRACTION_RE = re.compile(
    r"\b(?:"
    r"aren't|can't|couldn't|didn't|doesn't|don't|hadn't|hasn't|haven't|"
    r"he'd|he'll|he's|isn't|it's|mustn't|shan't|she'd|she'll|she's|"
    r"shouldn't|that's|there's|they'd|they'll|they're|they've|wasn't|"
    r"we'd|we'll|we're|we've|weren't|what's|who's|won't|wouldn't|"
    r"you'd|you'll|you're|you've"
    r")\b",
    re.IGNORECASE,
)

PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+"
    r"(?:\w+\s+){0,2}\w+(?:ed|en)\b",
    re.IGNORECASE,
)

LATIN_RE = re.compile(r"(?<!\w)(?:e\.g\.|i\.e\.|etc\.)(?!\w)", re.IGNORECASE)
BARE_THIS_RE = re.compile(
    r"\bthis\s+(?:is|was|can|could|will|would|has|had|does|did|may|might|must|"
    r"should)\b",
    re.IGNORECASE,
)

ING_ALLOWLIST = {
    "during",
    "lighting",
    "mating",
    "missing",
    "opening",
    "remaining",
    "routing",
    "servicing",
    "something",
}

IMPERATIVE_VERBS = {
    "add",
    "adjust",
    "apply",
    "attach",
    "check",
    "clean",
    "close",
    "compare",
    "connect",
    "continue",
    "copy",
    "create",
    "delete",
    "disconnect",
    "do",
    "examine",
    "find",
    "install",
    "keep",
    "make",
    "measure",
    "move",
    "open",
    "put",
    "read",
    "record",
    "remove",
    "replace",
    "run",
    "save",
    "select",
    "set",
    "start",
    "stop",
    "turn",
    "use",
    "verify",
    "write",
}


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    line: int
    message: str
    excerpt: str


@dataclass(frozen=True)
class Sentence:
    line: int
    text: str


def load_slop_patterns(skill_root: Path) -> list[tuple[str, re.Pattern[str], str]]:
    path = skill_root / "data" / "slop-patterns.json"
    records = json.loads(path.read_text(encoding="utf-8"))
    return [
        (item["id"], re.compile(item["pattern"], re.IGNORECASE), item["message"])
        for item in records
    ]


def visible_lines(text: str) -> list[tuple[int, str]]:
    """Return prose lines while blanking protected Markdown structures."""
    result: list[tuple[int, str]] = []
    in_fence = False
    in_frontmatter = False
    frontmatter_done = False
    lines = text.splitlines()

    for number, raw in enumerate(lines, start=1):
        stripped = raw.strip()

        if number == 1 and stripped == "---":
            in_frontmatter = True
            result.append((number, ""))
            continue
        if in_frontmatter:
            result.append((number, ""))
            if stripped == "---":
                in_frontmatter = False
                frontmatter_done = True
            continue
        if not frontmatter_done and number > 1:
            frontmatter_done = True

        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            result.append((number, ""))
            continue
        if in_fence:
            result.append((number, ""))
            continue

        if stripped.startswith("<!--") or stripped.endswith("-->"):
            result.append((number, ""))
            continue
        if re.fullmatch(r"\|?[\s:|-]+\|?", stripped):
            result.append((number, ""))
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            result.append((number, ""))
            continue
        if stripped.startswith("#"):
            result.append((number, ""))
            continue

        line = re.sub(r"`[^`]+`", " CODE_TOKEN ", raw)
        line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r" \1 ", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r" \1 ", line)
        line = re.sub(r"^\s*(?:[-*+]|\d+[.)]|[A-Za-z][.)])\s+", "", line)
        result.append((number, line))

    return result


def iter_paragraphs(lines: Iterable[tuple[int, str]]) -> Iterable[list[tuple[int, str]]]:
    paragraph: list[tuple[int, str]] = []
    for item in lines:
        if not item[1].strip():
            if paragraph:
                yield paragraph
                paragraph = []
            continue
        paragraph.append(item)
    if paragraph:
        yield paragraph


def split_sentences(lines: list[tuple[int, str]]) -> list[Sentence]:
    sentences: list[Sentence] = []
    for paragraph in iter_paragraphs(lines):
        start_line = paragraph[0][0]
        joined = " ".join(text.strip() for _, text in paragraph)
        # A colon is a boundary because it ends a list lead-in under STE count.
        parts = re.split(r"(?<=[.!?])\s+|:\s+", joined)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                sentences.append(Sentence(start_line, cleaned))
    return sentences


def ste_word_count(text: str) -> int:
    """Approximate Issue 9 counting without claiming linguistic parsing."""
    protected = text
    protected = re.sub(r"`[^`]+`", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r'"[^"]+"', " PROTECTED_TOKEN ", protected)
    # Non-nested parenthetical spans count as one word in the outer sentence.
    protected = re.sub(r"\([^()]*\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(
        r"\b\d+(?:[.,]\d+)?\s*(?:%|°[CF]?|[A-Za-zΩµ/.-]+)\b",
        " MEASURE_TOKEN ",
        protected,
    )
    protected = re.sub(r"https?://\S+", " URL_TOKEN ", protected)
    tokens = re.findall(
        r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*|"
        r"[^\W_]+(?:-[^\W_]+)*",
        protected,
        flags=re.UNICODE,
    )
    return len(tokens)


def excerpt(text: str, limit: int = 120) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def add_line_findings(
    lines: list[tuple[int, str]],
    slop_patterns: list[tuple[str, re.Pattern[str], str]],
) -> list[Finding]:
    findings: list[Finding] = []
    for line_no, line in lines:
        if not line.strip():
            continue
        if ";" in line:
            findings.append(
                Finding(
                    "hard",
                    "PUNCT-SEMICOLON",
                    line_no,
                    "Replace the semicolon with separate sentences or a clear list.",
                    excerpt(line),
                )
            )
        if CONTRACTION_RE.search(line):
            findings.append(
                Finding(
                    "hard",
                    "SENT-CONTRACTION",
                    line_no,
                    "Write the contraction in full.",
                    excerpt(line),
                )
            )
        if LATIN_RE.search(line):
            findings.append(
                Finding(
                    "warning",
                    "AMB-LATIN",
                    line_no,
                    "Use the English phrase or a finite list.",
                    excerpt(line),
                )
            )
        if BARE_THIS_RE.search(line):
            findings.append(
                Finding(
                    "warning",
                    "AMB-BARE-THIS",
                    line_no,
                    "Name the referent after 'this' or restate the condition.",
                    excerpt(line),
                )
            )
        passive = PASSIVE_RE.search(line)
        if passive:
            findings.append(
                Finding(
                    "warning",
                    "VERB-PASSIVE-CANDIDATE",
                    line_no,
                    "Identify the agent and test whether active voice is more accurate.",
                    excerpt(passive.group(0)),
                )
            )
        for token in re.findall(r"\b[A-Za-z]+ing\b", line, flags=re.IGNORECASE):
            if token.lower() not in ING_ALLOWLIST:
                findings.append(
                    Finding(
                        "warning",
                        "VERB-ING-CANDIDATE",
                        line_no,
                        "Confirm that this -ing word is an approved term or reconstruct the clause.",
                        token,
                    )
                )
        for pattern_id, pattern, message in slop_patterns:
            match = pattern.search(line)
            if match:
                findings.append(
                    Finding(
                        "warning",
                        pattern_id,
                        line_no,
                        message,
                        excerpt(match.group(0)),
                    )
                )
    return findings


def add_structure_findings(
    lines: list[tuple[int, str]],
    kind: str,
    strict: bool,
) -> tuple[list[Finding], list[Sentence]]:
    findings: list[Finding] = []
    sentences = split_sentences(lines)
    limit = LIMITS[kind]
    length_severity = "hard" if strict else "warning"

    for sentence in sentences:
        count = ste_word_count(sentence.text)
        if count > limit:
            findings.append(
                Finding(
                    length_severity,
                    "COUNT-SENTENCE",
                    sentence.line,
                    f"Heuristic count is {count} words; the {kind} threshold is {limit}.",
                    excerpt(sentence.text),
                )
            )

        if kind in {"procedure", "safety"}:
            lowered = sentence.text.lower()
            first_match = re.match(r"^[^a-z]*([a-z]+)", lowered)
            first = first_match.group(1) if first_match else ""
            if first in IMPERATIVE_VERBS:
                second = re.search(
                    r"\band\s+(" + "|".join(sorted(IMPERATIVE_VERBS)) + r")\b",
                    lowered,
                )
                if second:
                    findings.append(
                        Finding(
                            "warning",
                            "PROC-MULTI-ACTION",
                            sentence.line,
                            "Confirm that both actions occur at the same time or split the instruction.",
                            excerpt(sentence.text),
                        )
                    )

    if kind in {"description", "general-technical"}:
        for paragraph in iter_paragraphs(lines):
            paragraph_sentences = split_sentences(paragraph)
            if len(paragraph_sentences) > 6:
                findings.append(
                    Finding(
                        "hard" if strict else "warning",
                        "PARA-SENTENCES",
                        paragraph[0][0],
                        f"Paragraph has {len(paragraph_sentences)} sentences; the threshold is 6.",
                        excerpt(" ".join(item[1] for item in paragraph)),
                    )
                )

    return findings, sentences


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--kind", choices=KINDS, required=True)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat sentence and paragraph thresholds as hard failures.",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument(
        "--fail-on-warning",
        action="store_true",
        help="Return exit status 3 when warnings remain and no hard finding exists.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    if not args.path.is_file():
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    lines = visible_lines(text)
    skill_root = Path(__file__).resolve().parents[1]
    slop_patterns = load_slop_patterns(skill_root)

    findings = add_line_findings(lines, slop_patterns)
    structure_findings, sentences = add_structure_findings(
        lines, args.kind, args.strict
    )
    findings.extend(structure_findings)
    findings.sort(key=lambda item: (item.line, item.severity != "hard", item.code))

    hard_count = sum(item.severity == "hard" for item in findings)
    warning_count = sum(item.severity == "warning" for item in findings)
    payload = {
        "path": str(args.path),
        "kind": args.kind,
        "strict": args.strict,
        "counts_are_heuristic": True,
        "sentences_checked": len(sentences),
        "summary": {"hard": hard_count, "warning": warning_count},
        "findings": [asdict(item) for item in findings],
    }

    if args.format == "json":
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(
            f"checked={args.path} kind={args.kind} strict={str(args.strict).lower()} "
            f"hard={hard_count} warning={warning_count}"
        )
        for item in findings:
            print(
                f"{item.severity.upper()} {item.code} line {item.line}: "
                f"{item.message} [{item.excerpt}]"
            )
        print("note: counts and grammar findings are heuristic; manual meaning review is required.")

    if hard_count:
        return 2
    if warning_count and args.fail_on_warning:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
