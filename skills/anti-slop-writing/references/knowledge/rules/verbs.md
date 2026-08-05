---
type: Controlled Writing Rule Set
title: Verbs, tense, voice, and action
description: Controls verb forms and makes actors and actions direct.
status: draft
stale_after: 2028-01-15
source_rule_ids: [3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7]
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [verbs, voice, action]
---

# Verbs, tense, voice, and action

### 3.1

In strict mode, use only the verb forms listed for the approved word in the
dictionary.

### 3.2

Strict STE permits these forms:

- infinitive;
- imperative;
- simple present;
- simple past;
- simple future with `will`;
- past participle used as an adjective.

Do not build perfect, progressive, or other complex tenses. In the controlled profile,
prefer the simplest tense that preserves the time relation.

### 3.3

A permitted past participle can describe a condition before a noun or after
`be`, `become`, or `stay`. Confirm that it describes state rather than hiding an
action and actor.

### 3.4

Do not combine auxiliaries and participles into complex constructions when a
simple active verb carries the same meaning. Convert procedural passives to a
direct command.

### 3.5

In strict mode, use an `-ing` form only when it is an approved technical noun or
a modifier inside a technical noun. Rewrite progressive actions, dangling
modifiers, and noun-like action clauses into finite clauses or direct commands.

An `-ing` suffix is a review signal, not proof of an error; approved dictionary
words and project terms can be valid.

### 3.6

Use active voice. In a description, passive voice is acceptable only when the
agent is genuinely unknown and inventing an agent would make the statement
false.

To reconstruct a passive:

1. make the stated agent the subject;
2. replace a vague `is used to` construction with the actual action;
3. use the imperative in a procedure;
4. use `you`, `we`, or the actual system as subject when that actor is known.

### 3.7

Describe an action with a direct approved verb, not with a nominalization or a
decorative support phrase. If the desired verb is not approved in strict mode,
reconstruct the sentence with an approved verb and noun.

## Runtime checks

- Mark subject, verb, and object in each action sentence.
- Search for `be` plus participle and ask who or what performs the action.
- Search for `have/has/had`, progressive forms, and `-ing`; resolve each under
  the selected mode.
- Replace abstract action nouns only when the direct verb preserves technical
  meaning.

## Done check

Every action has the simplest permitted tense, a known actor where one exists,
and a direct verb that preserves the intended meaning.
