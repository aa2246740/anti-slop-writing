---
name: anti-slop-writing
description: "Fidelity-first writing and editing for clear English or Chinese technical and explanatory prose."
disable-model-invocation: true
---

# Anti-slop writing

Run this skill only after the user explicitly invokes `$anti-slop-writing`.
The supported scope is technical, operational, and explanatory prose. The root
word is **fidelity**: protect what the text means before improving how it moves.
The positive target is **movement**: each retained sentence, paragraph, and
section changes the reader's model or performs a named reader function.

This skill is an original operational adaptation of principles in ASD-STE100
Simplified Technical English, Issue 9. It is not an official ASD-STE100
implementation, checker, training course, or certification.

## Outcome contract

Keep five claims separate:

1. **Fidelity** — protected facts, constraints, numbers, actors, stance, and
   intent remain correct.
2. **Coherence** — propositions, references, relations, and boundaries let the
   reader follow the text without repairing it.
3. **Movement** — every retained unit adds information or performs a named
   function such as retrieval, safety, emphasis, or deliberate pacing.
4. **Fit** — the language, profile, evidence, organization, and voice serve a
   stated reader outcome.
5. **STE conformance** — every applicable rule and dictionary entry was checked
   against the complete official source and project terminology.

Claims 1–4 never prove claim 5. Make claim 5 only after an explicitly requested
strict English source-assisted review.

## Steps

### 1. Bind the run

Choose one branch: `Write`, `Rewrite`, or `Audit`. Record:

- kind: `procedure`, `description`, `explanation`, `safety`, or
  `general-technical`;
- language: English, Chinese, mixed, or another named language;
- profile: `controlled`, `clear`, `natural`, `author-voice`, or `strict-ste`;
- audience, starting knowledge, and the understanding, decision, or action the
  text must enable;
- source sufficiency and write boundary;
- for Chinese long-form nonfiction, the source-bounded speaking position,
  material units, and scope those units can justify;
- protected facts, claims, relationships, terminology, tokens, formatting,
  author material, and unknowns.

Read
[`foundation/fit-and-modes`](references/knowledge/foundation/fit-and-modes.md)
when the kind, profile, language overlay, or scope is uncertain.

Completion: one value is recorded for every field above; every missing
load-bearing fact is an explicit unknown rather than an invitation to invent.
When `signals/chinese-longform` is active, the access, owned judgment, limit,
and justified scope are also recorded. Derive the reader outcome from the
request and supplied genre. For an unqualified conceptual article, bind one
precise understanding or judgment; do not silently expand it into a tutorial,
exercise, self-test, or action plan.

### 2. Load one route

Start at [`references/knowledge/index.md`](references/knowledge/index.md) and
resolve the selected branch's complete planning and post-draft route. Always
activate
[`quality/meaning-lock`](references/knowledge/quality/meaning-lock.md) and
[`quality/no-change-and-overcorrection`](references/knowledge/quality/no-change-and-overcorrection.md).

For `strict-ste`, load
[`foundation/strict-source-mode`](references/knowledge/foundation/strict-source-mode.md).
When its source gate cannot pass, downgrade to `controlled` and label the
downgrade.

Record each active Concept ID, its phase, and the decision it controls. Read all
planning Concepts before mapping. Keep Concepts explicitly marked post-draft
unread until a complete first draft exists; their defect catalogs are revision
inputs rather than drafting suggestions. Indexes, provenance, and source maps
remain support unless they change a decision.

There is no numeric Concept cap. Load the smallest complete route from the
index. If context requires batching, preserve the route and read it in parts;
never omit a required Concept to satisfy an arbitrary count or token target.

Completion: the full route is resolved, every planning pointer was followed,
every loaded Concept is active or named as support, every post-draft Concept is
queued for its stated phase, and no unrelated branch was loaded. For a whole or
multi-section explanation, the route includes both `signals/discourse` and
`signals/explanatory-flow`.

### 3. Lock and map

Use [`templates/control-sheet.md`](templates/control-sheet.md) as an internal
ledger. Materialize it in the run trace or a private scratch artifact before
drafting; a mental outline is not a completed ledger. A request to return only
the article changes the handoff, not this internal gate.

- For Rewrite and Audit, bind every protected item to its source location.
- For Write, bind every material claim to supplied evidence or an explicit
  unknown.
- Apply the sentence and paragraph map at the scale required by
  [`quality/sentence-paragraph-coherence`](references/knowledge/quality/sentence-paragraph-coherence.md)
  whenever that Concept is active.
- Complete the section contribution map for a whole document, multiple
  sections, or an organization defect.
- Complete the argument spine and evidence-role ledger when
  [`signals/explanatory-flow`](references/knowledge/signals/explanatory-flow.md)
  is active.
- When
  [`signals/chinese-longform`](references/knowledge/signals/chinese-longform.md)
  is active, add each material unit's epistemic status and reader job to that
  ledger; record one dominant movement; add the reader's live question or
  pressure to the argument spine; bind every planned top-level section to its
  material IDs or one indispensable operation that unlocks named later
  material. Collapse or narrow any planned section whose binding is blank.

A defect ID, topic label, reader question, desired takeaway, or rhetorical job
is not a material ID. Reusing a material ID in another section satisfies the
gate only when the row names how that section tests, transfers, challenges, or
sets a boundary on the material. Otherwise merge the proposed section into the
material's primary section. Mark every planned row `bound` or `unbound`; do not
draft while any row is unbound.

