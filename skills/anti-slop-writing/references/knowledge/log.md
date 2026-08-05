# Change log

## 2026-08-05

- Added SHA-256 route receipts that identify the exact selected Concept set
  while keeping OKF selection evidence separate from proof of use.
- Added bilingual repeated-corrective-frame review, including clustered
  `not X but Y` and `不是……而是……` structures.
- Made Write and Rewrite handoff content-only by default so internal route,
  checker, and conformance metadata cannot leak into the requested artifact.
- Added native English and Chinese semantic routes for proposition, reference,
  discourse relation, movement, paragraph handoff, and boundary review.
- Added a long-form explanatory branch with a dependency-aware argument spine,
  reader-state transitions, evidence roles, example return links, and
  functional pacing.
- Replaced universal topic-sentence, paragraph-size, and English-to-Chinese
  threshold assumptions with profile- and language-conditional rules.
- Added a bounded Chinese surface-check scope without English phrase catalogs,
  word limits, character caps, or authorship scoring.
- Made section contribution and deletion loss mandatory for whole-document and
  multi-section work.
- Added script-agnostic Markdown structure checks before the English language
  gate, with separate structure and language-analysis statuses.
- Added sourced boundaries from RST, entity-grid coherence, TextTiling, Unicode
  text segmentation, and ISO 24495-1; structural evidence is not an AI score.
- Added the one-ending-per-core-claim gate and explicit merge, move, or delete
  decisions to the control sheet.

## 2026-08-04

- Added controlled, clear-natural, and author-voice profiles.
- Added content, discourse, and cadence review signals with sourced false-positive boundaries.
- Added no-change and overcorrection gates.
- Made general technical routing load naturalness concepts instead of the full controlled rule set.

## 2026-07-30

- Created the v0.2 bundle from a complete Issue 9 source review.
- Added 53 formal-rule mappings and 8 general-recommendation mappings.
- Added adapted anti-slop gates and an explicit strict-source boundary.
