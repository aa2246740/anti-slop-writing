---
type: Controlled Writing Rule Set
title: Descriptive writing
description: Structures descriptions as gradual, linked, single-topic information.
status: draft
stale_after: 2028-01-15
source_rule_ids: [6.1, 6.2, 6.3, 6.4, 6.5, 6.6]
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [description, paragraph, information-flow]
---

# Descriptive writing

These numbered controls adapt ASD-STE100 descriptive-writing rules. Their hard
word and sentence limits apply only to strict English STE. The controlled
profile treats them as English review thresholds. Clear, natural, and Chinese
routes use the semantic progression tests without inheriting the numeric caps.

Descriptions give information rather than commands. In strict English STE, do
not use the imperative form in descriptive text.

### 6.1

Introduce information gradually. Give one subject per sentence, establish it,
then add function, relation, behavior, limit, or consequence in later
sentences.

### 6.2

Reuse key words and key phrases to make the logic visible. Use a connector only
when it identifies addition, contrast, sequence, cause, or result. Do not rotate
synonyms for stylistic variety when they name the same concept.

### 6.3

In strict English STE, each descriptive sentence has at most 25 words. In the
controlled English profile, use 25 words as a review threshold and keep a longer
sentence only when it remains easier to understand than the split version. Do
not convert this word limit into a Chinese-character limit.

### 6.4

Group related information in paragraphs. Use an explicit topic sentence when
the document kind and reader need one; otherwise let a clear opening scene,
question, contrast, or continuation establish the paragraph's center. Add only
information that explains, qualifies, supports, or deliberately advances that
center.

### 6.5

Keep one coherent center in each paragraph. In strict or controlled technical
descriptions, reading the first sentence of each paragraph should usually
produce an accurate outline. In natural explanations, use the paragraph map:
the center can emerge through a deliberate setup when its function and handoff
are clear.

### 6.6

In strict English STE, use no more than six sentences in a paragraph. In
controlled English, six sentences is a review threshold. In clear, natural,
and Chinese prose, split only at a real topic, stage, relation, or mode change;
a count can recall a dense paragraph but cannot decide its boundary.

## Runtime checks

- Write the center and movement beside every sentence or discourse unit and
  paragraph.
- Read topic sentences as an outline when the selected route requires explicit
  topic sentences.
- Check that key terminology persists across adjacent sentences.
- Count English words and paragraph sentences only when their selected profile
  activates those thresholds.
- In strict English STE, remove an imperative that accidentally turns
  description into instruction.

## Done check

Every paragraph has a recoverable center; each sentence or discourse unit
supports, qualifies, or advances it; and each boundary occurs at a real change.
Every active strict limit passes, every controlled threshold is corrected or
dispositioned, and no English numeric rule is applied to Chinese prose.
