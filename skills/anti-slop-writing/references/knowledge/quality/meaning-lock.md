---
type: Invariant
title: Meaning lock
description: Preserve facts, intent, and protected tokens while language changes.
status: draft
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:45:00+08:00
tags: [meaning, rewrite, invariant]
---

# Meaning lock

Language can change only inside a stable semantic frame.

## Protected set

Before writing or rewriting, record:

- facts and claims with their source;
- numbers, units, ranges, dates, and thresholds;
- actors, actions, objects, conditions, and consequences;
- proper names, identifiers, commands, code, links, and quoted text;
- approved project terms and required wording;
- unknowns, conflicts, and missing evidence.

## Transformation rules

- Keep the actor attached to the action.
- Keep a condition attached to the action it controls.
- Keep a cause attached to its actual consequence.
- Keep modality: `must`, `can`, `will`, permission, prohibition, and uncertainty
  are not interchangeable.
- Keep scope and quantity. A local claim cannot become universal; `some` cannot
  become `all`.
- Keep unknowns visible. A smoother sentence is not permission to invent a
  fact.
- When a wording change can alter technical meaning, retain the source wording
  and raise the question.

## Checksum

After transformation, compare each protected item with the result and mark:

- unchanged;
- restated with the same meaning;
- intentionally changed by user authority;
- unresolved.

## Done check

Meaning is locked when every protected item has one status and no unsupported
claim, actor, number, condition, or consequence was introduced.
