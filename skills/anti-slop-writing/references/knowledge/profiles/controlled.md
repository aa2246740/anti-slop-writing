---
type: Writing Profile
title: Controlled English
description: Apply low-ambiguity terminology and structure without claiming strict STE.
status: draft
stale_after: 2028-01-15
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [profile, controlled-writing, english]
---

# Controlled English

Use this profile by default for procedures and safety text. It is also useful
for international readers, tightly governed terminology, and operational text
where repeatability matters more than stylistic variation.

## Target behavior

- Keep one stable term for each technical concept.
- Name actors when responsibility or execution depends on them.
- Put conditions before the actions they control.
- Prefer complete sentences, explicit relations, and direct actions.
- Treat contractions, semicolons, sentence length, passive voice, and `-ing`
  forms as review prompts in this profile.

Only `strict-ste` turns applicable source rules and thresholds into hard
findings. This profile does not claim ASD-STE100 conformance.

## Done check

The text is controlled when terminology, actors, conditions, and actions are
unambiguous, and every profile finding is corrected or accepted with a reason.
