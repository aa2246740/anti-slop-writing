---
type: Controlled Writing Rule Set
title: Multi-word nouns
description: Keeps noun groups short and makes long official terms unambiguous.
status: draft
stale_after: 2028-01-15
source_rule_ids: [2.1, 2.2]
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:50:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [nouns, terminology, ambiguity]
---

# Multi-word nouns

### 2.1

Keep an ordinary multi-word noun to three words or fewer. When modifiers pile
up before the head noun, use prepositions or a clause to expose the
relationships.

Example pattern:

```text
Before: service account permission policy update
After: update to the permission policy for the service account
```

### 2.2

Do not silently rewrite a long technical noun that is official. Write the full
approved term at first use, then:

- bind it to a clear shorter term or an approved abbreviation; or
- use hyphens only where the connected words operate as one unit.

Keep an official hyphen. Do not add hyphens merely to disguise a chain of more
than three words. When the relationship remains unclear, explain the term and
use a shorter bound name.

## Runtime checks

- Underline the head noun and each modifier.
- For a group longer than three words, either reconstruct it or show its
  official-term status and shorter binding.
- Confirm that every hyphen marks a real semantic unit.
- Prefer the full term when a short abbreviation would make the text harder to
  read.

## Done check

Every noun group is short and parseable, or is an official long term with an
explicitly bound short form or unambiguous internal grouping.
