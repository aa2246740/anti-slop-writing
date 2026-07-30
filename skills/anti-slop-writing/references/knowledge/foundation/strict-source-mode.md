---
type: Process
title: Strict source-assisted STE mode
description: Gates a strict ASD-STE100 review on the complete official source and project terminology.
status: draft
stale_after: 2028-01-15
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:45:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [strict-ste, source-gate, terminology]
---

# Strict source-assisted STE mode

Strict mode is a source-bound review, not a stronger prompt.

## Source gate

Before editing:

1. Obtain the official Issue 9 PDF or a newer user-selected issue.
2. Record its issue, date, location, and checksum.
3. Confirm that the complete writing rules and dictionary are readable.
4. Obtain the project glossary or terminology database for technical nouns and
   technical verbs.
5. Record other governing specifications, style guides, units, abbreviations,
   and formatting rules.

For the Issue 9 source used to create this skill, the expected SHA-256 is:

```text
d1f4ea9e7cd6e46b47aa9057209f99e78c0e9cfc4e27a5b07895b05c1a166431
```

A different checksum can be valid, but it must be identified and reviewed as a
different source state.

## Word decision

For every content word:

1. If it is in the official dictionary and approved, use only its approved part
   of speech, form, and meaning.
2. If it is in the dictionary but not approved, select an approved alternative
   that preserves the intended meaning.
3. Use word-for-word replacement only when meaning and part of speech both
   remain correct; otherwise reconstruct the sentence.
4. If it is absent from the dictionary, use it only when the official rules
   permit it as an approved project technical noun or technical verb.
5. Add accepted project terms to the terminology set with their category and
   meaning.

`scripts/source_lookup.py` can search a verified Issue 9 PDF. It is a lookup
aid, not a full checker.

## Rule decision

Apply all 53 rules and all applicable project directives. Use
[`governance/source-coverage`](../governance/source-coverage.md) to prove that
each rule has a routed operational home.

## Evidence

Retain:

- source identity and checksum;
- project terminology version;
- rule findings and dispositions;
- dictionary findings and dispositions;
- protected-text exceptions;
- unresolved technical questions;
- checker output, with manual decisions.

## Done check

Strict mode is complete only when every content word and every applicable rule
has evidence. Otherwise report `adapted controlled writing` or
`strict STE review incomplete`; do not claim conformance.
