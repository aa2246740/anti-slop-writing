---
type: Review Signal Set
title: Content naturalness signals
description: Review unsupported specificity, inflated significance, and vague attribution.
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
  - id: humanizer-187
    resource: https://github.com/blader/humanizer/issues/187
    title: Humanizer sometimes invents details while rewriting
    author: blader/humanizer community
    last_modified: 2026-07-22
implementation_ids: [SLOP-THROAT-CLEARING, SLOP-RAPID-LANDSCAPE, SLOP-AT-CORE, SLOP-DELVE, SLOP-TESTAMENT, SLOP-STANDS-SERVES, SLOP-PIVOTAL-ROLE, SLOP-GAME-CHANGER, SLOP-CUTTING-EDGE, SLOP-ABSTRACT-PRAISE, SLOP-VAGUE-MAGNITUDE, SLOP-VAGUE-ATTRIBUTION, SLOP-METAPHOR, SLOP-UNLOCK, SLOP-NAVIGATE-COMPLEXITY, SLOP-LEVERAGE, SLOP-FACILITATE, SLOP-ELEVATE-ENHANCE, SLOP-CAN-POTENTIALLY]
tags: [naturalness, content, evidence]
---

# Content naturalness signals

These are review signals, not authorship evidence. Wikipedia describes its list
as observations rather than rules and warns that visible signs may point to a
deeper problem. Diagnose that deeper problem before changing text.

## Source-bounded specificity

Keep vague input vague when no source supplies the missing detail. Ask for the
detail or write the plain supported statement. A concrete date, person, place,
quotation, cause, or measurement must come from the user or a named source.

False positives include supplied examples, fiction under explicit creative
authority, and details already present in protected source material.

## Significance inflation

Replace unsupported importance, novelty, praise, or sweeping historical meaning
with the actual property, action, comparison, or result. Preserve emphasis when
the source supports it or the document kind intentionally permits rhetoric.

An isolated adjective is not enough. In `clear` and `natural`, the checker
requires a configured cluster for generic inflation patterns.

## Vague attribution

Connect an attributed claim to a named source, or label it as unsupported or
uncertain. Do not turn `experts say` into a fabricated expert or citation.

False positives include a nearby citation that clearly supplies the actor and a
deliberately anonymized source whose anonymity is material and explained.

## Metaphor and concrete models

Keep a metaphor when it exposes structure, tension, scale, causality, or a
choice that the reader can reason with. Replace it when it only supplies mood,
prestige, or ornamental motion, or when it conflicts with the literal model.
The test is not whether the phrase is figurative; it is whether removing the
figure makes the explanation equally usable.

When a metaphor carries load, establish the relevant correspondence and its
boundary. Do not flatten a useful model into literal wording merely because a
word also appears in a review pattern.

## Done check

Every changed claim remains source-bounded, each removed emphasis or metaphor
lacked a supported function, each retained figure has a usable correspondence,
and each attribution is named or honestly qualified.
