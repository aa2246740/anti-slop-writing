---
type: Controlled Writing Rule Set
title: Writing practices and ambiguity controls
description: Reconstructs sentences, keeps word use literal, and controls recurring ambiguity.
status: draft
stale_after: 2028-01-15
source_rule_ids: [9.1, 9.2, 9.3, 9.4, GR-1, GR-2, GR-3, GR-4, GR-5, GR-6, GR-7, GR-8]
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:55:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [reconstruction, consistency, ambiguity]
---

# Writing practices and ambiguity controls

### 9.1

Use a different sentence construction when a direct word substitution would
change meaning, use the wrong part of speech, produce bad English, or leave the
sentence unclear.

Reconstruction can require new words, a direct verb, shorter sentences, removal
of duplicate information, a table or list, or a question to the technical
owner. Recheck the entire affected sentence after the change.

### 9.2

Use each approved word only in its permitted context, meaning, and part of
speech. Literal position words, movement words, limits, colors, and senses must
not become vague metaphors in strict mode.

### 9.3

Do not combine individually approved words into an unapproved phrasal verb with
a new idiomatic meaning. Use the direct verb that names the action. A small
number of dictionary-listed phrasal verbs remain valid only with their approved
meaning.

### 9.4

Use the same term and sentence pattern whenever the context and meaning are the
same. Variation is useful only when it marks a real difference.

The recommendations below are source recommendations, not formal STE rules.

### GR-1

Use `that` where it clearly marks the start of a subordinate clause, especially
after verbs such as `make sure`, `show`, and `recommend`.

### GR-2

Review every use of `with`. It can mean possession, accompaniment, assistance,
or instrument. Reconstruct the sentence when the reader could attach it to more
than one noun or action. Lead with the primary action verb rather than `use`
when naming a tool.

### GR-3

Use a pronoun only when it has one unmistakable referent. Repeat the noun when
two or more candidates are possible. In strict STE, use only approved
pronouns.

### GR-4

Make the referent and condition of `this` explicit. Prefer `this <noun>` or
repeat the condition when a bare `this` could refer to more than one event.

### GR-5

Check words that resemble a word in the writer's first language. Use the
English meaning that the context requires, not the look-alike meaning.

### GR-6

Write the English phrase instead of a Latin abbreviation. Use `for example`,
`that is`, or a direct finite list where needed.

### GR-7

Use inclusive, neutral terminology. Avoid gender-specific pronouns and labels
unless the domain context makes them technically necessary.

### GR-8

Use the possessive apostrophe only when its relationship is clear. When it can
confuse an international reader, reconstruct with `of` or another explicit
relation. Governing style directives decide the final form.

## Runtime checks

- For each replacement, compare meaning and part of speech before and after.
- Search for idiomatic verb-plus-particle combinations.
- Build a terminology and repeated-action consistency list.
- Review `that`, `with`, pronouns, bare `this`, Latin abbreviations, and
  possessives.
- Check inclusive wording without changing necessary technical distinctions.

## Done check

Every replacement preserves meaning, every idiom has a direct interpretation,
and recurring concepts and actions use stable language without ambiguous
pronouns or attachments.
