---
type: Review Signal Set
title: Discourse naturalness signals
description: Review missing idea relationships and assistant or revision artifacts.
status: draft
stale_after: 2027-08-04
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: wiki-ai-signs
    resource: https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1367630835
    title: Wikipedia Signs of AI writing
    author: Wikipedia contributors
    last_modified: 2026-08-04T06:32:52Z
  - id: humanizer-199
    resource: https://github.com/blader/humanizer/issues/199
    title: Abrupt idea shifts proposal
    author: blader/humanizer community
    last_modified: 2026-08-01
implementation_ids: [SLOP-IN-CONCLUSION, SLOP-WHETHER-YOU, SLOP-CHATBOT-ARTIFACT, SLOP-DIFF-ANCHORED]
tags: [naturalness, discourse, cohesion]
---

# Discourse naturalness signals

## Abrupt topic shift

For each adjacent paragraph or section, state the real relation: continuation,
contrast, cause, result, sequence, example, scope change, or no relation. Add a
connector only when it names that relation. Reorder or split unrelated material
rather than covering the gap with a transition word.

False positives include deliberate section boundaries, reference entries,
timelines, and compact release notes whose headings already provide the relation.

## Artifact residue

Remove assistant-to-user language and revision commentary from a finished
document. State the current content directly.

Preserve revision language in changelogs, migration guides, reviews, and other
documents whose purpose is to describe a change. Preserve quoted examples of
assistant language as secondhand text.

## Done check

Every adjacent idea has an accurate relation or a deliberate boundary, and no
assistant or diff artifact remains outside a document kind that needs it.
