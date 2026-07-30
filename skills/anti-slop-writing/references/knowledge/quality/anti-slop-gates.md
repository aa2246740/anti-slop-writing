---
type: Checklist
title: Anti-slop quality gates
description: Project-policy gates that make each sentence specific, useful, and supportable.
status: draft
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:45:00+08:00
tags: [anti-slop, audit, quality]
---

# Anti-slop quality gates

These gates are project policy derived from controlled-writing principles. They
are not additional ASD-STE100 rules.

## G1 — Information yield

Each sentence supplies a fact, action, condition, limit, decision, reason,
consequence, or necessary example. Remove a sentence that only announces,
praises, transitions, or repeats.

## G2 — Observable claims

Replace broad praise with an observable property, comparison, or result. When
evidence is absent, remove the claim or label it as an open hypothesis. Never
invent a measurement to make prose sound specific.

Examples of claims that need evidence or a defined meaning include `robust`,
`seamless`, `transformative`, `comprehensive`, `significant`, and
`state-of-the-art`.

## G3 — Direct actors and actions

Name who or what acts. Prefer a direct verb over an abstract action noun. A
reader should not have to infer who decides, changes, checks, sends, or owns the
result.

## G4 — Bounded scope

State the audience, system, time, environment, or condition that bounds a claim.
Avoid universal claims when the evidence covers only one case.

## G5 — Stable terminology

Use one name for one concept and one wording for a repeated action. A synonym
that adds no distinction increases reading cost.

## G6 — Structural economy

Give the topic directly. Keep one topic in each sentence and paragraph. Use a
list when parallel items or steps are easier to scan. Remove ornamental openings
and conclusions that add no decision or information.

## G7 — Honest confidence

Separate fact, inference, recommendation, and uncertainty. Do not use certainty
or polished tone to hide missing evidence.

## G8 — Reader outcome

A procedure enables the correct action. A description enables an accurate
mental model. A safety instruction identifies the action or condition, the
risk, and the consequence. If the reader outcome is unclear, the text is not
done.

## Done check

Every gate is pass, corrected, not applicable with a reason, or blocked by a
named missing fact. A linter warning is evidence for review, not the decision.
