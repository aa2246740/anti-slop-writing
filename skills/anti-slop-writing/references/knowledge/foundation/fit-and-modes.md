---
type: Decision Guide
title: Controlled-writing fit and modes
description: Decide where controlled writing helps and which claims are valid.
status: draft
stale_after: 2028-01-15
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:45:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [scope, mode, controlled-writing]
---

# Controlled-writing fit and modes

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

## Modes

### Adapted

This is the default. Apply the structural and terminology controls that improve
clarity, then retain natural wording suitable for the audience. Sentence limits
are strong review signals. They are hard limits only when the user or project
requires them.

For non-English text, use:

- one stable term per concept;
- one topic per sentence and paragraph;
- named actors and direct actions;
- conditions before dependent actions;
- specific, supported claims;
- gradual information flow.

English-specific parts of speech, verb forms, spelling, and dictionary status
do not transfer automatically.

### Strict STE

Use only when the user explicitly requests ASD-STE100 conformance. Follow
[`strict-source-mode`](strict-source-mode.md). All applicable rules, the
official controlled dictionary, and the approved project terminology set are
mandatory.

### Mixed

Protect code, commands, filenames, product names, UI labels, quoted text,
identifiers, and legal wording. Apply controlled writing to the surrounding
explanation.

## Claim ladder

Use the narrowest supported claim:

1. `controlled-writing adapted`;
2. `structure and terminology checked`;
3. `strict STE source-assisted review completed`;
4. `ASD-STE100 conformant`.

Claim 4 requires evidence for the complete rule and dictionary check. This skill
does not provide official certification.

## Done check

Fit is decided when the run has one mode, one document kind, a language scope,
protected spans, and a claim no stronger than its evidence.
