---
okf_version: "0.2"
---

# Controlled-writing knowledge

This bundle routes reusable fidelity-first editing knowledge. Concept IDs are
paths relative to this directory without `.md`.

## Start

- [`foundation/fit-and-modes`](foundation/fit-and-modes.md) — decide whether
  and how controlled writing applies.
- [`quality/meaning-lock`](quality/meaning-lock.md) — preserve facts and intent
  through any transformation.
- [`quality/no-change-and-overcorrection`](quality/no-change-and-overcorrection.md)
  — require a real defect and reject harmful edits.
- [`signals/discourse`](signals/discourse.md) — make each section load-bearing;
  mandatory for whole-document, multi-section, repetition, or weak-flow work.

## Routes

### Procedure

Load [`profiles/controlled`](profiles/controlled.md), then:

1. [`rules/words`](rules/words.md)
2. [`rules/multi-word-nouns`](rules/multi-word-nouns.md)
3. [`rules/verbs`](rules/verbs.md)
4. [`rules/sentences`](rules/sentences.md)
5. [`rules/procedures`](rules/procedures.md)
6. [`rules/punctuation-and-count`](rules/punctuation-and-count.md)
7. [`rules/writing-practices`](rules/writing-practices.md)

Add [`rules/safety`](rules/safety.md) when injury, death, damage, or another
declared risk is in scope.

### Description or general technical text

Use [`profiles/clear-natural`](profiles/clear-natural.md) by default. Load:

1. [`quality/meaning-lock`](quality/meaning-lock.md)
2. [`quality/no-change-and-overcorrection`](quality/no-change-and-overcorrection.md)
3. [`signals/content`](signals/content.md)
4. [`signals/discourse`](signals/discourse.md) — complete the section
   contribution map before sentence-level polish.
5. [`signals/cadence`](signals/cadence.md)

Add [`rules/words`](rules/words.md),
[`rules/multi-word-nouns`](rules/multi-word-nouns.md), or
[`rules/writing-practices`](rules/writing-practices.md) only when terminology or
a named ambiguity requires them. Do not load the complete controlled route by
default.

### Author voice

Load the Description route plus
[`profiles/author-voice`](profiles/author-voice.md) only when a same-author,
same-language, comparable-genre sample is available. Otherwise stay in
`clear-natural`.

### Safety text

Load the Procedure route and [`rules/safety`](rules/safety.md). Keep
`controlled` or `strict-ste`; domain risk analysis remains authoritative.

### Strict STE

Load the applicable route plus
[`foundation/strict-source-mode`](foundation/strict-source-mode.md). The
official dictionary is external and mandatory for a conformance claim.

### Audit

Load the applicable content route plus
[`quality/anti-slop-gates`](quality/anti-slop-gates.md). Use
[`governance/source-coverage`](governance/source-coverage.md) only to inspect
rule completeness or provenance.

## Maintenance

- [`governance/source-coverage`](governance/source-coverage.md) — source
  inventory and rule mapping.
- [`log.md`](log.md) — newest-first bundle changes.
