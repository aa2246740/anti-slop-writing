---
type: Language Overlay
title: Chinese editorial nonfiction
description: Generates Chinese long-form nonfiction from enough traceable material, a source-bounded speaker, and the reader's next local question.
status: draft
stale_after: 2027-08-05
generated:
  by: openai-codex/2026-08-06
  at: 2026-08-06T12:00:00+08:00
sources:
  - id: human-writing-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/SKILL.md
    title: human-writing skill
    author: KKKKhazix
    last_modified: 2026-08-05
  - id: human-writing-forum-prose-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/forum-prose.md
    title: human-writing Chinese long-form reference
    author: KKKKhazix
    last_modified: 2026-08-05
  - id: human-writing-reality-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/reality.md
    title: human-writing reality boundary reference
    author: KKKKhazix
    last_modified: 2026-08-05
  - id: human-writing-formats-4fda173
    resource: https://github.com/KKKKhazix/human-writing/blob/4fda173f3fef7fb808f3eba991eeb2528ea4b189/human-writing/references/formats.md
    title: human-writing format reference
    author: KKKKhazix
    last_modified: 2026-08-05
tags: [chinese, editorial, long-form, nonfiction, material, voice, movement]
---

# Chinese editorial nonfiction

Use this Concept as the primary drafting engine when the
`chinese-editorial` workflow is active. Its positive target is **situated
movement**: a source-bounded person follows concrete material far enough to
form a judgment, and each passage creates the question or consequence that
makes the next passage timely.

This Concept overrides the generic pre-draft section map, argument spine, and
menu of essay shapes for this workflow. Meaning lock, protected claims, source
boundaries, terminology, and safety rules still govern every sentence.

## Applicability

Activate this workflow for Chinese or Chinese-dominant whole-document
nonfiction meant to be read as an article: a conceptual or educational essay,
blog post, public-account article, forum-style long answer, commentary, or
readable industry and technology interpretation.

Keep it inactive for procedures, safety instructions, reference entries,
release notes, API documentation, English-only writing, fiction, dialogue, and
small local edits. Use the controlled or standard explanation route for those
tasks.

## Pass the material gate

Inventory concrete material before choosing length. Count a sourced fact,
observable process stage, action, quotation, comparison, data point, supplied
experience, documented failure, cost, constraint, or later consequence. Do not
count a paraphrase, general principle, predicted implication, application
domain, rhetorical question, or new wording as another unit.

Pass the gate at the scope the evidence can carry:

- For a compact answer of about 600 Chinese characters or less, record at least
  one traceable anchor that directly supports the answer.
- For a developed answer of roughly 601–1,199 characters, record at least three
  distinct material units joined by a real process, case, tension, or
  relationship.
- For a clearly long article or a requested draft of roughly 1,200 characters
  or more, record at least five such units.

One deep case can provide several units when each is traceable and changes what
the reader can infer. Adjacent slogans, paraphrases, and hypothetical variants
do not pass at any length. Treat the character bands as scope-selection aids,
not prose quotas: when the requested genre clearly needs a developed or long
article, use the higher gate even before a target count is known.

Write the intended band, required count, actual material IDs, and `PASS` or
`FAIL` in the editorial ledger before drafting a sentence. `PASS` requires
distinct provenance, not merely the requested topic. If research supplies a
fact, retain enough citation or source identity to recover it. If a draft grows
across a higher band during revision, stop and rerun the gate; add qualified
material or cut the unsupported expansion. Never treat a nearly finished draft
as a reason to waive the higher gate.

When the material does not pass, take one available action:

1. Research public, qualified sources and count again.
2. Ask no more than three questions that can supply the missing experience,
   action, number, quotation, or judgment.
3. Narrow the question and deliver a short answer of about 600 Chinese
   characters or less.

A request to write immediately or reach a target length does not add material.
Model recall can suggest research questions but cannot serve as traceable
long-form evidence. A marked hypothetical can clarify one relationship; all
model-invented variations share one illustration budget and cannot support
parallel sections.

## Find the speaking position

Record five compact answers in the editorial ledger:

1. Who is speaking, and what supplied material or qualified source gives this
   speaker access?
2. What event, question, contradiction, or decision makes the speaker address
   this topic now?
