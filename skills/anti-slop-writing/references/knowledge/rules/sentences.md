---
type: Controlled Writing Rule Set
title: Sentence structure
description: Keeps sentences complete, single-topic, connected, and unambiguous.
status: draft
stale_after: 2028-01-15
source_rule_ids: [4.1, 4.2, 4.3, 4.4, 4.5]
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:50:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [sentences, lists, clarity]
---

# Sentence structure

### 4.1

Write short, accurate sentences. Give a procedure as direct instructions. Give
a description one topic at a time and add related information gradually.

A sentence that says only that something is different, better, important, or
changed is incomplete unless it states the observable relation.

### 4.2

Keep every required sentence part. Do not shorten text by removing the subject,
verb, noun, article, or other word needed for interpretation. Write
contractions in full.

### 4.3

Use a vertical list when a sentence contains several parallel items or actions.

For a controlled list:

- end the lead-in with a colon;
- use a consistent marker;
- start each item with an uppercase letter;
- include an article when needed;
- end a full-sentence item with a period;
- omit a period from an incomplete item, except the final item;
- do not end items with commas or semicolons;
- keep all items grammatically connected to the lead-in;
- keep procedure items and description items in separate lists;
- repeat a safety command inside each item when omission could weaken it;
- avoid nested list structure when a flat item can express the same content.

Project formatting rules select the marker and numbering style.

### 4.4

Connect related sentences with an explicit, accurate relationship. Reuse key
terms and use simple connectors such as addition, contrast, sequence, or
result. A connector must state a real relation, not decorate a transition.

### 4.5

Use `a`, `an`, `the`, `this`, or `these` where the noun needs a determiner.
Omitting a determiner can change which item a reader selects.

Do not add an article to a general concept or before a proper identifier where
English usage excludes it. In a series, place articles so the scope of each
adjective remains clear.

## Runtime checks

- Assign one topic to every sentence.
- Expand contractions and fragments.
- Turn parallel complexity into a list with a complete lead-in.
- Check every connector for a named relation.
- Check determiners where their presence or position changes scope.

## Done check

Every sentence is complete, accurate, single-topic, and connected to its
context; every list has parallel, unambiguous items.
