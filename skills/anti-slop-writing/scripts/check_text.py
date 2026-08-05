#!/usr/bin/env python3
"""Profile-aware heuristic checks for fidelity-first English editing.

This tool finds review candidates. It does not certify ASD-STE100 conformance,
decide whether a statement is true, or judge prose that it cannot identify as
English. Exit 4 means that deterministic language checks were not supported.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


KINDS = ("procedure", "description", "safety", "general-technical")
PROFILES = ("auto", "controlled", "clear", "natural", "strict-ste")
LANGUAGES = ("auto", "en")
AUTO_PROFILE = {
    "procedure": "controlled",
    "safety": "controlled",
    "description": "clear",
    "general-technical": "clear",
}
CONTROLLED_LIMITS = {
    "procedure": 20,
    "safety": 20,
    "description": 25,
    "general-technical": 25,
}
CLEAR_LIMITS = {
    "procedure": 30,
    "safety": 25,
    "description": 35,
    "general-technical": 35,
}
PROFILE_POLICY: dict[str, dict[str, str | None]] = {
    "strict-ste": {
        "semicolon": "hard",
        "contraction": "hard",
        "latin": "warning",
        "bare_this": "warning",
        "passive": "warning",
        "ing": "warning",
        "sentence_length": "hard",
        "paragraph_length": "hard",
    },
    "controlled": {
        "semicolon": "warning",
        "contraction": "warning",
        "latin": "warning",
        "bare_this": "warning",
        "passive": "warning",
        "ing": "warning",
        "sentence_length": "warning",
        "paragraph_length": "warning",
    },
    "clear": {
        "semicolon": None,
        "contraction": None,
        "latin": None,
        "bare_this": "warning",
        "passive": None,
        "ing": None,
        "sentence_length": "warning",
        "paragraph_length": "warning",
    },
    "natural": {
        "semicolon": None,
        "contraction": None,
        "latin": None,
        "bare_this": "warning",
        "passive": None,
        "ing": None,
        "sentence_length": None,
        "paragraph_length": None,
    },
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
    concept_id: str
    line: int
    message: str
    excerpt: str


@dataclass(frozen=True)
class Sentence:
    line: int
    text: str


@dataclass(frozen=True)
class PatternRule:
    code: str
    concept_id: str
    pattern: re.Pattern[str]
    message: str
    cluster: str
    profile_minimums: dict[str, int]


def load_slop_patterns(skill_root: Path) -> list[PatternRule]:
    path = skill_root / "data" / "slop-patterns.json"
    records = json.loads(path.read_text(encoding="utf-8"))
    rules: list[PatternRule] = []
    for item in records:
        profile_minimums = item.get("profiles") or {
            "strict-ste": 1,
            "controlled": 1,
            "clear": 1,
            "natural": 1,
        }
        rules.append(
            PatternRule(
                code=item["id"],
                concept_id=item.get("concept_id", "quality/anti-slop-gates"),
                pattern=re.compile(item["pattern"], re.IGNORECASE),
                message=item["message"],
                cluster=item.get("cluster", item["id"]),
                profile_minimums={
                    str(profile): int(minimum)
                    for profile, minimum in profile_minimums.items()
                },
            )
        )
    return rules


def mask_protected_spans(line: str) -> str:
    """Mask secondhand text and exact-token Markdown structures."""
    protected = line
    protected = re.sub(r"`[^`]*`", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"!\[[^\]]*\]\([^)]+\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"\[[^\]]+\]\([^)]+\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"<https?://[^>]+>", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"https?://\S+", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"\[\^[^\]]+\]|\[\d+\]", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"“[^”]*”", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r'"(?:\\.|[^"\\])*"', " PROTECTED_TOKEN ", protected)
    return protected


def visible_lines(text: str) -> list[tuple[int, str]]:
    """Return editable prose while blanking protected Markdown structures."""
    result: list[tuple[int, str]] = []
    in_fence = False
    in_frontmatter = False
    frontmatter_done = False
    in_comment = False

    for number, raw in enumerate(text.splitlines(), start=1):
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

        if in_comment:
            result.append((number, ""))
            if "-->" in raw:
                in_comment = False
            continue
        if "<!--" in raw:
            result.append((number, ""))
            if "-->" not in raw:
                in_comment = True
            continue

        if stripped.startswith(("#", ">")):
            result.append((number, ""))
            continue
        if re.match(r"^\s*\[[^\]]+\]:\s+", raw):
            result.append((number, ""))
            continue
        if re.fullmatch(r"\|?[\s:|-]+\|?", stripped):
            result.append((number, ""))
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            result.append((number, ""))
            continue

        line = mask_protected_spans(raw)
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
        joined = " ".join(value.strip() for _, value in paragraph)
        parts = re.split(r"(?<=[.!?])\s+|:\s+", joined)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                sentences.append(Sentence(start_line, cleaned))
    return sentences


def ste_word_count(text: str) -> int:
    """Approximate Issue 9 counting without claiming linguistic parsing."""
    protected = mask_protected_spans(text)
    protected = re.sub(r"\([^()]*\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(
        r"\b\d+(?:[.,]\d+)?\s*(?:%|°[CF]?|[A-Za-zΩµ/.-]+)\b",
        " MEASURE_TOKEN ",
        protected,
    )
    tokens = re.findall(
        r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*|[^\W_]+(?:-[^\W_]+)*",
        protected,
        flags=re.UNICODE,
    )
    return len(tokens)


def excerpt(text: str, limit: int = 120) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def detect_language(lines: list[tuple[int, str]]) -> str:
    prose = " ".join(value for _, value in lines)
    latin = 0
    non_latin = 0
    for char in prose:
        if not char.isalpha():
            continue
        name = unicodedata.name(char, "")
        if "LATIN" in name:
            latin += 1
        else:
            non_latin += 1
    if non_latin and latin:
        return "mixed-unsupported"
    if non_latin:
        return "unsupported"
    if latin:
        return "en"
    return "unknown"


def resolve_profile(args: argparse.Namespace) -> str:
    if args.strict:
        if args.profile not in {"auto", "strict-ste"}:
            raise ValueError("--strict cannot be combined with a non-strict --profile")
        return "strict-ste"
    if args.profile == "auto":
        return AUTO_PROFILE[args.kind]
    return args.profile


def add_pattern_findings(
    lines: list[tuple[int, str]], rules: list[PatternRule], profile: str
) -> list[Finding]:
    findings: list[Finding] = []
    for paragraph in iter_paragraphs(lines):
        joined = " ".join(value.strip() for _, value in paragraph)
        matches = {rule.code: list(rule.pattern.finditer(joined)) for rule in rules}
        cluster_counts: dict[str, int] = {}
        for rule in rules:
            cluster_counts[rule.cluster] = cluster_counts.get(rule.cluster, 0) + len(
                matches[rule.code]
            )
        for rule in rules:
            minimum = rule.profile_minimums.get(profile)
            rule_matches = matches[rule.code]
            if not minimum or not rule_matches:
                continue
            if cluster_counts[rule.cluster] < minimum:
                continue
            match = rule_matches[0]
            findings.append(
                Finding(
                    "warning",
                    rule.code,
                    rule.concept_id,
                    paragraph[0][0],
                    rule.message,
                    excerpt(match.group(0)),
                )
            )
    return findings


def add_line_findings(
    lines: list[tuple[int, str]], rules: list[PatternRule], profile: str
) -> list[Finding]:
    findings: list[Finding] = []
    policy = PROFILE_POLICY[profile]
    for line_no, line in lines:
        if not line.strip():
            continue
        if policy["semicolon"] and ";" in line:
            findings.append(
                Finding(
                    str(policy["semicolon"]),
                    "PUNCT-SEMICOLON",
                    "rules/punctuation-and-count",
                    line_no,
                    "Use separate sentences or a clear list in controlled prose.",
                    excerpt(line),
                )
            )
        if policy["contraction"] and CONTRACTION_RE.search(line):
            findings.append(
                Finding(
                    str(policy["contraction"]),
                    "SENT-CONTRACTION",
                    "rules/sentences",
                    line_no,
                    "Use the full form in controlled prose.",
                    excerpt(line),
                )
            )
        if policy["latin"] and LATIN_RE.search(line):
            findings.append(
                Finding(
                    str(policy["latin"]),
                    "AMB-LATIN",
                    "rules/writing-practices",
                    line_no,
                    "Use the English phrase or a finite list.",
                    excerpt(line),
                )
            )
        if policy["bare_this"] and BARE_THIS_RE.search(line):
            findings.append(
                Finding(
                    str(policy["bare_this"]),
                    "AMB-BARE-THIS",
                    "rules/writing-practices",
                    line_no,
                    "Name the referent after 'this' when more than one reading is possible.",
                    excerpt(line),
                )
            )
        passive = PASSIVE_RE.search(line) if policy["passive"] else None
        if passive:
            findings.append(
                Finding(
                    str(policy["passive"]),
                    "VERB-PASSIVE-CANDIDATE",
                    "rules/verbs",
                    line_no,
                    "Identify the agent when responsibility matters.",
                    excerpt(passive.group(0)),
                )
            )
        if policy["ing"]:
            for token in re.findall(r"\b[A-Za-z]+ing\b", line, flags=re.IGNORECASE):
                if token.lower() not in ING_ALLOWLIST:
                    findings.append(
                        Finding(
                            str(policy["ing"]),
                            "VERB-ING-CANDIDATE",
                            "rules/verbs",
                            line_no,
                            "Confirm that the -ing form is accurate in controlled prose.",
                            token,
                        )
                    )
    findings.extend(add_pattern_findings(lines, rules, profile))
    return findings


def opening_key(text: str) -> tuple[str, ...]:
    tokens = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text.lower())
    return tuple(tokens[:2])


def add_cadence_findings(
    lines: list[tuple[int, str]], kind: str, profile: str
) -> list[Finding]:
    if kind not in {"description", "general-technical"} or profile not in {
        "clear",
        "natural",
    }:
        return []

    findings: list[Finding] = []
    for paragraph in iter_paragraphs(lines):
        sentences = split_sentences(paragraph)
        short_run: list[Sentence] = []
        for sentence in sentences + [Sentence(paragraph[0][0], "")]:
            if sentence.text and ste_word_count(sentence.text) <= 5:
                short_run.append(sentence)
                continue
            if len(short_run) >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-STACCATO-RUN",
                        "signals/cadence",
                        short_run[0].line,
                        "Connect or vary the clipped run unless the cadence is deliberate.",
                        excerpt(" ".join(item.text for item in short_run)),
                    )
                )
            short_run = []

        keys = [opening_key(sentence.text) for sentence in sentences]
        start = 0
        while start < len(keys):
            end = start + 1
            while end < len(keys) and keys[end] and keys[end] == keys[start]:
                end += 1
            if keys[start] and end - start >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-REPEATED-OPENING",
                        "signals/cadence",
                        sentences[start].line,
                        "Vary the sentence openings unless repetition carries meaning.",
                        excerpt(" ".join(item.text for item in sentences[start:end])),
                    )
                )
            start = end
    return findings


def add_structure_findings(
    lines: list[tuple[int, str]], kind: str, profile: str
) -> tuple[list[Finding], list[Sentence]]:
    findings: list[Finding] = []
    sentences = split_sentences(lines)
    policy = PROFILE_POLICY[profile]
    limit = CLEAR_LIMITS[kind] if profile == "clear" else CONTROLLED_LIMITS[kind]
    length_severity = policy["sentence_length"]
    length_concept = {
        "procedure": "rules/procedures",
        "safety": "rules/safety",
        "description": "rules/descriptions",
        "general-technical": "rules/descriptions",
    }[kind]

    if length_severity:
        for sentence in sentences:
            count = ste_word_count(sentence.text)
            if count > limit:
                findings.append(
                    Finding(
                        str(length_severity),
                        "COUNT-SENTENCE",
                        length_concept,
                        sentence.line,
                        f"Heuristic count is {count} words; the {profile} review threshold is {limit}.",
                        excerpt(sentence.text),
                    )
                )

    if kind in {"procedure", "safety"}:
        for sentence in sentences:
            lowered = sentence.text.lower()
            first_match = re.match(r"^[^a-z]*([a-z]+)", lowered)
            first = first_match.group(1) if first_match else ""
            if first not in IMPERATIVE_VERBS:
                continue
            second = re.search(
                r"\band\s+(" + "|".join(sorted(IMPERATIVE_VERBS)) + r")\b",
                lowered,
            )
            if second:
                findings.append(
                    Finding(
                        "warning",
                        "PROC-MULTI-ACTION",
                        "rules/procedures",
                        sentence.line,
                        "Confirm that both actions occur together or split the instruction.",
                        excerpt(sentence.text),
                    )
                )

    paragraph_severity = policy["paragraph_length"]
    if kind in {"description", "general-technical"} and paragraph_severity:
        paragraph_limit = 10 if profile == "clear" else 6
        for paragraph in iter_paragraphs(lines):
            paragraph_sentences = split_sentences(paragraph)
            if len(paragraph_sentences) > paragraph_limit:
                findings.append(
                    Finding(
                        str(paragraph_severity),
                        "PARA-SENTENCES",
                        "rules/descriptions",
                        paragraph[0][0],
                        f"Paragraph has {len(paragraph_sentences)} sentences; the {profile} review threshold is {paragraph_limit}.",
                        excerpt(" ".join(item[1] for item in paragraph)),
                    )
                )

    findings.extend(add_cadence_findings(lines, kind, profile))
    return findings, sentences


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--kind", choices=KINDS, required=True)
    parser.add_argument("--profile", choices=PROFILES, default="auto")
    parser.add_argument("--language", choices=LANGUAGES, default="auto")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Backward-compatible alias for --profile strict-ste.",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument(
        "--fail-on-warning",
        action="store_true",
        help="Return exit status 3 when warnings remain and no hard finding exists.",
    )
    return parser.parse_args(argv)


def emit(payload: dict[str, object], output_format: str) -> None:
    if output_format == "json":
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return
    print(
        f"checked={payload['path']} kind={payload['kind']} "
        f"profile={payload['profile']} language={payload['language']} "
        f"status={payload['analysis_status']} outcome={payload['outcome']} "
        f"hard={payload['summary']['hard']} warning={payload['summary']['warning']}"
    )
    for raw in payload["findings"]:
        item = raw
        print(
            f"{item['severity'].upper()} {item['code']} line {item['line']}: "
            f"{item['message']} [{item['excerpt']}] ({item['concept_id']})"
        )
    print(str(payload["note"]))


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    if not args.path.is_file():
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 2
    try:
        profile = resolve_profile(args)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.kind == "safety" and profile in {"clear", "natural"}:
        print("error: safety text requires controlled or strict-ste profile", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    lines = visible_lines(text)
    detected_language = detect_language(lines)
    language = "en" if args.language == "en" else detected_language

    if args.language == "auto" and detected_language in {
        "unsupported",
        "mixed-unsupported",
    }:
        payload: dict[str, object] = {
            "path": str(args.path),
            "kind": args.kind,
            "profile_requested": args.profile,
            "profile": profile,
            "strict": profile == "strict-ste",
            "language_requested": args.language,
            "language": detected_language,
            "language_detection": "unicode-script-heuristic",
            "analysis_status": "unsupported",
            "outcome": "unsupported",
            "counts_are_heuristic": True,
            "sentences_checked": 0,
            "summary": {"hard": 0, "warning": 0},
            "active_concepts": [],
            "findings": [],
            "note": "Deterministic grammar and pattern checks currently support English only.",
        }
        emit(payload, args.format)
        return 4

    skill_root = Path(__file__).resolve().parents[1]
    rules = load_slop_patterns(skill_root)
    findings = add_line_findings(lines, rules, profile)
    structure_findings, sentences = add_structure_findings(lines, args.kind, profile)
    findings.extend(structure_findings)
    findings.sort(key=lambda item: (item.line, item.severity != "hard", item.code))

    hard_count = sum(item.severity == "hard" for item in findings)
    warning_count = sum(item.severity == "warning" for item in findings)
    if hard_count:
        outcome = "changes-required"
    elif warning_count:
        outcome = "review"
    else:
        outcome = "no-change-candidate"
    analysis_status = "no-prose" if detected_language == "unknown" else "complete"
    payload = {
        "path": str(args.path),
        "kind": args.kind,
        "profile_requested": args.profile,
        "profile": profile,
        "strict": profile == "strict-ste",
        "language_requested": args.language,
        "language": language,
        "language_detection": "unicode-script-heuristic",
        "analysis_status": analysis_status,
        "outcome": outcome,
        "counts_are_heuristic": True,
        "sentences_checked": len(sentences),
        "summary": {"hard": hard_count, "warning": warning_count},
        "active_concepts": sorted({item.concept_id for item in findings}),
        "findings": [asdict(item) for item in findings],
        "note": (
            "Counts, grammar, cadence, and pattern findings are heuristic; "
            "manual meaning review remains required."
        ),
    }
    emit(payload, args.format)

    if hard_count:
        return 2
    if warning_count and args.fail_on_warning:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
