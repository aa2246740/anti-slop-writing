---
type: Controlled Writing Rule Set
title: Words and technical terms
description: Controls vocabulary, meaning, word forms, technical terms, and spelling.
status: draft
stale_after: 2028-01-15
source_rule_ids: [1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 1.10, 1.11, 1.12, 1.13, 1.14]
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [words, terminology, spelling]
---

# Words and technical terms

In strict mode, the official dictionary and the approved project terminology
set control words. In the controlled profile, keep the same decisions but use an
audience-appropriate vocabulary.

### 1.1

Use only:

- a dictionary-approved word;
- an approved technical noun;
- an approved technical verb.

In the controlled profile, this becomes: prefer familiar general words, plus defined
project terms that are necessary for accuracy.

### 1.2

Use an approved word only as its approved part of speech. When a replacement
changes the part of speech, reconstruct the sentence instead of swapping one
word.

### 1.3

Use an approved word only with its approved meaning. A familiar word is still
wrong when the context gives it a different or metaphorical meaning.

### 1.4

Use only the permitted forms of verbs and adjectives. In strict mode, confirm
forms in the dictionary rather than generating them by intuition.

### 1.5

A project term can be a technical noun when it names a defined concept in an
applicable subject field. The source groups technical nouns into 22 broad
categories:

1. designed parts and official parts information;
2. vehicles or machines and their locations;
3. tools, support equipment, their parts, and their locations;
4. materials, consumables, contamination, and waste;
5. facilities, infrastructure, logistics, and related procedures;
6. systems, components, circuits, functions, configurations, and parts;
7. mathematics, science, engineering, formulas, and measurements;
8. navigation, position, direction, geography, and mapping;
9. numbers, time, units, and their symbols;
10. quoted or fixed text on displays, labels, signs, and placards;
11. professional roles, people, groups, organizations, and geopolitical names;
12. body parts;
13. personal items, food, and beverages;
14. medical concepts and conditions;
15. official documents, document parts, standards, and guidelines;
16. environmental and operating conditions;
17. colors, treated as technical nouns in STE;
18. damage and degradation terms;
19. computing, information, and communication technology;
20. civil and military operations and support;
21. law, contracts, regulation, and legal procedure;
22. animals, plants, and other life forms.

The categories are a decision aid, not a complete term list.

### 1.6

A dictionary word that is not approved can still occur when the complete term
is an approved technical noun in that context. Approval does not transfer to
other meanings or uses of the same spelling.

### 1.7

Use a technical noun as a noun or as a modifier inside another technical noun,
not as a verb. A word can also be a technical verb only when it independently
passes the technical-verb gate.

### 1.8

Use the term approved by the company, industry, or subject field. The governing
parts catalog, glossary, terminology database, codebase, schema, or interface
contract outranks a convenient synonym.

### 1.9

When no approved term exists, choose a term that is easy to recognize and no
longer than needed. Prefer no more than three words unless technical accuracy
requires the official longer name.

### 1.10

Choose terms that the intended audience can recognize across regions. Replace
local slang and closed-group jargon with a defined standard term.

### 1.11

Use one technical noun for one item throughout the text. A shorter alias is
acceptable only after it is explicitly bound to the full term.

### 1.12

A project term can be a technical verb when it names a defined process in one
of these groups:

1. manufacturing: remove, add, attach, strengthen or otherwise change
   material, surface finish, or shape;
2. computing: input/output, user-interface/application, or system operations;
3. a subject-field operation in engineering/science, medicine, civil or
   military work, navigation, transport, or energy;
4. a legal or regulatory action used in legal and regulatory text.

Use an approved general verb when it says the same thing accurately. When a
technical verb is necessary, choose the precise process, not a broad proxy.

### 1.13

Use a technical verb as a verb, not as a noun. A matching noun is permitted only
when it independently qualifies as an approved technical noun. A permitted past
participle can modify a noun.

### 1.14

Strict STE uses American English spelling unless another governing directive
requires a different spelling. Preserve the spelling of fixed quotations,
labels, identifiers, and other protected text.

## Runtime checks

- Build a terminology table with `concept`, `approved term`, `meaning`,
  `category`, and `source`.
- Flag one concept with multiple names and one word used with multiple meanings.
- In strict mode, look up every content word, its part of speech, form, and
  meaning.
- Treat a word absent from the dictionary as unknown until the project-term
  gate passes.

## Done check

Every content word is approved for its use or recorded as an accepted project
term; terminology is stable; spellings and protected text obey the governing
source.
