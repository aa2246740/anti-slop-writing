---
type: Language Overlay
title: Material-led Chinese long-form nonfiction
description: Grounds Chinese long-form explanations in a source-bounded speaking position, load-bearing material, and live reader questions.
status: draft
stale_after: 2027-08-05
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T22:15:00+08:00
sources:
  - id: human-writing-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/SKILL.md
    title: human-writing skill
    author: KKKKhazix
    last_modified: 2026-08-05
  - id: human-writing-forum-prose-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/forum-prose.md
    title: human-writing Chinese long-form reference
    author: KKKKhazix
    last_modified: 2026-08-05
  - id: human-writing-revision-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/revision.md
    title: human-writing revision reference
    author: KKKKhazix
    last_modified: 2026-08-05
tags: [chinese, long-form, nonfiction, material, voice, movement]
---

# Material-led Chinese long-form nonfiction

The positive target is **positioned movement**: a source-bounded speaker leads
the reader through enough concrete material to earn the article's length, and
each turn answers the question created by the preceding material. This overlay
adds Chinese long-form planning and revision behavior. It does not create a
persona or authorize fictional experience.

## Applicability

Load this overlay only for Chinese or Chinese-dominant mixed-language,
whole-document nonfiction such as an educational article, conceptual
explanation, industry or technology interpretation, blog post, or forum-style
long answer.

Keep it inactive for English-only work, procedures, safety instructions,
reference entries, short answers, local sentence edits, fiction, or dialogue.
An author-voice request still requires the qualified sample specified by
[`profiles/author-voice`](../profiles/author-voice.md).

## Establish the speaking position

Before outlining, record three things:

| Field | Required answer |
|---|---|
| Access | Which supplied material or qualified source lets this text know what it says? |
| Owned judgment | Which conclusion or emphasis follows from that material, and why does it matter for this reader now? |
| Limit | Which part is a source claim, secondary account, inference, disputed point, or unknown? |

Voice comes from selection, knowledge, and judgment. First-person wording,
colloquialisms, jokes, and strong opinions cannot substitute for this position.
Use a neutral informed explainer when the material supports knowledge but not
personal experience or a personal stake.

## Match scope to material

Inventory distinct material units before choosing article length or section
count. A material unit can be a sourced fact, observed process, case,
comparison, quotation, data point, supplied experience, or concrete constraint.
An inference, paraphrase, or predicted consequence does not become new material
because it occupies another paragraph.

For each unit, record its epistemic status, provenance, relationship to other
units, claim boundary, and reader job in the existing evidence-role ledger.
Use these statuses when applicable: `direct evidence`, `source or actor claim`,
`secondary account`, `inference`, and `unknown`.

Before drafting, assign the material IDs to every proposed top-level section.
A section with no distinct material remains in the plan only when one named
logical operation is indispensable to understand named later material. Record
that operation and dependency in the same section row.

Material IDs identify traceable facts, cases, comparisons, observations,
quotations, data, supplied experience, or concrete constraints. A writing
defect, topic, reader question, intended takeaway, section function, or desired
tone cannot satisfy the binding gate. When a later section reuses a material
ID, name the new operation it performs on that material: test, transfer,
counterexample, scale change, or consequential boundary. Restatement and
generalization alone do not create another supported section.

The requested scope is justified when each major turn has distinct material or
an indispensable prerequisite that makes later material intelligible. There is
no universal material count or Chinese-character ratio. When the material
cannot bear the requested scope, obtain authorized evidence, ask a compact set
of load-bearing questions, or deliver the smaller supported artifact.

For a public fact-based topic, model recall can suggest research questions but
does not supply traceable long-form material. When the user has not supplied a
material base, research qualified sources where tools and authority permit. A
clearly marked hypothetical can make one relationship easier to see; it remains
an illustration rather than factual evidence and does not multiply into several
material units.

