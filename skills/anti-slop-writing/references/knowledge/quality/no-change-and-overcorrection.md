---
type: Invariant
title: No-change and overcorrection gate
description: Require a named reader-facing defect before editing and audit every change for loss.
status: draft
stale_after: 2027-08-04
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: humanizer-93
    resource: https://github.com/blader/humanizer/issues/93
    title: AI-iness density and overcorrection proposal
    author: blader/humanizer community
    last_modified: 2026-07-22
  - id: humanizer-146
    resource: https://github.com/blader/humanizer/issues/146
    title: Subjectless fragments as humanizing overcorrection
    author: blader/humanizer community
    last_modified: 2026-07-22
  - id: humanizer-172
    resource: https://github.com/blader/humanizer/issues/172
    title: Human-first light editing proposal
    author: blader/humanizer community
    last_modified: 2026-07-22
tags: [no-change, overcorrection, invariant]
---

# No-change and overcorrection gate

## Entry gate

Before editing, name the defect and the reader outcome it harms. A detector
score, isolated punctuation mark, formal word, or preference for visible change
does not satisfy this gate. If no defect survives contextual review, return the
source unchanged.

## Minimal transformation

Change the smallest span that resolves the named defect. Keep deliberate
irregularity, mixed register, precise unusual detail, qualified uncertainty,
and author-specific syntax unless they cause the problem.

## Dual audit

After editing, check both directions:

1. Residue: Which named defect remains, and what evidence shows it?
2. Overcorrection: Which fact, qualification, relation, stance, voice habit, or
   useful irregularity was removed or introduced?

Undo a change that has no defensible reader benefit or that creates a larger
loss. Do not add a second rewrite merely to make the transformation more visible.

## Done check

Every changed span maps to one named defect, the source can remain unchanged,
and the dual audit finds no unsupported fact, stance, or avoidable voice loss.
