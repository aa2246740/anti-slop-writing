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

- sentence-length distribution, paragraph boundaries, and openings;
- preferred vocabulary outside protected terminology;
- punctuation, transitions, contractions, and degree of explicitness;
- recurring rhetorical structures, abstraction-to-scene shifts, and deliberate
  irregularities;
- permissions the sample actually demonstrates, such as questions, metaphor,
  humor, direct address, fragments, or a withheld conclusion.

Let a qualified sample override generic style signals. Do not infer or add the
author's beliefs, emotions, experiences, demographic identity, or factual
knowledge. Do not manufacture a personal anecdote, opinion, or quirk to make
neutral source material sound human. A different genre is support material,
not a voice template.

## Done check

The sample is qualified, every transferred habit and rhetorical permission is
observable in that sample, and every personal claim remains traceable to the
user or source. The rewrite adds no unsupported stance, experience, or
biographical detail. If qualification fails, the run explicitly falls back to
`clear-natural`.
