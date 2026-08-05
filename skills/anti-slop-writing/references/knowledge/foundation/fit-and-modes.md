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

Use controlled writing for text whose reader must understand or act correctly:

- procedures, runbooks, maintenance or operating instructions;
- product, system, API, architecture, or policy descriptions;
- safety instructions and operational constraints;
- explanations for international or mixed-fluency audiences;
- audits or rewrites where ambiguity and inflated prose are defects.

Use a different writing method for fiction, poetry, dialogue, brand voice,
persuasive rhetoric, or intentionally expressive prose. Apply only protected
spans when a document mixes technical and expressive content.

## Profiles

### Clear natural

This is the default for descriptions and general technical text. Load
[`../profiles/clear-natural`](../profiles/clear-natural.md). Preserve technical
meaning and terminology while allowing ordinary contractions, punctuation,
sentence-length variation, and context-appropriate passive voice.

### Controlled

This is the default for procedures and safety text. Load
[`../profiles/controlled`](../profiles/controlled.md) and the applicable rule
route. Source-derived language and structure rules are review controls, not a
strict conformance claim.

### Natural

Use this when the user prioritizes conversational or explanatory flow within
the supported technical and explanatory scope. Use the `clear-natural` Concept
with a looser deterministic checker profile. Meaning lock, protected spans, and
the no-change gate remain unchanged.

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

For non-English text, use:

- one stable term per concept;
- one topic per sentence and paragraph;
- named actors and direct actions;
- conditions before dependent actions;
- specific, supported claims;
- gradual information flow.

English-specific parts of speech, verb forms, spelling, and dictionary status
do not transfer automatically.

### Mixed content

Protect code, commands, filenames, product names, UI labels, quoted text,
identifiers, and legal wording. Apply controlled writing to the surrounding
explanation.

## Claim ladder

Use the narrowest supported claim:

1. `fidelity-first edit completed`;
2. `selected profile and deterministic checks completed`;
3. `structure and terminology checked`;
4. `strict STE source-assisted review completed`;
5. `ASD-STE100 conformant`.

Claim 5 requires evidence for the complete rule and dictionary check. This skill
does not provide official certification.

## Done check

Fit is decided when the run has one profile, one document kind, a language scope,
protected spans, and a claim no stronger than its evidence.