3. Which concrete material carries the article?
4. Which judgment does the speaker own, what supports it, and where does it
   stop?
5. What will the reader most naturally ask after the opening material?

Use first person only when the access or judgment makes it truthful and useful.
Do not repair an anonymous article by adding conversational fillers, slang,
jokes, or fabricated personal detail. Voice comes from what the speaker
selects, knows, doubts, and is willing to conclude.

## Start with pressure, not a table of contents

Choose one opening that the material can support: a direct answer, a concrete
problem, a consequential choice, a sourced case already in motion, an
unexpected fact, or a judgment whose basis the reader will want to inspect.
Reach the subject quickly. Do not preview the article's sections.

Do not name two costs, three causes, four stages, or several application areas
before the material has created that classification. A genuine tutorial,
exhaustive taxonomy, or comparison can use an ordered structure when the user
asked for it and the order or parallelism is real.

Draft the first complete version as prose. Delay the title and navigation
headings until the material path exists. Add a heading only where the reader's
question, time, scale, actor, or mode actually changes; sections can be uneven,
and a short article may need no headings.

## Move by local questions

After each material-bearing passage, update the rolling cursor:

- What new fact, action, distinction, failure, or consequence did this passage
  add?
- What does the reader now ask because of that addition?
- Which unused traceable material answers or changes that question?
- Has the opening pressure already become an answer, decision, consequence, or
  honest unknown?

Use the next material only when the current passage makes it timely. Let a
claim invite its basis, an action invite its consequence, a result invite its
mechanism, a normal case invite the relevant exception, and a judgment invite
its strongest boundary. Alternate these relations as the material requires;
do not turn them into a fixed sequence.

Bring history, definitions, methods, data, and technical background into the
passage where they solve the reader's current problem. A digression returns
with evidence, scale, a counterexample, or a distinction that changes the main
judgment. Knowledge that only displays coverage leaves the draft.

## Keep application from becoming a matrix

Treat “work, learning, and life” or another list of domains as requested
coverage, not requested architecture. Choose the best-supported case or
process as the anchor. Transfer the underlying relation briefly to the other
domains inside the same movement. Give domains separate top-level sections
only when the user explicitly requests modules or comparison and each domain
has independent material.

“Make it usable” usually means the reader can recognize the relation and make a
better choice. Show that choice inside the anchor case. Use numbered steps only
when the requested artifact is a tutorial, checklist, or reproducible method
whose actions have a real dependency order. Do not add a worksheet, challenge,
self-test, or invitation to try the idea unless the user requested that
terminal job.

## Let Chinese carry the movement

Bring the person, object, or topic and its main action into reach early. Move
long causes, conditions, dates, qualifications, and examples behind the trunk
when their scope remains clear.

Let the end of one sentence hand an actor, object, result, or question to the
next. Omit a repeated subject when only one referent is possible; name it again
when several candidates compete. Repeat a stable term instead of rotating
synonyms that look like new concepts.

Use a connective when it names a relation the reader could otherwise miss.
Let sequence and reference carry ordinary continuity. Vary sentence and
paragraph length with the density of the material. Keep one sentence or
paragraph longer when the relationship needs room; let an already clear point
end quickly.

After an action, number, quotation, or result makes an inference recoverable,
stop explaining unless another sentence protects a necessary cause, boundary,
or decision. Leave the reader the steps already made available by the text.

## Finish where the material finishes

Choose the title from the position the completed article actually reaches.
Headings locate real turns; they do not announce every planned conclusion.

End when the opening pressure has changed into an answer, choice, consequence,
or honest unresolved point. Let the final material-bearing passage carry that
close. A return to the opening earns its place only when the material has
changed its meaning. Do not append another summary, maxim, uplift, action
invitation, or broader claim after the article has landed.

## Done check

The material gate passed or the artifact was narrowed. The ledger identifies a
truthful speaking position, an immediate reason to speak, an owned judgment and
limit, an opening pressure, a first local question, and a stop condition. The
draft grew through recorded local handoffs rather than a prebuilt survey. Each
retained passage adds traceable material or performs an indispensable operation
on it. Multiple application domains did not become a symmetric matrix without
independent material and explicit user need. The title, headings, and ending
were chosen from the completed path, and the text invents no experience,
source, or decorative specificity.
