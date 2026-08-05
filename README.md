# Anti-slop Writing

[![npm version](https://img.shields.io/npm/v/anti-slop-writing.svg)](https://www.npmjs.com/package/anti-slop-writing)
[![license](https://img.shields.io/badge/license-MIT-111827.svg)](LICENSE)

An explicitly invoked Agent Skill for fidelity-first writing, rewriting, and
auditing of technical and explanatory prose.

The skill protects four things:

- facts, stance, modality, and protected tokens before wording
- one stable term for one concept
- profile fit: controlled, clear, natural, author voice, or strict STE
- load-bearing organization: every retained section has distinct deletion loss
- claims through evidence, no-change, and overcorrection checks

It includes a progressive knowledge tree, a control-sheet workflow, and a
deterministic review tool.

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
for descriptions and general technical text. Use `natural` for looser flow and
`author-voice` only with a qualified same-author, same-language, comparable
sample. Strict ASD-STE100 work still requires the complete official source and
the project's terminology set.

## Deterministic checks

Run the checker through the package:

```bash
npx anti-slop-writing check docs/procedure.md \
  --kind procedure --profile controlled
```

Supported document kinds:

- `procedure`
- `description`
- `safety`
- `general-technical`

The checker finds review candidates. It cannot determine whether text is true,
complete, safe, semantically redundant, AI-authored, or ASD-STE100 conformant.
It has two deliberately separate layers:

- a script-agnostic Markdown structure layer that always runs and reports the
  heading tree, empty sections, exact and near-surface reuse, repeated sibling
  shapes, and explicit competing-ending candidates;
- an English language layer for grammar, wording patterns, sentence counts, and
  cadence.

Profiles change deterministic severity:

- `strict-ste`: source-derived punctuation and sentence controls can be hard;
- `controlled`: the same controls are review warnings;
- `clear`: ordinary contractions, semicolons, passive voice, and `-ing` forms
  are allowed; longer sentences use a wider review threshold;
- `natural`: disables mechanical STE style warnings, keeps the cross-script
  structure layer, and applies English content, cadence, and ambiguity review
  when the language layer is supported;
- `auto`: selects `controlled` for procedure/safety and `clear` otherwise.

The language layer masks code, frontmatter, tables, blockquotes, quoted spans,
links, and citations. The structure layer still records their block shape while
protecting their contents. Language detection is a Unicode-script heuristic,
not a general classifier.

For non-English or substantially mixed prose, the result reports
`structure_analysis.status: complete`, `language_analysis.status: unsupported`,
and `analysis_status: partial`, then returns exit 4. Structural findings remain
visible; the result is not reported as a pass. A zero-finding English result is
`no-change-candidate`, not a truth or quality certification.

The structure layer is portable because it uses only Markdown boundaries,
Unicode normalization, and character-level surface fingerprints. It does not
pretend to detect paraphrases across languages or decide whether a recap is
necessary. The skill's mandatory section-contribution map supplies that model
or human judgment: every retained section must name the useful content lost if
it were deleted.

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
or logos. It also does not ship a language model, embedding model, evaluation
harness, or separate test skill.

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
