---
type: Writing Profile
title: Clear natural prose
description: Preserve technical precision while allowing ordinary English rhythm and syntax.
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
  - id: humanizer-291
    resource: https://github.com/blader/humanizer/blob/523374dee72d67c7b2b5f858ea0094ffda49c3ac/SKILL.md
    title: Humanizer skill v2.9.1
    author: blader/humanizer contributors
    last_modified: 2026-07-22
tags: [profile, natural-prose, english]
---

# Clear natural prose

Use this profile by default for descriptions and general technical text. Its
target is accurate prose that reads naturally, not prose that merely avoids a
catalog of alleged AI markers.

## Target behavior

- Preserve every protected claim, token, modality, and unknown.
- Allow ordinary contractions, non-ambiguous semicolons, passive voice, and
  varied sentence length when they suit the audience.
- Vary syntax without rotating technical terms.
- Connect adjacent ideas with a real relation rather than a decorative
  transition.
- Keep deliberate emphasis, asides, and uneven rhythm when they help the text.
- Change no span unless a named defect affects meaning, clarity, flow, or fit.

Load [`signals/content`](../signals/content.md),
[`signals/discourse`](../signals/discourse.md), and
[`signals/cadence`](../signals/cadence.md). Treat isolated words and punctuation
as false-positive candidates. Prefer clusters and observable reader harm.

## Done check

The result preserves fidelity, improves a named defect, and passes the
no-change and overcorrection review. If no defect survives review, return the
source unchanged.
