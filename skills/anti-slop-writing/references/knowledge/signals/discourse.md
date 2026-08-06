---
type: Review Signal Set
title: Load-bearing discourse and organization
description: Audit section contribution, idea relationships, structural reuse, and competing endings.
status: draft
stale_after: 2027-08-05
generated:
  by: openai-codex/2026-08-05
  at: 2026-08-05T14:56:22+08:00
sources:
  - id: wiki-ai-signs
    resource: https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1367630835
    title: Wikipedia Signs of AI writing
    author: Wikipedia contributors
    last_modified: 2026-08-04T06:32:52Z
  - id: humanizer-199
    resource: https://github.com/blader/humanizer/issues/199
    title: Abrupt idea shifts proposal
    author: blader/humanizer community
    last_modified: 2026-08-01
  - id: rst-1988
    resource: https://doi.org/10.1515/text.1.1988.8.3.243
    title: Rhetorical Structure Theory - Toward a functional theory of text organization
    author: William C. Mann and Sandra A. Thompson
    last_modified: 1988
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
  - id: unicode-uax29
    resource: https://www.unicode.org/reports/tr29/
    title: Unicode Standard Annex 29 - Unicode Text Segmentation
    author: Unicode Consortium
  - id: iso-24495-1
    resource: https://www.iso.org/standard/78907.html
    title: ISO 24495-1:2023 Plain language - Part 1 - Governing principles and guidelines
    author: International Organization for Standardization
    last_modified: 2023
implementation_ids: [DOC-EMPTY-HEADING, DOC-HEADING-LEVEL-JUMP, DOC-EMPTY-SECTION, DOC-DUPLICATE-HEADING, DOC-EXACT-DUPLICATE-BLOCK, DOC-EXACT-DUPLICATE-SECTION, DOC-NEAR-SURFACE-SECTION, DOC-REPEATED-SECTION-SHAPE, DOC-MULTIPLE-ENDING-CANDIDATES, DOC-INTERNAL-PROCESS-RESIDUE, SLOP-IN-CONCLUSION, SLOP-WHETHER-YOU, SLOP-CHATBOT-ARTIFACT, SLOP-DIFF-ANCHORED]
tags: [naturalness, discourse, organization, cohesion]
---

# Load-bearing discourse and organization

The positive target is **load-bearing**. Every retained section has a distinct
reader-facing job. Its existence is not justified by a heading, a template, or
smooth phrasing.

## Evidence boundary

Keep three layers separate:

1. **Document structure** can be inspected across writing systems without
   understanding the language: Markdown heading hierarchy, empty sections,
   exact reuse, character-level near reuse, repeated block shapes, and explicit
   ending-like headings. These are reproducible review candidates, not an AI
   score.
2. **Language diagnostics** need language-aware sentence, discourse-unit,
   entity, or syntax handling. Unicode supplies default text boundaries but
   explicitly allows tailoring; methods such as TextTiling and entity grids
   depend on tokenization or linguistic resources. The checker declares
   separate English and Chinese scopes. It does not run English word limits or
   opening rules under an all-language label.
3. **Contribution and coherence decisions** require model or human reasoning.
   Rhetorical Structure Theory is used here as a functional review vocabulary,
   not as an automatic parser or quality score.

ISO 24495-1 supplies the reader goal: information should be relevant, findable,
understandable, and usable. None of the three layers proves authorship.

## Section contribution map

For every section in a whole-document or multi-section task, record:

| Field | Required answer |
|---|---|
| Reader-facing job | What should the reader understand, decide, believe, or do here? |
| Core claim or nucleus | Which central idea does this section serve? |
| Relation, why now, and swap loss | Continuation, evidence, elaboration, cause, result, contrast, condition, example, background, recap, action, or a deliberate boundary. Why must it occur here, and what breaks if it trades places with an adjacent non-parallel section? |
| Unique payload | The distinct claim, evidence, constraint, decision, action, necessary example, or necessary relationship introduced here. |
| Deletion loss | What useful and protected content disappears if the section is removed? |
| Decision | Keep, merge, move, or delete. |

