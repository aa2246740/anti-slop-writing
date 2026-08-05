---
type: Writing Profile
title: Author voice
description: Match observable habits from a qualified author sample without inventing identity or stance.
status: draft
stale_after: 2027-08-04
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: humanizer-291
    resource: https://github.com/blader/humanizer/blob/523374dee72d67c7b2b5f858ea0094ffda49c3ac/SKILL.md
    title: Humanizer skill v2.9.1 voice calibration
    author: blader/humanizer contributors
    last_modified: 2026-07-22
  - id: humanizer-172
    resource: https://github.com/blader/humanizer/issues/172
    title: Human-first light editing proposal
    author: blader/humanizer community
    last_modified: 2026-07-22
tags: [profile, author-voice, calibration]
---

# Author voice

Use this profile only when the user supplies a sample from the same author,
language, and comparable document kind. Otherwise, use
[`clear-natural`](clear-natural.md).

## Calibration

Record observable habits only:

- sentence-length distribution and paragraph openings;
- preferred vocabulary outside protected terminology;
- punctuation, transitions, contractions, and degree of explicitness;
- recurring rhetorical structures and deliberate irregularities.

Let a qualified sample override generic style signals. Do not infer or add the
author's beliefs, emotions, experiences, demographic identity, or factual
knowledge. A different genre is support material, not a voice template.

## Done check

The sample is qualified, each matched habit is observable in that sample, and
the rewrite adds no unsupported stance or biographical detail. If qualification
fails, the run explicitly falls back to `clear-natural`.
