---
type: Review Signal Set
title: Cadence naturalness signals
description: Review clipped runs, repeated openings, repeated correction or insight framing, and forced rhetorical symmetry.
status: draft
stale_after: 2027-08-04
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T14:56:22+08:00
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
  - id: humanizer-291
    resource: https://github.com/blader/humanizer/blob/523374dee72d67c7b2b5f858ea0094ffda49c3ac/SKILL.md
    title: Humanizer skill v2.9.1 negative parallelisms
    author: blader/humanizer contributors
    last_modified: 2026-07-22
  - id: human-writing-revision-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/revision.md
    title: human-writing revision reference
    author: KKKKhazix
    last_modified: 2026-08-05
implementation_ids: [CADENCE-STACCATO-RUN, CADENCE-REPEATED-OPENING, CADENCE-REPEATED-CORRECTIVE-FRAME, CADENCE-REPEATED-INSIGHT-SIGNPOST]
tags: [naturalness, cadence, rhythm]
---

# Cadence naturalness signals

The positive target is **functional rhythm**. Sentence and paragraph shape can
change when reader work changes. No fixed alternation, word count, or Chinese
character count defines natural prose.

Apply this Concept to a complete draft. Its named construction families are
retrieval cues for revision, not templates for generation and not a blacklist
of forbidden words or punctuation.

## Staccato run

Review three or more adjacent very short sentences or discourse units in
descriptive, explanatory, or general technical prose. Connect or vary them when
the clipped rhythm manufactures urgency or emphasis. Preserve deliberate
punchlines, UI text, headings, short operational steps, and a sequence whose
separate beats make the logic easier to follow.

## Repeated sentence openings

Review three or more adjacent units with the same grammatical or lexical
opening. Vary structure when repetition is accidental. Preserve anaphora and
controlled repetition that keeps a technical actor, topic, contrast, or action
unmistakable. In Chinese, compare meaningful opening phrases rather than the
first character or punctuation-delimited fragment.

## Repeated corrective framing

Review a cluster whose repeated rhetorical move is to evoke or assume one
position, deny it, then reveal a preferred answer. This includes literal
negation pairs such as `不是 X，而是 Y` and cross-sentence or synonym variants
that perform the same correction-and-reveal action.

One contrast can remove a real misconception. A cluster becomes mechanical
when the text keeps casting the reader as wrong and the narrator as the person
who reveals the answer. For each occurrence, name the actual misconception,
comparison, or boundary it resolves. When that job is absent or already done,
state the supported positive claim directly. Varying synonyms inside the same
corrective skeleton does not create rhetorical variety.

Three occurrences in one short article, section, or nearby paragraph group are
a review trigger, not an automatic deletion rule. Preserve deliberate
antithesis, legal exclusions, safety boundaries, and a sequence of genuinely
different alternatives.

Also review repeated insight signposts that manufacture the same reveal without
literal negation: an assumed reader belief followed by `其实`, a surface view
followed by `实则`, or a recurring claim that the answer is unexpectedly the
opposite. The deterministic checker can recall a conservative subset; semantic
review decides whether a real prior belief and distinct evidence justify each
turn.

## Repeated insight signposts

Review clusters that repeatedly announce a coming insight before stating it.
Chinese candidates include recurring moves equivalent to “this explains,”
“the real issue,” “the key point,” or “more importantly.” Keep a signpost when
it marks a real change in inference, scale, or decision. When the next sentence
contains an ordinary continuation, state that continuation without elevating
the narrator's discovery.

The checker recalls only a conservative surface subset and requires a cluster.
It cannot decide whether an insight is earned, and it does not make the matched
phrases forbidden.

## Forced triads and false ranges

Remove a third item added only for symmetry, and replace `from X to Y` when X
and Y are examples rather than endpoints of a real scale. Preserve genuine
three-part models, exhaustive lists, and bounded ranges.

This signal is semantic-only in the first release because a deterministic
comma or `from ... to ...` rule would create too many false positives.

For a long explanation, use the mode changes and reader jobs in
[`signals/explanatory-flow`](explanatory-flow.md) to judge pacing. A scene,
definition, list, example, qualification, and recap need not share a paragraph
shape.

## Done check

Every material rhythm change corresponds to a reader job or repairs an
identified obstruction. Every repeated construction family has distinct jobs
or is rewritten in direct positive form. Deliberate repetition and useful
unevenness survive; no edit trades technical clarity for cosmetic variety or
satisfies a numeric pattern for its own sake.
