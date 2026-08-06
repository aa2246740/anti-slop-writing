---
type: Writing Profile
title: Clear natural prose
description: Preserve technical precision while allowing ordinary English or Chinese rhythm and syntax.
status: draft
stale_after: 2027-08-04
generated:
  by: openai-codex/2026-08-04
  at: 2026-08-04T19:28:43+08:00
sources:
  - id: wiki-ai-signs
    resource: https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1367630835
    title: Wikipedia Signs of AI writing
    author: Wikipedia contributors
    last_modified: 2026-08-04T06:32:52Z
  - id: humanizer-291
    resource: https://github.com/blader/humanizer/blob/523374dee72d67c7b2b5f858ea0094ffda49c3ac/SKILL.md
    title: Humanizer skill v2.9.1
    author: blader/humanizer contributors
    last_modified: 2026-07-22
tags: [profile, natural-prose, bilingual]
---

# Clear natural prose

Use this profile by default for descriptions, explanations, and general
technical text. Its positive target is **movement**: accurate prose whose ideas
arrive in an intelligible order, not prose that merely avoids a catalog of
alleged AI markers.

Use `clear` when explicitness and easy retrieval matter most. Use `natural`
when the document benefits from wider syntactic range, expressive pacing, or a
less standardized surface. Neither profile licenses invented detail or vague
logic.

Default Chinese or Chinese-dominant whole-document editorial nonfiction to
`natural` and route it through `signals/chinese-longform`. The material-first
editorial workflow controls its draft shape; this profile continues to protect
meaning and local clarity.

Do not infer editorial workflow merely from Chinese language plus the `natural`
profile. Reference, specification, training, implementation, author-voice, and
other retrieval-first work keeps its selected non-editorial workflow unless the
user asks for an editorial reading experience.

## Target behavior

- Preserve every protected claim, token, modality, and unknown.
- Allow language-appropriate syntax, punctuation, reference omission, and
  varied sentence length when they suit the audience.
- Vary syntax without rotating technical terms.
- Connect adjacent ideas with a real relation rather than a decorative
  transition.
- Keep deliberate emphasis, asides, metaphor, and uneven rhythm when they give
  the reader a model, contrast, pause, or other named function.
- Change no span unless a named defect affects meaning, clarity, flow, or fit.

Use [`quality/sentence-paragraph-coherence`](../quality/sentence-paragraph-coherence.md)
for planning and transformation. The selected route queues
[`signals/content`](../signals/content.md) and
[`signals/cadence`](../signals/cadence.md) until a complete draft exists. The
knowledge index adds [`signals/discourse`](../signals/discourse.md) only for its
stated whole-document or structural conditions. In review, treat isolated words
and punctuation as false-positive candidates; prefer clusters and observable
reader harm.

## Done check

Every changed span resolves a named fidelity, coherence, movement, or fit
defect. Every retained sentence and paragraph passes the active coherence map,
and every irregular feature has a reader function or remains untouched. The
result passes the no-change and overcorrection review; if no defect survives,
return the source unchanged.
