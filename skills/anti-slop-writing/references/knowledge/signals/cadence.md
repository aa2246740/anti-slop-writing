---
type: Review Signal Set
title: Cadence naturalness signals
description: Review clipped runs, repeated openings, and forced rhetorical symmetry.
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
  - id: humanizer-146
    resource: https://github.com/blader/humanizer/issues/146
    title: Subjectless fragments as humanizing overcorrection
    author: blader/humanizer community
    last_modified: 2026-07-22
  - id: humanizer-206
    resource: https://github.com/blader/humanizer/issues/206
    title: Repeated sentence starters proposal
    author: blader/humanizer community
    last_modified: 2026-08-03
implementation_ids: [CADENCE-STACCATO-RUN, CADENCE-REPEATED-OPENING]
tags: [naturalness, cadence, rhythm]
---

# Cadence naturalness signals

## Staccato run

Review three or more adjacent very short sentences in descriptive or general
technical prose. Connect or vary them when the clipped rhythm manufactures
urgency or emphasis. Preserve deliberate punchlines, UI text, headings, poetry,
and short operational steps.

## Repeated sentence openings

Review three or more adjacent sentences with the same opening. Vary structure
when repetition is accidental. Preserve anaphora and controlled repetition that
keeps a technical actor or action unmistakable.

## Forced triads and false ranges

Remove a third item added only for symmetry, and replace `from X to Y` when X
and Y are examples rather than endpoints of a real scale. Preserve genuine
three-part models, exhaustive lists, and bounded ranges.

This signal is semantic-only in the first release because a deterministic
comma or `from ... to ...` rule would create too many false positives.

## Done check

Cadence varies for a reason, deliberate repetition survives, and no edit trades
technical clarity for cosmetic variety.