Completion: a concrete control-sheet record exists outside latent reasoning;
every required row is present; each source unit has a
keep/merge/move/split/rewrite/delete decision; all prerequisites, references,
relations, unknowns, and deletion losses are visible before prose changes. A
Chinese long-form draft cannot start with a blank dominant movement or an
unbound planned section.

### 4. Transform from spine to sentence

Resolve organization before local polish: argument spine, sections, paragraphs,
then sentences or Chinese discourse units.

- **Write:** draft only from the bound evidence and maps.
- **Rewrite:** change the smallest span that resolves a named defect.
- **Audit:** attach each finding to an active Concept or project-policy gate and
  show a safe correction when the evidence permits one.

For Chinese long-form nonfiction, let the evidenced speaking position,
material relationships, selected dominant movement, and live reader questions
determine the article shape. Keep supporting modes subordinate to that one
material path.

Keep deliberate asymmetry, repetition, long sentences, dialogue, questions,
metaphor, humor, asides, and recap when their map records a reader function.
Return an already-fit source unchanged. After a merge, split, move, or deletion,
rerun the meaning lock for the affected span.

Let the last material-bearing section perform the rhetorical close by default.
Create a separate closing section only for a terminal job already authorized by
the reader outcome and unavailable inside that section.

State the positive claim directly unless a real misconception, comparison, or
boundary makes correction necessary. Draft from the selected movement and
material path; leave queued review catalogs unread until the draft is complete.

Completion: every created or changed span maps to a named defect or reader job,
every bridge and example returns to the spine, and no unsupported fact, stance,
experience, or personality was added.

### 5. Collect surface evidence

After the complete first draft, read every queued post-draft Concept and apply
its review before running the checker. Scan the complete draft for repeated
construction families through
[`signals/cadence`](references/knowledge/signals/cadence.md), then create the
internal content receipt for the exhaustive planning and post-draft set:

```bash
python3 scripts/route_receipt.py <Concept-ID> [<Concept-ID> ...]
```

The receipt hashes the exact bytes of each declared Concept and the complete
declared set. Keep it in the run trace, not in the user's prose. A receipt proves
the declared IDs and snapshots; it does not prove that the files were read or
that a Concept changed the work. Read events in the run trace provide loading
evidence. The binding and verification fields in the control sheet provide
separate evidence of use.

Update the concrete control sheet with post-draft section decisions, Concept
bindings, warning dispositions, and the earliest sufficient ending. If those
rows are absent, the draft has not passed the post-draft phase even when its
route receipt and checker are clean.

For a Markdown file, run:

```bash
python3 scripts/check_text.py <file> --kind <document-kind> \
  --profile <controlled|clear|natural|strict-ste> --language auto
```

Use the `natural` checker profile for `author-voice`. English and Chinese have
separate declared language scopes; mixed or unsupported languages retain the
cross-script document layer and report any narrower status honestly. Treat all
thresholds and pattern matches as review candidates.

Completion: every post-draft pointer was followed; the receipt contains the
exhaustive active Concept set; document and language statuses are recorded
separately; every hard finding is resolved; every warning is corrected or
dispositioned against the maps; no checker result is used as a truth, quality,
conformance, or authorship verdict. When the Chinese long-form review is active,
every section has material IDs or an indispensable operation, and the earliest
sufficient ending is the final rhetorical close.

### 6. Close both audits

Run the meaning checksum, then apply
[`quality/anti-slop-gates`](references/knowledge/quality/anti-slop-gates.md) and
the residue/overcorrection audit in
[`quality/no-change-and-overcorrection`](references/knowledge/quality/no-change-and-overcorrection.md).
Recheck every active Concept's completion criterion.

Compare the route receipt with the active-concept bindings. A missing binding
means OKF Use is not proven even when the file was read and hashed.

Completion: every protected item is unchanged, equivalently restated,
authorized, or unresolved; every active gate is pass, corrected, not applicable
with a reason, or blocked by a named fact; no useful relation, qualification,
voice feature, or functional irregularity was lost. The concrete control sheet,
not recollection after the fact, proves the required planning and review rows
existed during the run.

### 7. Hand off

For Write and Rewrite, return only the requested artifact by default. Do not
append the branch, profile, checker status, Concept IDs, route hash, conformance
disclaimer, or other process metadata unless the user asked for an audit or
provenance. Put a necessary safety limitation or unresolved load-bearing fact
outside the artifact only when omitting it would mislead the user.

For Audit, use [`templates/audit-report.md`](templates/audit-report.md) and
report the requested evidence, including Format, Route, and Use separately when
OKF proof is in scope.

Completion: the artifact contains no internal process residue. Any accompanying
note answers the user's request or discloses a material limitation; routine
execution metadata remains in the run trace.

## Hard boundaries

- User facts, project policy, domain safety, and required terminology outrank
  this writing system.
- Quoted text, code, commands, API names, UI labels, legal wording, and
  identifiers remain exact without explicit authority to change them.
- Semantic similarity and surface detectors recall evidence; model or human
  review decides meaning, necessity, truth, and safety.
- Author voice uses observable, source-bounded habits. Supplied experience can
  be preserved; absent experience remains absent.
- Strict ASD-STE100 work is English-only and requires the complete official
  source and approved project terminology.
