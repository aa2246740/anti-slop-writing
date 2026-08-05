---
type: Controlled Writing Rule Set
title: Procedural writing
description: Makes instructions short, sequential, imperative, and safe to execute.
status: draft
stale_after: 2028-01-15
source_rule_ids: [5.1, 5.2, 5.3, 5.4, 5.5]
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: ste-i9
    resource: https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf
    title: ASD-STE100 Simplified Technical English, Issue 9
    author: ASD STEMG
    last_modified: 2025-01-15
tags: [procedure, instruction, notes]
---

# Procedural writing

### 5.1

In strict English STE, each procedural sentence, including a safety sentence,
has at most 20 words. A note can use the descriptive limit of 25 words.

In the controlled English profile, treat these limits as strong review
thresholds unless a project rule makes them mandatory. Chinese procedures use
action, condition, sequence, and ambiguity checks without converting the word
limits into character limits.

### 5.2

Give one instruction in each sentence. Put sequential actions in separate,
ordered work steps.

Two actions can share a sentence only when they occur at the same time or form
one inseparable operation. A result or limit can follow its action in the same
work step.

### 5.3

In English, start an instruction with the imperative verb. In Chinese, put the
required action in a direct command and name the actor when context does not
make it unique. Use `must` or `必须` only when it carries real safety or
mandatory-condition meaning; do not add it to make an ordinary command sound
stronger.

### 5.4

When the reader must know a condition before acting, put the condition before
the command. In controlled English, put a comma between the initial condition
and command.

```text
When <condition>, <command>.
If <condition>, <command>.
```

Check the comma position because it controls which phrase a modifier belongs
to.

### 5.5

A note gives supporting information, not an instruction, requirement, limit,
tolerance, test result, or safety control.

Apply the removal test: read the procedure without its notes. If the procedure
cannot be done correctly and safely, move the missing information into a work
step or safety instruction.

## Runtime checks

- Count English words only when the selected profile activates a word limit.
- Identify the direct action for every work step.
- Split sequential commands; justify any shared command sentence.
- Move prerequisite conditions before commands.
- Run the note-removal test.

## Done check

The reader can perform the task in the correct order without inferring an
actor, action, condition, limit, or safety requirement from a note. Every
active English limit passes or is dispositioned, and no English word threshold
is applied to Chinese prose.
