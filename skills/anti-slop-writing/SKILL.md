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
- Keep every section load-bearing: it must carry a distinct reader function.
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
3. **Organization:** every retained section contributes a distinct claim,
   evidence item, constraint, decision, action, or necessary relationship.
4. **STE conformance:** every applicable rule and dictionary entry was checked
   against the official source and the project terminology set.

Fidelity, fit, and organization never prove STE conformance. Make claim 4 only when the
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

Load [`signals/discourse`](references/knowledge/signals/discourse.md) when the
source or output has two or more sections, the task covers a whole document, or
the user reports repetition, formulaic organization, weak flow, or multiple
endings. This route is mandatory even for non-English text because its
contribution audit is semantic rather than English-specific.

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

For a whole or multi-section document, also complete the section contribution
map. Name the reader-facing job, core claim, relation, unique payload, deletion
loss, and keep/merge/move/delete decision for every section. Do not infer that a
heading or polished paragraph has a job merely because it exists.

Completion: every protected item has a source location or an explicit
user-provided status, every unknown remains visible, and every source section
has a recorded decision when the contribution map applies.

### 4. Make the document load-bearing

Apply [`signals/discourse`](references/knowledge/signals/discourse.md) before
sentence-level polishing. For each section, ask what would disappear if the
section were removed. A retained section must lose at least one distinct claim,
evidence item, constraint, decision, reader action, necessary example, or
necessary relationship under that deletion test.

Merge or delete a section that only re-announces the topic, restates a prior
method, repeats examples in a new format, or creates another ending for the same
core claim. A recap can stay when the document kind or reader task needs it, but
label it as recap and do not count repetition itself as unique payload. Prefer
one terminal ending for one core question; move a distinct action or caveat to
the section it serves.

Completion: every retained section passes the deletion test, every merge or
deletion preserves protected content, adjacent sections have a named relation
or deliberate boundary, and no two terminal sections close the same core claim.

### 5. Write or transform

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

### 6. Run deterministic checks

For a file, run:

```bash
python3 scripts/check_text.py <file> --kind <document-kind> \
  --profile <controlled|clear|natural|strict-ste> --language auto
```

Use the `natural` checker profile for `author-voice`. Exit 4 means deterministic
English language checks are unsupported, not that the document was skipped or
passed. Read `structure_analysis` and `language_analysis` separately. The
structure layer runs on Markdown text in any script and reports locations for
heading-tree defects, empty sections, exact or near-surface reuse, repeated
section shapes, and explicit multiple-ending candidates. It does not decide
semantic redundancy or AI authorship.

Treat thresholded and heuristic findings as review prompts. Resolve every hard
finding; correct or disposition each warning in context. Then compare the
structure evidence with the section contribution map rather than deleting text
automatically.

Completion: `structure_analysis.status` is `complete`, the language-layer status
is recorded honestly, no unresolved hard finding remains, and every warning has
a contextual disposition.

### 7. Perform the meaning checksum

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

### 8. Hand off

Return the finished text first. For an audit, use
[`templates/audit-report.md`](templates/audit-report.md).

Report:

- branch, kind, language, and profile;
- material changes;
- organization outcome and any section merged, moved, or deleted;
- deterministic outcome plus separate structure and language-layer statuses;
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
- For non-English text, run the document structure layer and the semantic
  section-contribution audit; report only the English language layer as
  unsupported.
- Structural similarity is surface evidence, not proof that two sections mean
  the same thing. Never output an AI probability or delete a section from a
  checker score alone.
- Use checker findings as evidence for review. Truth, sufficiency, and safety
  remain human or domain decisions.
