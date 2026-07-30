---
type: Controlled Writing Rule Set
title: Punctuation and STE word count
description: Applies allowed punctuation and the source standard's sentence-counting method.
status: draft
stale_after: 2028-01-15
source_rule_ids: [8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7]
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:55:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [punctuation, word-count, lists]
---

# Punctuation and STE word count

### 8.1

Use standard English punctuation except the semicolon. Replace a semicolon with
two sentences or a structurally clearer list.

### 8.2

Use a hyphen when words operate together as one semantic unit, including:

- a compound modifier before a noun;
- written compound numbers or fractions;
- a letter or number that describes shape or configuration;
- an established compound verb;
- a prefix-root boundary where adjacent vowels need separation.

A dash and a hyphen have different functions. Preserve an official technical
term's spelling.

### 8.3

Parentheses are permitted for:

- references;
- item identifiers;
- procedure-step identifiers;
- abbreviations;
- a combined singular/plural form;
- a short explanation;
- an alternative.

Use them only when the contained material has one of these clear functions.

### 8.4

In a vertical list, the colon ends the lead-in for word-count purposes. Count
the lead-in and each list item as separate sentences. Apply the 20-word
procedure limit or 25-word description limit to each.

### 8.5

Parenthetical text counts as one word in the surrounding sentence. Also count
the text inside the parentheses as a separate sentence and check its own
length. A parenthetical identifier or abbreviation counts as one word.

### 8.6

Count each of these as one word:

- a number;
- a number with its unit;
- an abbreviation, acronym, or initialism;
- an alphanumeric identifier;
- fixed quoted text or a formula;
- a title, heading, placard text, or label text;
- a proper name of a person, group, organization, or geopolitical entity.

Do not count numbering that only identifies a paragraph or work step.

### 8.7

Count a hyphenated word or correctly hyphenated unit as one word. Hyphenation
must remain semantically correct; it cannot be added solely to pass the limit.

## Runtime checks

- Search for semicolons.
- Review every added or removed hyphen for meaning.
- Classify every parenthetical span.
- For strict counts, annotate protected one-word units before counting.
- Count list lead-ins and list items separately.

The bundled linter approximates these rules and deliberately reports that its
count is heuristic.

## Done check

Punctuation carries an unambiguous relation, and every strict sentence count
uses the declared STE counting method rather than a plain whitespace count.
