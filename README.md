# Anti-slop Writing

[![npm version](https://img.shields.io/npm/v/anti-slop-writing.svg)](https://www.npmjs.com/package/anti-slop-writing)
[![license](https://img.shields.io/badge/license-MIT-111827.svg)](LICENSE)

An explicitly invoked Agent Skill for fidelity-first writing, rewriting, and
auditing of English or Chinese technical and explanatory prose.

The skill protects:

- facts, stance, modality, and protected tokens before wording
- one stable term for one concept
- profile fit: controlled, clear, natural, author voice, or strict STE
- sentence and paragraph movement: every retained unit advances the reader or
  performs a named function
- a load-bearing argument spine: every retained section has distinct deletion
  loss and a justified place
- a Chinese long-form nonfiction overlay that matches scope to material,
  establishes a source-bounded speaking position, selects one dominant
  movement, and lets live reader questions shape the article
- claims through evidence, no-change, and overcorrection checks

It includes native English and Chinese semantic routes, a progressive knowledge
tree, a control-sheet workflow, and a conservative surface-review tool.

## Install

Install for Codex:

```bash
npx anti-slop-writing install
```

Install into a shared Agent Skills directory:

```bash
npx anti-slop-writing install \
  --target ~/.agents/skills/anti-slop-writing
```

Start a new agent session after installation.

## Use

The skill does not run implicitly. Invoke it by name:

```text
$anti-slop-writing Rewrite this technical explanation.
Preserve all numbers, identifiers, and required terminology.
```

The default profile is `controlled` for procedures and safety text, and `clear`
for descriptions, explanations, and general technical text. Use `natural` for
wider rhetorical range and `author-voice` only with a qualified same-author,
same-language, comparable sample. English and Chinese share the fidelity,
coherence, movement, and structure protocol, then use different surface
overlays. Strict ASD-STE100 work is English-only and still requires the complete
official source and the project's terminology set.

Chinese or Chinese-dominant whole-document nonfiction additionally loads a
material-led long-form overlay. It stays inactive for English-only work,
procedures, safety text, short local edits, fiction, and dialogue, so this
branch does not turn the skill into a general creative-writing system.

## Deterministic checks

Run the checker through the package:

```bash
npx anti-slop-writing check docs/procedure.md \
  --kind procedure --profile controlled
```

Supported document kinds:

- `procedure`
- `description`
- `explanation`
- `safety`
- `general-technical`

The checker finds review candidates. It cannot determine whether text is true,
complete, safe, semantically redundant, AI-authored, or ASD-STE100 conformant.
It has two deliberately separate layers:

- a script-agnostic Markdown structure layer that always runs and reports the
  heading tree, empty sections, exact and near-surface reuse, repeated sibling
  shapes, and explicit competing-ending candidates;
- an English language layer for grammar, wording patterns, sentence counts, and
  cadence;
- a Chinese language layer for conservative sentence-boundary, cadence, and
  repeated correction/reveal and insight-signpost candidates, without English
  word limits, translated phrase blacklists, or a universal Chinese-character
  cap.

Profiles change deterministic severity:

- `strict-ste`: source-derived punctuation and sentence controls can be hard;
- `controlled`: the same controls are review warnings;
- `clear`: ordinary contractions, semicolons, passive voice, and `-ing` forms
  are allowed; longer sentences use a wider review threshold;
- `natural`: disables mechanical STE style warnings, keeps the cross-script
  structure layer, and applies the declared English or Chinese surface review;
- `auto`: selects `controlled` for procedure/safety and `clear` otherwise.

The language layer masks code, frontmatter, tables, blockquotes, quoted spans,
links, and citations. The structure layer still records their block shape while
protecting their contents. Language detection is a Unicode-script heuristic,
not a general classifier.

Chinese and Chinese-dominant mixed prose report a complete, deliberately narrow
Chinese language layer. Languages outside the declared English and Chinese
scopes, or unsupported script mixtures, report
`structure_analysis.status: complete`, `language_analysis.status: unsupported`,
and `analysis_status: partial`, then return exit 4. Structural findings remain
visible; the result is not reported as a pass. A zero-finding result is a
`no-change-candidate`, not a truth or quality certification.

The structure layer is portable because it uses only Markdown boundaries,
Unicode normalization, and character-level surface fingerprints. It does not
pretend to detect paraphrases across languages or decide whether a recap is
necessary. The skill supplies the semantic judgment through sentence/paragraph
maps and, for long explanations, a dependency-aware argument spine. Every
retained unit must add movement or perform a named reader job.

## Route receipts

The skill records its selected OKF Concepts internally with SHA-256 hashes:

```bash
npx anti-slop-writing receipt \
  foundation/fit-and-modes quality/meaning-lock signals/cadence
```

The receipt identifies the exact Concept set declared for the route and hashes
its file contents. It is runtime evidence, not article content, and is not
appended to a normal Write or Rewrite response. A hash does not prove that a
file was read or that a model used it; read events and a binding from each
Concept to a decision, artifact target, and verification provide those separate
forms of evidence.

Routes have no arbitrary Concept-count ceiling. Progressive disclosure selects
the smallest complete branch; mandatory Concepts are not dropped to satisfy a
fixed count. Planning Concepts are read before drafting; construction catalogs
and the Chinese anti-template audit are loaded only after a complete first
draft, so revision cues do not become generation prompts.

You need Node.js 20 or newer and Python 3.10 or newer.

## What is included

```text
skills/anti-slop-writing/
├── SKILL.md
├── agents/openai.yaml
├── data/
├── references/
├── scripts/
└── templates/
```

The package does not include the official ASD-STE100 PDF, dictionary, examples,
or logos. It also does not ship upstream prose samples or checkers, a language
model, embedding model, evaluation harness, or separate test skill.

## Important notice

This project is an original and unofficial operational adaptation of
controlled-writing principles. ASD and the ASD Simplified Technical English
Maintenance Group did not produce, approve, certify, or endorse this project.

ASD-STE100 Simplified Technical English is a copyright and registered
trademark of the Aerospace, Security and Defence Industries Association of
Europe. Read the full [third-party notice](skills/anti-slop-writing/NOTICE.md)
and obtain the official standard from
[asd-ste100.org](https://www.asd-ste100.org/STE_downloads.html) for strict work.

## License

The original code and original project text are available under the
[MIT License](LICENSE). The license does not grant rights to ASD-STE100,
its official text, dictionary, examples, logos, or trademarks.
