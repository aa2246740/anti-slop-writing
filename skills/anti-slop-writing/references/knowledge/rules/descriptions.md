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

Descriptions give information rather than commands. In strict STE, do not use
the imperative form in descriptive text.

### 6.1

Introduce information gradually. Give one subject per sentence, establish it,
then add function, relation, behavior, limit, or consequence in later
sentences.

### 6.2

Reuse key words and key phrases to make the logic visible. Use a connector only
when it identifies addition, contrast, sequence, cause, or result. Do not rotate
synonyms for stylistic variety when they name the same concept.

### 6.3

In strict STE, each descriptive sentence has at most 25 words. In the controlled profile,
use 25 words as the review threshold and keep a longer sentence only when it
remains easier to understand than the split version.

### 6.4

Group related information in paragraphs. Start with a topic sentence, then add
only information that explains or develops that topic.

### 6.5

Keep one topic in each paragraph. Reading only the first sentence of every
paragraph should produce an accurate outline of the document.

### 6.6

Use no more than six sentences in a paragraph. Split a longer paragraph at the
next real topic or stage, not at an arbitrary sentence count.

## Runtime checks

- Write the topic beside every sentence and paragraph.
- Read topic sentences as an outline.
- Check that key terminology persists across adjacent sentences.
- Count words and paragraph sentences.
- Remove an imperative that accidentally turns description into instruction.

## Done check

The description develops one topic at a time, its topic-sentence outline is
accurate, and no paragraph exceeds six focused sentences.
