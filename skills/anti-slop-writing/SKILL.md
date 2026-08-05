---
name: anti-slop-writing
description: "Fidelity-first workflow for writing, rewriting, or auditing clear technical and explanatory prose."
disable-model-invocation: true
---

# Anti-slop writing

Run this skill only after the user explicitly invokes `$anti-slop-writing`.
The supported scope is technical and explanatory prose.

The leading word is **fidelity**:

- Lock source meaning before changing language.
- Fit the writing profile to the reader and document.
- Improve only a named defect; a good source can remain unchanged.
- Prove preservation and quality separately.

This skill is an original operational adaptation of principles in
ASD-STE100 Simplified Technical English, Issue 9. It is not an official
ASD-STE100 implementation, checker, training course, or certification.

## Outcome contract

Keep these claims separate:

1. **Fidelity:** protected facts, constraints, numbers, names, stance, and intent remain
   correct.
2. **Fit:** the selected profile improves a named reader outcome without
   overcorrection.
3. **STE conformance:** every applicable rule and dictionary entry was checked
   against the official source and the project terminology set.

Fidelity and fit never prove STE conformance. Make claim 3 only when the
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
- profile: `controlled` for procedures and safety; `clear` for descriptions and
  general technical text; `natural` when flow is the priority; `author-voice`
  with a qualified sample; or `strict-ste` only when explicitly requested;
- audience and the action they must take;
- protected content: facts, numbers, names, identifiers, quotations, code,
  links, required terminology, and required formatting.

Read
[`foundation/fit-and-modes`](references/knowledge/foundation/fit-and-modes.md)
when scope or profile is uncertain.

Completion: branch, kind, language, profile, audience, protected content, and
write boundary are explicit.

### 2. Route through the knowledge index

Start at [`references/knowledge/index.md`](references/knowledge/index.md).
Load only the route for the selected document kind and task branch. Always load
[`quality/meaning-lock`](references/knowledge/quality/meaning-lock.md) and
[`quality/no-change-and-overcorrection`](references/knowledge/quality/no-change-and-overcorrection.md).

For `strict-ste`, also load
[`foundation/strict-source-mode`](references/knowledge/foundation/strict-source-mode.md)
before changing text. If its source gate cannot pass, continue only in
`controlled` and label the downgrade.

Record each active Concept ID and why it changes the current text. An index or
source map is support material unless it directly changes a decision.

Completion: every loaded concept is active or named as support; unrelated
concept bodies remain unloaded.

### 3. Build the control sheet

Use [`templates/control-sheet.md`](templates/control-sheet.md) as an internal
ledger. For Rewrite and Audit, extract protected content from the source before
editing. Represent missing facts as unknowns and ask for evidence when the text
needs more specificity.

Completion: every protected item has a source location or an explicit
user-provided status, and every unknown remains visible.

### 4. Write or transform

Name the defect and the reader outcome it harms. If no defect survives
contextual review, return the source unchanged. Otherwise, make each changed
span deliver a fact, action, condition, limit, decision, reason, consequence,
or necessary example. Use the selected Concepts as the single source of truth.

For Rewrite, change the smallest span that removes the problem. For Audit,
attach each finding to a rule or project-policy gate and show a correction when
the correction is safe. Produce one minimal rewrite, then audit it; avoid a
second style pass whose only purpose is to make the edit more visible.

Completion: the text is complete for the requested audience and every active
concept changed a checkable part of the result.

### 5. Run deterministic checks

For a file, run:

```bash
python3 scripts/check_text.py <file> --kind <document-kind> \
  --profile <controlled|clear|natural|strict-ste> --language auto
```

Use the `natural` checker profile for `author-voice`. Exit 4 means deterministic
language checks are unsupported, not that the text passed. Treat heuristic
findings as review prompts. Resolve every hard finding; correct or disposition
each warning in context.

Completion: no unresolved hard finding remains and every heuristic finding has
a disposition.

### 6. Perform the meaning checksum

Compare the result with the control sheet:

- all protected facts and numbers remain correct;
- the actor, action, object, condition, and consequence remain connected;
- no term silently changes meaning;
- no new claim appears without support;
- quotations, code, identifiers, and required labels remain exact.

Then apply [`quality/anti-slop-gates`](references/knowledge/quality/anti-slop-gates.md)
and the dual audit in
[`quality/no-change-and-overcorrection`](references/knowledge/quality/no-change-and-overcorrection.md).

Completion: every protected item is accounted for and every applicable gate is
pass, corrected, or explicitly excepted.

### 7. Hand off

Return the finished text first. For an audit, use
[`templates/audit-report.md`](templates/audit-report.md).

Report:

- branch, kind, language, and profile;
- material changes;
- deterministic outcome: `no-change-candidate`, `review`, `changes-required`,
  or `unsupported`;
- unresolved uncertainties or exceptions;
- the active Concept IDs;
- `STE conformance: not claimed` unless the strict source-assisted check is
  complete.

Completion: the user can distinguish what is clear, what is preserved, what
was checked, and what remains unproven.

## Boundaries

- User facts, project policy, safety analysis, and required terminology outrank
  this style system.
- Keep quoted text, code, commands, API names, UI labels, legal text, and
  identifiers exact unless the user authorizes a change.
- For non-English text, apply meaning and language-independent structure only;
  report deterministic English checks as unsupported.
- Use checker findings as evidence for review. Truth, sufficiency, and safety
  remain human or domain decisions.
