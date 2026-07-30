---
name: anti-slop-writing
description: "Controlled-English workflow for writing, rewriting, or auditing technical and explanatory prose."
---

# Anti-slop writing

Run this skill only after the user explicitly invokes `$anti-slop-writing`.
Controlled writing is not suitable for every text.

The leading word is **control**:

- Control meaning before changing language.
- Control terminology so one concept has one stable name.
- Control structure so each sentence earns its place.
- Control claims through checks, not confidence.

This skill is an original operational adaptation of principles in
ASD-STE100 Simplified Technical English, Issue 9. It is not an official
ASD-STE100 implementation, checker, training course, or certification.

## Outcome contract

Keep these claims separate:

1. **Meaning:** protected facts, constraints, numbers, names, and intent remain
   correct.
2. **Clarity:** the selected controlled-writing rules and anti-slop gates pass.
3. **STE conformance:** every applicable rule and dictionary entry was checked
   against the official source and the project terminology set.

Meaning and clarity never prove STE conformance. Do not make claim 3 unless the
user requested strict STE and the complete source-assisted check ran.

## Steps

### 1. Classify the run

Choose exactly one task branch:

- **Write** — create text from facts, requirements, or a brief.
- **Rewrite** — transform supplied text while preserving its meaning.
- **Audit** — identify problems and propose or apply corrections.

Also identify:

- document kind: `procedure`, `description`, `safety`, or `general-technical`;
- language: English, non-English, or mixed;
- mode: `adapted` by default, or `strict-ste` only when explicitly requested;
- audience and the action they must take;
- protected content: facts, numbers, names, identifiers, quotations, code,
  links, required terminology, and required formatting.

Read
[`foundation/fit-and-modes`](references/knowledge/foundation/fit-and-modes.md)
when scope or mode is uncertain.

Completion: branch, kind, language, mode, audience, protected content, and
write boundary are explicit.

### 2. Route through the knowledge index

Start at [`references/knowledge/index.md`](references/knowledge/index.md).
Load only the route for the selected document kind and task branch. Always load
[`quality/meaning-lock`](references/knowledge/quality/meaning-lock.md).

For `strict-ste`, also load
[`foundation/strict-source-mode`](references/knowledge/foundation/strict-source-mode.md)
before changing text. If its source gate cannot pass, continue only in
`adapted` mode and label the downgrade.

Record each active Concept ID and why it changes the current text. An index,
source map, or validator is support material unless it directly changes a
decision.

Completion: every loaded concept is active or named as support; unrelated
concept bodies remain unloaded.

### 3. Build the control sheet

Use [`templates/control-sheet.md`](templates/control-sheet.md) as an internal
ledger. For Rewrite and Audit, extract protected content from the source before
editing. Mark uncertainty as uncertainty; do not repair missing facts with
plausible details.

Completion: every protected item has a source location or an explicit
user-provided status, and every unknown remains visible.

### 4. Write or transform

Make each sentence deliver at least one useful unit: a fact, action, condition,
limit, decision, reason, consequence, or necessary example. Use the selected
rule concepts as the single source of truth for wording and structure.

For Rewrite, change the smallest span that removes the problem. For Audit,
attach each finding to a rule or project-policy gate and show a correction when
the correction is safe.

Completion: the text is complete for the requested audience and every active
concept changed a checkable part of the result.

### 5. Run deterministic checks

For a file, run:

```bash
python3 scripts/check_text.py <file> --kind <document-kind>
```

Treat heuristic findings as review prompts, not proof. Resolve every hard
finding. For each heuristic finding, either correct it or record why it is
acceptable in context.

Completion: no unresolved hard finding remains and every heuristic finding has
a disposition.

### 6. Perform the meaning checksum

Compare the result with the control sheet:

- all protected facts and numbers remain correct;
- the actor, action, object, condition, and consequence remain connected;
- no term silently changes meaning;
- no new claim appears without support;
- quotations, code, identifiers, and required labels remain exact.

Then apply
[`quality/anti-slop-gates`](references/knowledge/quality/anti-slop-gates.md).

Completion: every protected item is accounted for and every applicable gate is
pass, corrected, or explicitly excepted.

### 7. Hand off

Return the finished text first. For an audit, use
[`templates/audit-report.md`](templates/audit-report.md).

Report:

- branch, kind, language, and mode;
- material changes;
- deterministic check result;
- unresolved uncertainties or exceptions;
- the active Concept IDs;
- `STE conformance: not claimed` unless the strict source-assisted check is
  complete.

Completion: the user can distinguish what is clear, what is preserved, what
was checked, and what remains unproven.

## Boundaries

- User facts, project policy, safety analysis, and required terminology outrank
  this style system.
- Preserve quoted text, code, commands, API names, UI labels, legal text, and
  identifiers unless the user authorizes changes to them.
- For non-English text, apply the language-independent structure and meaning
  controls only; do not present English grammar or dictionary checks as valid.
- A checker can flag patterns but cannot decide whether text is true,
  sufficient, or safe.
