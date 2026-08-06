---
type: Review Signal Set
title: Long-form explanatory flow
description: Builds a dependency-aware argument spine, reader-state transitions, evidence roles, and functional pacing.
status: draft
stale_after: 2027-08-05
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T14:56:22+08:00
sources:
  - id: matt-edit-article-2ab9580
    resource: https://github.com/mattpocock/skills/blob/2ab958093e83e0ec752e6c1c5932da465bf23e0c/skills/personal/edit-article/SKILL.md
    title: edit-article skill
    author: Matt Pocock
    last_modified: 2026-05-31
  - id: fs-first-principles
    resource: https://fs.blog/first-principles/
    title: What is First Principles Thinking?
    author: Farnam Street
    last_modified: 2026
  - id: rst-1988
    resource: https://doi.org/10.1515/text.1.1988.8.3.243
    title: Rhetorical Structure Theory - Toward a functional theory of text organization
    author: William C. Mann and Sandra A. Thompson
    last_modified: 1988
  - id: iso-24495-1
    resource: https://www.iso.org/standard/78907.html
    title: ISO 24495-1:2023 Plain language - Part 1 - Governing principles and guidelines
    author: International Organization for Standardization
    last_modified: 2023
tags: [explanation, long-form, argument, evidence, rhythm]
---

# Long-form explanatory flow

The positive target is a **spine**: the reader can move from a stated starting
point to a usable model without crossing an unstated prerequisite. The spine
is a planning and review model, not a fixed essay template.

## Applicability

Load this Concept for a whole or multi-section explanation, educational
article, conceptual guide, or general technical article. Short edits,
procedures, safety instructions, reference entries, and intentionally
narrative or persuasive work stay on their own routes.

## Argument spine

Build the spine before drafting or reordering sections:

| Field | Required answer |
|---|---|
| Node | Definition, claim, mechanism, evidence, example, counterexample, qualification, application, recap, or source note? |
| Reader enters with | What does the reader already know, assume, or ask? |
| Prerequisites | Which earlier nodes must be understood or trusted first? |
| Relation and evidence role | What relation connects this node, and what does its evidence establish or limit? |
| Reader leaves able to | What can the reader now understand, distinguish, decide, or do? |
| Unlocks and bridge | Which later node becomes possible, and why should it come next? |
| Decision | Keep, merge, move, split, rewrite, or delete. |

Order prerequisites before dependent claims unless an intentional preview,
question, scene, or delayed explanation gives the reader a named benefit.
Treat the dependency graph as a partial order: narrative tension, return,
parallel cases, and recap can depart from a literal topological sequence when
the spine records why.

Choose the smallest connected subgraph that completes the requested reader
outcome. Let evidence and prerequisites decide which node types appear. Keep
parallel material explicitly parallel and let each linear bridge unlock the
next needed node.

Show a proposed spine to the user only when reordering can change the thesis,
more than one materially different route is valid, or the intended sequence is
unknown. Otherwise record the spine internally and continue.

## Examples and evidence

A material example must expose a needed facet of the model. Record:

1. the facet or claim that the example must make usable;
2. the concrete scene, variable, or observation;
3. the inference the example supports;
4. the boundary it does not establish; and
5. the return link to the main principle.

Do not manufacture a mistaken conventional view merely to create a reveal.
Use contrast when the user, source, or reader task supplies a plausible
confusion that matters. After correcting it once, develop later claims through
definition, mechanism, example, consequence, or application unless a distinct
alternative must be separated.

Different examples can have different lengths and forms. Keep a shared
analytical operation, not a matching template or a fixed number of cases.

Classify each material source by epistemic status and reader role. Status can
be `direct evidence`, `source or actor claim`, `secondary account`, `inference`,
or `unknown`. Role can be `definition`, `mechanism`, `evidence`, `example`,
`counterexample`, `boundary`, `authority`, or `context`. A quotation or
prestigious name never carries an inference by itself; surrounding prose states
what follows and with what confidence.

## Functional pacing

Change mode when reader work changes: exposition can establish a model, a
scene can make an abstraction manipulable, a list can support scanning,
dialogue can enact pressure, and a recap can support retrieval. Preserve uneven
length, deliberate repetition, humor, rhetorical questions, and asides when
they perform such a job. A fixed alternation, paragraph size, or character cap
is not a pacing plan.

The same principle can return at a new scale when each return changes its job:
definition, demonstration, transfer, boundary, retrieval, or decision. A return
that changes only wording has no new movement.

## Source sufficiency and voice

Before drafting, identify the thesis, evidence, examples, claim boundaries, and
permitted author material. Match the intended scope to distinct material units
and the relationships they establish. If the material cannot support the
intended turns, obtain authorized evidence, ask for a missing load-bearing
fact, or narrow the artifact; do not turn additional inferences or paraphrases
into apparent source material. Personal experience, humor, conviction, and
biographical detail come from the user or a qualified source; neutral prose is
the fallback.

If the run has already selected the `chinese-editorial` workflow, use
[`signals/chinese-longform`](chinese-longform.md) instead of this pre-draft
spine. Do not activate it merely because a standard whole-document explanation
is Chinese.

## Terminal work

Judge endings by reader work, not headings. A synthesis, application, retrieval
recap, source list, and related-reading link can coexist when each has a
different function. Let the final node complete the core question or its
explicitly requested terminal job.

## Done check

Every retained node has an answered spine row and every dependency is satisfied
or deliberately delayed with a named reader benefit. Each material example and
source has a stated epistemic status, inferential role, and boundary. The scope
does not exceed its material base. Every section changes the reader's state,
every bridge explains why the next move occurs now, expressive variation
performs a reader job, and the final node completes one stated terminal job.
