---
type: Invariant
title: Sentence and paragraph coherence
description: Requires bilingual proposition, reference, relation, progression, and boundary accountability.
status: draft
stale_after: 2027-08-05
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T18:30:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
  - id: rst-1988
    resource: https://doi.org/10.1515/text.1.1988.8.3.243
    title: Rhetorical Structure Theory - Toward a functional theory of text organization
    author: William C. Mann and Sandra A. Thompson
    last_modified: 1988
  - id: centering-1995
    resource: https://aclanthology.org/J95-2003/
    title: Centering - A Framework for Modeling the Local Coherence of Discourse
    author: Barbara J. Grosz, Aravind K. Joshi, and Scott Weinstein
    last_modified: 1995
  - id: entity-grid-2008
    resource: https://aclanthology.org/J08-1001/
    title: Modeling Local Coherence - An Entity-Based Approach
    author: Regina Barzilay and Mirella Lapata
    last_modified: 2008
  - id: texttiling-1997
    resource: https://aclanthology.org/J97-1003/
    title: TextTiling - Segmenting Text into Multi-paragraph Subtopic Passages
    author: Marti A. Hearst
    last_modified: 1997
  - id: pdtb-3
    resource: https://catalog.ldc.upenn.edu/LDC2019T05
    title: Penn Discourse Treebank Version 3.0
    author: The Penn Discourse Treebank Group
    last_modified: 2019
  - id: unicode-uax29
    resource: https://www.unicode.org/reports/tr29/
    title: Unicode Standard Annex 29 - Unicode Text Segmentation
    author: Unicode Consortium
  - id: cuhk-dtbc-2014
    resource: https://aclanthology.org/L14-1246/
    title: The CUHK Discourse TreeBank for Chinese
    author: Lanjun Zhou, Binyang Li, Zhongyu Wei, and Kam-Fai Wong
    last_modified: 2014
  - id: gcdt-2022
    resource: https://aclanthology.org/2022.aacl-short.47/
    title: GCDT - A Chinese RST Treebank for Multigenre and Multilingual Discourse Parsing
    author: Siyao Peng, Yang Janet Liu, and Amir Zeldes
    last_modified: 2022
tags: [bilingual, sentence, paragraph, coherence, progression]
---

# Sentence and paragraph coherence

The positive target is **movement**: each retained unit either changes the
reader's model or performs a named function that helps the reader use it.
Length, punctuation, and a transition word are evidence candidates, not
movement.

## Applicability and audit scale

Load this Concept for descriptions, explanations, and general technical prose,
or whenever sentence flow, paragraph flow, repetition, or naturalness is a
named defect.

- For Write or a whole-document or multi-section Rewrite outside the
  `chinese-editorial` workflow, map
  every output sentence or Chinese discourse unit and every paragraph.
- For a Chinese editorial Write or whole-document or multi-section Rewrite, do
  not pre-map future
  sentences or paragraphs. Use the editorial ledger's rolling cursor while
  drafting. After the complete prose-first draft exists, audit every paragraph
  with the paragraph fields below and map sentence or discourse units only in
  passages with a named reference, relation, load, or movement defect.
- For a targeted Rewrite, map each changed sentence, its immediate neighbors,
  and every touched paragraph.
- For Audit, map the full requested scope when coherence is under review.

Unchanged protected quotations, code, labels, and reference entries can be
grouped rather than analyzed as prose.

## Sentence or discourse-unit map

For each unit in scope, answer:

| Field | Required answer |
|---|---|
| Job | What should the reader newly understand, decide, believe, or do? |
| Main proposition | What is the central claim, action, condition, or question? Which other propositions support or qualify it? |
| Entities | Which actors, objects, and concepts are introduced, continued, or omitted? Can every pronoun or zero subject be recovered? |
| Relation | Cause, result, condition, contrast, elaboration, evidence, example, sequence, background, recap, or deliberate boundary? |
| Movement | What new fact, relationship, limit, inference, or action appears? If information repeats, what retrieval, safety, emphasis, or rhetorical job earns it? |
| Load | Does clause attachment, distance, scope, or an insertion force rereading? |
| Decision | Keep, split, merge, move, rewrite, or delete, with a reason. |

A sentence can contain more than one proposition when their hierarchy remains
clear. Split it when independent claims compete or a condition, cause, scope,
or qualification becomes easier to misread after the split point.

## Paragraph map

For each paragraph in scope, answer:

| Field | Required answer |
|---|---|
| Reader job and nucleus | What changes for the reader, and which proposition is the paragraph's center? |
| Relation coverage | How does every other sentence support, qualify, contrast with, exemplify, or continue the nucleus? |
| Entity chain | Which concepts remain active, and where does the focus deliberately change? |
| Progression | What does each sentence add or do? Which apparent repetition has a named function? |
| Handoff | What does this paragraph take from the previous one, and why must the next move occur now? |
| Boundary | Does the paragraph begin and end at a real topic, stage, or mode change? |
| Deletion loss and decision | What useful content or relationship disappears, and should the paragraph stay, merge, move, split, or go? |

A topic sentence is useful when the genre needs an explicit frame; it is not a
universal first-sentence template. A paragraph count or length threshold can
recall overload, but the paragraph map decides whether a boundary is sound.

## Language overlays

The semantic fields above are shared by English and Chinese. Surface rules are
not.

### English

Check clause attachment, determiner scope, pronoun antecedents, and the selected
profile's sentence controls. Apply ASD-STE100 word and length rules only in the
controlled or strict English routes that activate them.

### Chinese

Segment propositions or elementary discourse units by meaning and syntax, not
by spaces or commas alone. Review paired or discontinuous connectives, implicit
relations, topic shifts, and omitted subjects. When a long opening frame or
modifier hides the grammatical trunk, bring the actor or topic and its main
action forward, then attach time, cause, condition, source, and qualification
where their scope stays clear. Let the next unit pick up a recently introduced
entity, action, result, or question. Restore a subject or noun only when the
intended referent is not uniquely recoverable. Use no universal English-word
or Chinese-character limit.

When the run has already selected the `chinese-editorial` workflow, use
[`signals/chinese-longform`](../signals/chinese-longform.md) for its fuller
material, speaking-position, and live-question behavior. Chinese language alone
does not activate that workflow.

### Mixed prose

Protect code, identifiers, product names, UI labels, and quotations. Select the
overlay of the surrounding prose for each span and audit the handoff where the
language changes.

## Evidence boundary

Sentence segmentation, counts, repeated openings, entity candidates, and
lexical similarity can locate review candidates. Proposition boundaries,
reference resolution, discourse relations, movement, and deletion loss remain
model or human judgments. Neither layer identifies an AI author.

## Done check

Every in-scope unit has all map fields answered. Every retained sentence has a
recoverable reference chain, a real relation or deliberate boundary, and
movement or a named functional repeat. Every retained paragraph has a nucleus,
covered relations, a coherent handoff, and stated deletion loss. All split,
merge, move, rewrite, and delete decisions preserve the meaning lock.
