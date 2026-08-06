---
type: Checklist
title: Anti-slop quality gates
description: Project-policy gates that make each sentence specific, useful, and supportable.
status: draft
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T14:56:22+08:00
tags: [anti-slop, audit, quality]
---

# Anti-slop quality gates

These gates are project policy derived from controlled-writing principles. They
are not additional ASD-STE100 rules.

## G1 — Information yield

Each sentence supplies a fact, action, condition, limit, decision, reason,
consequence, necessary example, or accurate relationship. Remove or integrate a
sentence that only announces, praises, or repeats. Keep a transition or
repetition when it names a needed relation or performs retrieval, safety,
emphasis, pacing, or another recorded reader job.

## G2 — Observable claims

Replace broad praise with an observable property, comparison, or result. When
evidence is absent, remove the claim or label it as an open hypothesis. Never
invent a measurement to make prose sound specific.

Examples of claims that need evidence or a defined meaning include `robust`,
`seamless`, `transformative`, `comprehensive`, `significant`, and
`state-of-the-art`.

## G3 — Direct actors and actions

Name who or what acts when responsibility, sequence, permission, or execution
depends on the actor. Prefer a direct verb when an abstract action noun hides
the action. Passive voice remains valid when the actor is unknown, irrelevant,
already established, or intentionally backgrounded.

## G4 — Bounded scope

State the audience, system, time, environment, or condition that bounds a claim.
Avoid universal claims when the evidence covers only one case.

## G5 — Stable terminology

Use one technical name for one concept. Allow pronouns and syntactic variation
when the referent remains unmistakable. A synonym that appears to introduce a
new technical distinction increases reading cost.

## G6 — Structural economy

Give the reader a stable center, then let a sentence or paragraph develop
closely related ideas when their hierarchy is clear. Use a list when it is
easier to scan, not merely because three items exist. Apply the sentence and
paragraph map in
[`quality/sentence-paragraph-coherence`](sentence-paragraph-coherence.md). For a
whole or multi-section document, also apply the contribution map and deletion
test in [`signals/discourse`](../signals/discourse.md). In the Chinese editorial
workflow, apply these maps retrospectively after a prose-first draft; use the
rolling cursor rather than a future section plan during drafting. This gate passes only
when every retained unit has a distinct job or a named functional repeat, and
terminal sections do not compete to close the same core question.

## G7 — Honest confidence

Separate fact, inference, recommendation, and uncertainty. Do not use certainty
or polished tone to hide missing evidence. When the evidence-role ledger is
active, record whether a claim rests on direct evidence, a source or actor
claim, a secondary account, an inference, or an unknown; the prose cannot state
more confidence than that status permits.

## G8 — Reader outcome

A procedure enables the correct action. A description enables an accurate
mental model. An explanation enables the reader to state the model, apply it to
a new case, and name its important boundary. It distinguishes a plausible
alternative only when that confusion affects the reader's task; it does not
invent a misconception to manufacture contrast. A safety instruction identifies
the action or condition, the risk, and the consequence. If the reader outcome
is unclear, the text is not done.

## Done check

Apply each gate through the selected profile. Every gate is pass, corrected,
not applicable with a reason, or blocked by a named missing fact. A linter
warning is evidence for review, not the decision.