Never upgrade a screenshot into a completed workflow, chronology into cause,
a record into motive, or a supplied observation into personal experience.
Concrete detail must be both traceable and load-bearing: it changes the
reader's model, inference, scale, or decision.

## Choose one dominant movement

Select one dominant shape and record it in the control sheet:

- **Case-led explanation** follows a supported or clearly hypothetical case
  until its mechanism becomes visible, then transfers the model or reaches its
  boundary.
- **Claim-led argument** states one owned judgment, develops the evidence and
  counterpressure that qualify it, then lands its consequence.
- **Process walkthrough** follows a real sequence when the reader outcome is
  an action or reproducible method.
- **Comparison** applies one stable question to genuinely parallel cases or
  options when the reader outcome is a distinction or decision.

Other modes can support the dominant shape. Keep them subordinate to the same
core question and material path. For a conceptual explanation built around a
concrete case, prefer the case-led shape.

## Let pressure and questions determine the order

Choose an opening pressure that the material can support: a specific problem,
observable situation, consequential choice, unresolved contradiction, or
direct judgment. When no concrete scene is sourced, begin with the claim or
question instead of inventing an anecdote.

Add these answers to each active row of the existing argument spine:

1. What is the reader asking at this point?
2. Which material changes that question or makes an answer possible?
3. What inference is now justified, and where does it stop?
4. What new question, consequence, or decision makes the next move timely?

Definitions, background, methods, examples, qualifications, and applications
appear where the reader needs them. They do not have fixed positions. A
digression earns its return by bringing back evidence, scale, a counterexample,
or a distinction that changes the main judgment.

Headings support navigation across genuine changes in question or mode. Let the
selected dominant movement and its dependencies determine the article's shape.
Develop the narrowest connected path that completes the reader outcome; a
publishable explanation can leave neighboring questions for another article.

Take the terminal job from the request. When the request asks only for a
conceptual article, prefer a precise change in understanding or judgment. Add
retrieval steps, an exercise, or an action plan only when the requested outcome
requires the reader to perform the method. Article length by itself does not
authorize an extra terminal job.

## Use native Chinese information flow

Make the grammatical trunk easy to reach. When a long frame, condition, or
modifier delays the sentence's center, bring the actor or topic and its main
action forward, then attach time, cause, condition, source, and qualification
where their scope stays clear.

Let a sentence pick up a recently introduced person, object, action, result, or
question. Omit a repeated subject when only one referent is possible; restore
the noun when several candidates compete. Repeat a stable key term rather than
rotate synonyms that appear to introduce new concepts.

Use a connective when it names a relation the reader could otherwise miss.
When entity continuity and order already make the relation clear, ordinary
juxtaposition can carry it. Paragraph length and sentence length follow the
density of the material and the work being done, not a target pattern.

After a concrete action, detail, quotation, or example has made the intended
inference recoverable, add explanation only when it protects a necessary
cause, boundary, or decision. This leaves the reader room to complete an
obvious step without hiding load-bearing logic.

## Land the judgment once

State the supported judgment in positive form and place its reasons next to
it. Use a correction or reveal only when the material contains a real prior
belief, competing explanation, or consequential boundary; review repeated
instances through [`signals/cadence`](cadence.md).

End when the opening pressure has changed into an answer, consequence, choice,
or honest unresolved point. A return to the opening earns its place when the
reader now understands it differently. Record any additional terminal job in
the reader outcome before drafting it. Let the last material-bearing section
carry the close when it can; a separate conclusion must earn a distinct,
pre-authorized terminal job.

## Done check

The article has an evidenced speaking position and a scope its material can
bear. Every section and paragraph is supported by distinct material or a named
functional repeat, answers a live reader question, and creates a timely next
move. The material-to-section rows and dominant movement were recorded before
drafting; subordinate modes return to that material path. Chinese actor-action
structure, reference chains, and qualifications are recoverable without forced
uniformity. The ending completes one terminal job, and the prose adds no
invented experience or decorative specificity.
