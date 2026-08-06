---
name: anti-slop-writing
description: "Fidelity-first writing and editing for English and Chinese technical or explanatory prose, including Chinese editorial nonfiction."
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
- workflow: `controlled-document`, `standard-explanation`, or
  `chinese-editorial`;
- for Chinese editorial nonfiction, the source-bounded speaking position,
  material units, opening pressure, first local question, and stop condition;
- protected facts, claims, relationships, terminology, tokens, formatting,
  author material, and unknowns.

Read
[`foundation/fit-and-modes`](references/knowledge/foundation/fit-and-modes.md)
when the kind, profile, language overlay, or scope is uncertain.

Completion: one value is recorded for every field above; every missing
load-bearing fact is an explicit unknown rather than an invitation to invent.
When `signals/chinese-longform` is active, use the `chinese-editorial`
workflow and default to the `natural` profile unless the user requests a
controlled document. Record its access, immediate reason to speak, owned
judgment, limit, material base, justified scope, first question, and stop
condition. Derive the reader outcome from the request and supplied genre. A
request to make an idea usable authorizes clear transfer; it does not by itself
authorize numbered steps, a worksheet, a self-test, a call to action, or one
top-level section for every named domain.

When a Chinese explanation could fit both long-form routes, use
`controlled-document` or `standard-explanation` for retrieval-first artifacts
whose sections must support lookup, stable reference, training, specification,
or implementation. Use `chinese-editorial` when the requested value lies in a
sustained reading path, interpretation, argument, or situated account. An
explicit user structure and protected source structure take precedence.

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
multi-section explanation outside the `chinese-editorial` workflow, the route
includes both `signals/discourse` and `signals/explanatory-flow`. The Chinese
editorial workflow uses `signals/chinese-longform` as its planning engine and
queues `signals/discourse`, `signals/chinese-longform-review`, and
`signals/cadence` until a complete first draft exists.

### 3. Lock and map

Use [`templates/control-sheet.md`](templates/control-sheet.md) for controlled
documents, standard explanations, and audits. For a Chinese editorial Write or
substantial Rewrite, use
[`templates/editorial-ledger.md`](templates/editorial-ledger.md) instead.
Materialize the selected ledger in the run trace or a private scratch artifact
before drafting. A request to return only the article changes the handoff, not
this internal gate.

- For Rewrite and Audit, bind every protected item to its source location.
- For Write, bind every material claim to supplied evidence or an explicit
  unknown.
- Apply the sentence and paragraph map at the scale required by
  [`quality/sentence-paragraph-coherence`](references/knowledge/quality/sentence-paragraph-coherence.md)
  whenever that Concept is active. For a Chinese editorial Write or substantial
  Rewrite, use the rolling cursor during drafting and postpone the paragraph
  audit and any sentence-level map until the prose-first draft exists. Here,
  `substantial Rewrite` means a whole-document or multi-section rewrite; a
  targeted passage edit remains a targeted Rewrite.
- Outside the Chinese editorial workflow, complete the section contribution
  map for a whole document, multiple sections, or an organization defect.
- Outside the Chinese editorial workflow, complete the argument spine and
  evidence-role ledger when
  [`signals/explanatory-flow`](references/knowledge/signals/explanatory-flow.md)
  is active.
- For a Chinese editorial Write or substantial Rewrite, complete the editorial
  ledger's material gate. Do not pre-bind a table of contents, choose from a
  menu of essay shapes, or allocate one section to every noun in the request.
  Record only the opening pressure, first local question, stop condition, and
  traceable material available to answer the question that emerges next.
- For a Chinese editorial Audit, keep the control sheet and audit report. Audit
  the existing article's speaking position, material band and provenance,
  macro-shape, and earliest sufficient ending retrospectively. A failed
  material gate is a finding; it does not block the audit from starting.

A defect ID, topic label, application domain, reader question, desired
takeaway, or rhetorical job is not a material ID. A clearly marked hypothetical
can illuminate one relation but cannot multiply into several material units or
justify parallel top-level sections.

Completion: a concrete route-appropriate ledger exists outside latent
reasoning. Controlled and standard routes have every required map row. A
Chinese editorial Write or substantial Rewrite has a passed material gate, an
evidenced speaking position, an opening pressure, one first local question, and
a stop condition; it has no speculative future section map. `Passed` means the
editorial ledger records the scope band, required count, qualifying material
IDs with provenance, and an explicit decision before prose begins. A Chinese
editorial Audit records the same evidence retrospectively in its audit report
and dispositions every failure.

### 4. Transform from spine to sentence

For controlled documents and standard explanations, resolve organization before
local polish: argument spine, sections, paragraphs, then sentences or Chinese
discourse units.

- **Write:** draft only from the bound evidence and maps.
- **Rewrite:** change the smallest span that resolves a named defect.
- **Audit:** attach each finding to an active Concept or project-policy gate and
  show a safe correction when the evidence permits one.

For a Chinese editorial Write or substantial Rewrite, draft prose-first from
the evidenced speaking position and opening material. After each
material-bearing passage, record what new thing the reader now knows and the
question that naturally follows. Use the next traceable material that answers
or changes that question. Stop when the opening pressure has become an answer,
choice, consequence, or honest unknown. Choose the title and any navigation
headings only after the prose path exists.

Keep deliberate asymmetry, repetition, long sentences, dialogue, questions,
metaphor, humor, asides, and recap when their map records a reader function.
Return an already-fit source unchanged. After a merge, split, move, or deletion,
rerun the meaning lock for the affected span.

Treat several application domains in the prompt as coverage targets rather
than an article outline. Use one supported case or process as the anchor and
transfer briefly to the other domains unless the user explicitly asks for an
exhaustive comparison or separate modules.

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

Update the selected ledger, and the audit report for Audit, with post-draft
passage or section decisions, Concept bindings, warning dispositions, and the
earliest sufficient ending. In the Chinese editorial workflow, build this map
retrospectively from the prose; do not reward the draft for matching an outline
that existed before it. If these rows are absent, the draft has not passed the
post-draft phase even when its route receipt and checker are clean.

For a Markdown file, run:

```bash
python3 scripts/check_text.py <file> --kind <document-kind> \
  --profile <controlled|clear|natural|strict-ste> --language auto \
  --workflow <controlled-document|standard-explanation|chinese-editorial> \
  [--author-voice]
```

Use the `natural` checker profile plus `--author-voice` for a qualified
`author-voice` run. If its requested genre also selects `chinese-editorial`,
keep that workflow for the macro-shape review; the flag prevents generic
editorial surface bans from overriding the qualified sample. English and
Chinese have separate declared language scopes; mixed or unsupported languages
retain the cross-script document layer and report any narrower status honestly.
Treat all thresholds and pattern matches as review candidates. Pass `--workflow
chinese-editorial` only when that route was selected.

Completion: every post-draft pointer was followed; the receipt contains the
exhaustive active Concept set; document and language statuses are recorded
separately; every hard finding is resolved; every warning is corrected or
dispositioned against the maps; no checker result is used as a truth, quality,
conformance, or authorship verdict. When the Chinese long-form review is active,
each retained passage adds material, answers a live question, or performs an
indispensable operation; the macro-template review is complete; and the
earliest sufficient ending is the final rhetorical close.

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
