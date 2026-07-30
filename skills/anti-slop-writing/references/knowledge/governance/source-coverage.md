---
type: Research Synthesis
title: ASD-STE100 Issue 9 source coverage
description: Records the complete source review and maps every rule to one runtime concept.
status: draft
stale_after: 2028-01-15
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T10:00:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
  - id: ste-site
    resource: https://www.asd-ste100.org/about_STE.html
    title: About ASD-STE100
    author: ASD STEMG
tags: [coverage, provenance, maintenance]
---

# ASD-STE100 Issue 9 source coverage

## Source identity

- Title: `ASD-STE100 Simplified Technical English`
- Issue: `9`
- Date: `2025-01-15`
- Pages: `434`
- SHA-256:
  `d1f4ea9e7cd6e46b47aa9057209f99e78c0e9cfc4e27a5b07895b05c1a166431`
- Full-text extraction reviewed: `434/434` pages, `19,894` lines,
  `103,936` words.
- Visual review: title, copyright, rule, word-selection flowchart, and
  dictionary pages.

The source contains 53 formal rules in nine sections and eight general
recommendations. Its dictionary introduction reports 875 approved words and
1,274 selected non-approved words. The complete word list and source examples
remain in the official PDF and are not bundled here.

## Reviewed ranges

| Source area | Physical PDF pages | Runtime result |
|---|---:|---|
| Notices, changes, contents, index, introduction | 1–44 | Scope, source, and claim boundaries |
| Part 1: writing rules | 45–128 | Nine rule concepts |
| Part 2: dictionary introduction | 129–148 | Strict word-decision process |
| Part 2: word list | 149–434 | External strict-mode source |

## Promotion decisions

Promoted:

- stable rule semantics that change wording or structure;
- technical-term and dictionary decision processes;
- sentence and paragraph limits;
- safety-message structure;
- ambiguity checks;
- complete rule-to-concept coverage metadata.

Kept outside runtime OKF:

- the copyrighted full PDF and dictionary;
- change highlights, history, acknowledgments, and raw examples;
- project-specific abbreviations, units, formatting, technical nouns, and
  technical verbs;
- task facts, source text, and per-run findings.

## Single-source mapping

`data/rule-coverage.json` is the machine-readable map. Every source rule and
recommendation appears exactly once and points to one authoritative concept.

| Source section | Concept ID |
|---|---|
| 1 | `rules/words` |
| 2 | `rules/multi-word-nouns` |
| 3 | `rules/verbs` |
| 4 | `rules/sentences` |
| 5 | `rules/procedures` |
| 6 | `rules/descriptions` |
| 7 | `rules/safety` |
| 8 | `rules/punctuation-and-count` |
| 9 and GR | `rules/writing-practices` |

Run:

```bash
python3 scripts/validate_coverage.py
```

The validator proves ID completeness, uniqueness, target existence, and target
anchors. It does not prove that a paraphrase is linguistically equivalent to
the source.

## Refresh trigger

Refresh this synthesis when:

- the selected source issue or checksum changes;
- the official site publishes a newer issue;
- project policy needs a stricter interpretation;
- a rule mapping or operational paraphrase is challenged.

## Done check

Coverage is healthy when the source identity is current, all 61 IDs map once,
all target concepts validate, and strict-mode users can reach the complete
official dictionary without treating this synthesis as a substitute.
