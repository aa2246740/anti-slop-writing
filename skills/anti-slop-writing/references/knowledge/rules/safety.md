---
type: Controlled Writing Rule Set
title: Safety instructions
description: Connects risk level, preventive action or condition, and consequence.
status: draft
stale_after: 2028-01-15
source_rule_ids: [7.1, 7.2, 7.3]
generated:
  by: openai-codex/2026-07-30
  at: 2026-07-30T09:55:00+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [safety, risk, warning, caution]
---

# Safety instructions

Domain risk analysis and the governing safety standard select risk levels and
labels. In the aerospace convention described by the source, a warning covers
injury or death and a caution covers damage to objects. Other domains can use
different labels.

### 7.1

Identify the level of risk immediately with the required label or symbol. When
human harm and equipment damage are both possible, use the level required for
the human-harm risk.

### 7.2

Start with the precise command that prevents the event. When a prerequisite
condition controls the command, give the condition first.

### 7.3

State the hazard or the result that can occur. The reader must understand why
the command or condition matters.

## Safety frame

Use:

```text
<RISK LABEL>: <PREVENTIVE COMMAND OR CONDITION>.
<HAZARD OR POSSIBLE CONSEQUENCE>.
```

Do not infer a risk level, mechanism, injury, or consequence from style alone.
Escalate missing technical facts to the domain owner.

## Runtime checks

- Verify the label against an actual risk analysis.
- Identify preventive action, hazard, and consequence.
- Apply the procedure sentence limit in strict mode.
- Move hidden safety content out of notes.
- Preserve mandated wording and formatting as protected content.

## Done check

The instruction has an authoritative risk level, an executable prevention
statement, and an accurate hazard or consequence. Missing risk facts remain a
blocker, not a writing opportunity.