A transition word does not establish a relation by itself. Name the real
relation first; add a connector only when the reader needs it stated. Use the
sentence and paragraph map in
[`quality/sentence-paragraph-coherence`](../quality/sentence-paragraph-coherence.md)
to verify local handoffs before accepting the section order.

## Deletion test

Delete or merge a section when removing it loses no distinct payload. Common
failures include:

- announcing a method that the preceding section already explains;
- converting earlier examples into a table without adding a comparison;
- restating the article's lesson as a checklist, exercise, and final maxim;
- adding a third parallel item only to complete a visible template.

A recap can be necessary in a long report, safety procedure, decision memo, or
learning document. Label its function as recap and identify the reader task it
serves. Repetition alone is not unique payload.

After a merge or deletion, rerun the meaning lock. A shorter document fails if
it loses a source, number, qualification, exception, required action, or
deliberate voice feature.

Use the swap test as a dependency check, not a universal demand for linearity.
Parallel cases, comparable options, reference cards, and procedures can have a
deliberately exchangeable shape. In a linear explanation, several exchangeable
topical sections often signal a survey template rather than reader-state
movement.

## One ending per core question

Prefer one terminal close for one core question or reader task. If two apparent
endings serve different jobs, name both jobs and move each action, caveat, or
reference to the section it supports. If they close the same nucleus, merge or
remove one.

Locate the earliest paragraph that already resolves the core question. Later
sections stay only when new material changes that answer or the reader requested
a separate terminal job. This catches an implicit action prompt or uplift even
when no ending-like heading is present.

A synthesis, application, retrieval recap, references, and related reading can
coexist at the end when they perform different work. Their proximity does not
make them duplicate conclusions.

Conclusion-like heading cues are locale hints only. They can recall candidates
such as `总结`, `从今天开始`, `最后`, `Conclusion`, and `Next steps`; they cannot
recognize every language or an implicit literary ending.

## Deterministic structural evidence

The checker reports these codes before its English language gate:

| Evidence | Codes | Required review |
|---|---|---|
| Heading tree or empty leaf | `DOC-EMPTY-HEADING`, `DOC-HEADING-LEVEL-JUMP`, `DOC-EMPTY-SECTION` | Repair the hierarchy or disposition an intentional exception. |
| Repeated label or surface text | `DOC-DUPLICATE-HEADING`, `DOC-EXACT-DUPLICATE-BLOCK`, `DOC-EXACT-DUPLICATE-SECTION`, `DOC-NEAR-SURFACE-SECTION` | Compare protected differences and run the deletion test; similarity is not semantic equivalence. |
| Repeated sibling template | `DOC-REPEATED-SECTION-SHAPE` | Keep the symmetry only when it improves navigation or comparison. |
| Competing ending candidates | `DOC-MULTIPLE-ENDING-CANDIDATES` | Identify each nucleus and retain one terminal close per nucleus. A single conventional ending heading is not a global defect. |

False positives include intentionally parallel procedures, reference entries,
release notes, repeated legal notices, and comparable product or experiment
cards. Record the document-kind reason instead of rewriting useful structure to
satisfy the checker.

## Artifact residue

Remove assistant-to-user language and revision commentary from a finished
document. Preserve it in changelogs, migration guides, reviews, or quoted
examples whose purpose is to describe a change.

Keep route names, profiles, Concept IDs, hashes, checker status, and conformance
boundaries in the internal run trace. Include them in an audit or provenance
report when requested; do not append them to an ordinary article or rewrite.

## Done check

Every retained section has a named job, relation, why-now answer, swap loss,
unique payload, and deletion loss. Every structural finding is corrected or
dispositioned. Terminal sections have distinct jobs, the earliest sufficient
ending is identified, protected meaning survives compression, and no checker
result is presented as AI-authorship evidence.
