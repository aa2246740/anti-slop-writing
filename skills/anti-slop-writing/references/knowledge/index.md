---
okf_version: "0.2"
---

# Fidelity-first writing knowledge

Concept IDs are paths relative to this directory without `.md`.

## Core route

Every run loads:

1. [`foundation/fit-and-modes`](foundation/fit-and-modes.md)
2. [`quality/meaning-lock`](quality/meaning-lock.md)
3. [`quality/no-change-and-overcorrection`](quality/no-change-and-overcorrection.md)

Add [`quality/anti-slop-gates`](quality/anti-slop-gates.md) for Audit and as a
post-draft final review for Write or Rewrite.

Routes have two phases. Read planning Concepts before mapping and drafting.
Read Concepts explicitly marked **post-draft** only after a complete first
draft exists; their surface examples and defect cues are revision inputs, not
generation prompts. The final route receipt includes both phases.

## Procedure or safety

Load [`profiles/controlled`](profiles/controlled.md) and
[`rules/procedures`](rules/procedures.md). Add [`rules/safety`](rules/safety.md)
when injury, death, damage, or another declared risk is in scope.

For English controlled or strict work, also load:

1. [`rules/words`](rules/words.md)
2. [`rules/multi-word-nouns`](rules/multi-word-nouns.md)
3. [`rules/verbs`](rules/verbs.md)
4. [`rules/sentences`](rules/sentences.md)
5. [`rules/punctuation-and-count`](rules/punctuation-and-count.md)
6. [`rules/writing-practices`](rules/writing-practices.md)

For Chinese, load
[`quality/sentence-paragraph-coherence`](quality/sentence-paragraph-coherence.md)
and use the language-neutral action, condition, sequence, terminology, and
safety semantics from the rule Concepts. English grammar, dictionary, and word
limits stay inactive.

## Description or general technical prose

Before drafting, load:

1. [`profiles/clear-natural`](profiles/clear-natural.md)
2. [`quality/sentence-paragraph-coherence`](quality/sentence-paragraph-coherence.md)

After a complete first draft, load
[`signals/content`](signals/content.md) and
[`signals/cadence`](signals/cadence.md) for post-draft review.

Add [`signals/discourse`](signals/discourse.md) for a whole document, multiple
sections, repetition, formulaic organization, weak flow, or competing endings.
Load an English controlled rule Concept only when its named terminology or
ambiguity issue is active.

## Explanation or educational article

Load the Description route. Then choose one long-form planning branch.

For English, controlled documents, and standard technical explanations, load
both [`signals/discourse`](signals/discourse.md) and
[`signals/explanatory-flow`](signals/explanatory-flow.md) before drafting. The
latter adds the argument spine; it does not replace document-level discourse
review.

For Chinese or Chinese-dominant editorial nonfiction, load
[`signals/chinese-longform`](signals/chinese-longform.md) as the primary
planning engine. This branch covers conceptual articles, educational essays,
blog or public-account articles, forum-style long answers, and readable
industry or technology interpretation. It replaces the pre-draft argument
spine and section-contribution map with a material gate, evidenced speaking
position, opening pressure, rolling local questions, and a stop condition.
Queue [`signals/discourse`](signals/discourse.md),
[`signals/chinese-longform-review`](signals/chinese-longform-review.md), and
[`signals/cadence`](signals/cadence.md) until a complete prose-first draft
exists.

When a Chinese technology or educational request matches both branches, route
by use rather than topic. Retrieval, stable reference, training, specification,
or implementation uses the standard branch. Interpretation, argument, a
situated account, or a sustained reading experience uses the editorial branch.
An explicit user outline or protected source organization overrides the
default.

A short local edit does not require either long-form branch unless its defect
activates one directly. Keep the Chinese editorial branch inactive for
English-only work, procedures, safety text, reference entries, fiction,
dialogue, and local edits.

## Author voice

Load the applicable Description or Explanation route plus
[`profiles/author-voice`](profiles/author-voice.md) only with a same-author,
same-language, comparable-genre sample. Otherwise stay in `clear-natural`.

## Strict STE

Load the applicable English controlled route plus
[`foundation/strict-source-mode`](foundation/strict-source-mode.md). The
official dictionary and approved project terminology are external and
mandatory for a conformance claim.

## Maintenance

- [`governance/source-coverage`](governance/source-coverage.md) — ASD-STE100
  inventory and rule mapping.
- [`log.md`](log.md) — newest-first bundle changes.
