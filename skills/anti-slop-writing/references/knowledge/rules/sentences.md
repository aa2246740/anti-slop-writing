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

These numbered controls adapt English ASD-STE100 rules. Chinese routes reuse
their semantic goals—complete propositions, recoverable actors, clear
relations, and scannable lists—through the Chinese overlay in
[`quality/sentence-paragraph-coherence`](../quality/sentence-paragraph-coherence.md).

### 4.1

Write accurate sentences whose proposition hierarchy is easy to recover. Give
a procedure as direct instructions. Give a controlled description one topic at
a time and add related information gradually. A clear or natural explanation
can keep several propositions together when their cause, condition,
qualification, or contrast is clearer together than apart.

A sentence that says only that something is different, better, important, or
changed is incomplete unless it states the observable relation.

### 4.2

Keep every required sentence part. Do not shorten text by removing the subject,
verb, noun, article, or other word needed for interpretation. In strict or
controlled English, write contractions in full. Clear and natural English can
use ordinary contractions. Chinese can omit a recoverable subject; restore it
only when the omission creates more than one plausible actor or topic.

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

For English, use `a`, `an`, `the`, `this`, or `these` where the noun needs a determiner.
Omitting a determiner can change which item a reader selects.

Do not add an article to a general concept or before a proper identifier where
English usage excludes it. In a series, place articles so the scope of each
adjective remains clear.

## Runtime checks

- Assign a main proposition and supporting relation to every sentence or
  discourse unit.
- Expand contractions when the English profile requires it; repair only
  fragments that obscure the proposition or actor.
- Turn parallel complexity into a list with a complete lead-in.
- Check every connector for a named relation.
- In English, check determiners where their presence or position changes scope.
- In Chinese, check zero subjects, paired connectives, and implicit relations.

## Done check

Every sentence or discourse unit is accurate, has a recoverable main
proposition and reference chain, and connects to its context through a real
relation or deliberate boundary. Every active English surface rule passes, and
every list has parallel, unambiguous items.
