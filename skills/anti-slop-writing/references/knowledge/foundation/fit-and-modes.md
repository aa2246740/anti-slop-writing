---
type: Decision Guide
title: Fidelity-first fit and profiles
description: Decide whether editing helps, select a writing profile, and bound the resulting claim.
status: draft
stale_after: 2028-01-15
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [scope, profile, fidelity-first]
---

# Fidelity-first fit and profiles

## Fit

Use this skill for text whose reader must understand or act correctly:

- procedures, runbooks, maintenance or operating instructions;
- product, system, API, architecture, or policy descriptions;
- safety instructions and operational constraints;
- explanations for international or mixed-fluency audiences;
- educational articles and conceptual guides with a source-bounded thesis;
- audits or rewrites where ambiguity and inflated prose are defects.

Use a different writing method for fiction, poetry, brand campaigns, or work
whose primary goal is artistic or persuasive invention. Apply only the
technical or explanatory branch when a document mixes purposes.

## Profiles

### Clear natural

This is the default for descriptions, explanations, and general technical text. Load
[`../profiles/clear-natural`](../profiles/clear-natural.md). Preserve technical
meaning and terminology while allowing language-appropriate syntax,
punctuation, sentence-length variation, and functional rhythm.

For Chinese or Chinese-dominant whole-document editorial nonfiction, select
the `chinese-editorial` workflow and default to the `natural` profile. Use the
clear or controlled profile only when the user wants a standardized technical
document, reference entry, procedure, or another retrieval-first artifact.

For an ambiguous Chinese technology or educational article, route by the
reader's use. Stable lookup, reference, training, specification, and
implementation favor `controlled-document` or `standard-explanation`.
Interpretation, argument, a situated account, or a sustained reading experience
favor `chinese-editorial`. An explicit user outline or protected source
structure wins over either default.

### Controlled

This is the default for procedures and safety text. Load
[`../profiles/controlled`](../profiles/controlled.md) and the applicable rule
route. Source-derived language and structure rules are review controls, not a
strict conformance claim.

### Natural

Use this when the user prioritizes conversational, editorial, or explanatory
flow. Use the `clear-natural` Concept with a looser deterministic checker
profile. For a Chinese editorial whole-document explanation, load
`signals/chinese-longform` as the planning engine and postpone structural
review until a prose-first draft exists. For other whole explanations, also
load `signals/explanatory-flow`. Meaning lock, protected spans, and the
no-change gate remain unchanged.

### Author voice

Use only with a qualified same-author, same-language, comparable-genre sample.
Load [`../profiles/author-voice`](../profiles/author-voice.md). Fall back to
`clear-natural` when the sample cannot support calibration.

### Strict STE

Use only when the user explicitly requests ASD-STE100 conformance. Follow
[`strict-source-mode`](strict-source-mode.md). All applicable rules, the
official controlled dictionary, and the approved project terminology set are
mandatory.

## Language scope

English and Chinese share the semantic contract in
[`../quality/sentence-paragraph-coherence`](../quality/sentence-paragraph-coherence.md):
stable concepts, recoverable actors and references, explicit or inferable real
relations, gradual information flow, and source-bounded claims.

English activates its grammar and controlled-word overlays. Chinese activates
proposition or discourse-unit segmentation, paired or implicit relation review,
and zero-subject recovery. English word limits do not become Chinese character
limits. For another language, apply the shared semantic contract and report the
surface layer's narrower evidence honestly.

### Mixed content

Protect code, commands, filenames, product names, UI labels, quoted text,
identifiers, and legal wording. Apply controlled writing to the surrounding
explanation.

## Claim ladder

Use the narrowest supported claim:

1. `fidelity-first edit completed`;
2. `selected profile and declared English or Chinese surface checks completed`;
3. `sentence, paragraph, structure, and terminology checked`;
4. `strict STE source-assisted review completed`;
5. `ASD-STE100 conformant`.

Claim 5 requires evidence for the complete rule and dictionary check. This skill
does not provide official certification.

## Done check

Fit is decided when the run has one profile, one document kind, a language scope,
protected spans, and a claim no stronger than its evidence.
