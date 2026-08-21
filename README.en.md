# Anti-slop Writing

[中文](README.md) | [English](README.en.md)

[![npm version](https://img.shields.io/npm/v/anti-slop-writing.svg)](https://www.npmjs.com/package/anti-slop-writing)
[![license](https://img.shields.io/badge/license-MIT-111827.svg)](LICENSE)

Name this skill when you want it. It writes, rewrites, or audits English or Chinese technical prose, and it keeps facts still before it changes wording. The public product is the CLI: `install`, `check`, and `receipt`.

## What you do first

The skill does not run on its own. Name it in the agent:

```text
$anti-slop-writing Rewrite this technical explanation.
Preserve all numbers, identifiers, and required terminology.
```

Then run the checker on a real markdown file and read the findings, or a `no-change-candidate`:

```bash
npx anti-slop-writing check docs/samples/cooling-loop.md \
  --kind procedure --profile controlled --workflow controlled-document
```

`docs/samples/cooling-loop.md` is a fixture written for these shots. It is not a finished manual.

![Live terminal replay of check on docs/samples/cooling-loop.md](docs/screenshots/check.gif)

21 Aug 2026, xfce4-terminal in this repo, same command as above against `docs/samples/cooling-loop.md`. The replay starts on an already-open `workspace $` prompt, then the command is typed and eight warnings print. `outcome=review`, `hard=0`. This is not a pass. A zero-finding result would be a `no-change-candidate`, not a quality certificate.

![Same check after it finished](docs/screenshots/check.png)

## Install

Install the skill for Codex:

```bash
npx anti-slop-writing install
```

Install into a shared Agent Skills directory:

```bash
npx anti-slop-writing install \
  --target ~/.agents/skills/anti-slop-writing
```

Start a new agent session after installation. You need Node.js 20 or newer and Python 3.10 or newer.

Default profile: `controlled` for procedures and safety text, `clear` for descriptions and ordinary technical explanations. Chinese or Chinese-dominant whole-document editorial nonfiction defaults to `natural`. Use `author-voice` only with a qualified same-author, same-language, comparable sample. Strict ASD-STE100 work is English-only and still needs the complete official source and the project's terminology set.

## Route receipts

The skill records its selected OKF Concepts internally with SHA-256 hashes:

```bash
npx anti-slop-writing receipt \
  foundation/fit-and-modes quality/meaning-lock signals/cadence
```

![Live terminal of receipt SHA-256 hashes for three named concepts](docs/screenshots/receipt.png)

21 Aug 2026, same terminal, command above. Live JSON: one SHA-256 per `conceptId`, plus `bundleIndexSha256` and `routeSha256`. The receipt proves the declared Concept file bytes. It does not prove those files were read, or that a model used them.

A receipt is runtime evidence, not article content. Do not append it to a normal Write or Rewrite reply.

## What the checker reports, and what it does not

The checker finds review candidates. It cannot tell whether text is true, complete, safe, semantically redundant, AI-authored, or ASD-STE100 conformant. It has two deliberately separate layers:

- a Markdown structure layer that always runs: heading tree, empty sections, exact and near-surface reuse, repeated sibling shapes, and competing ending candidates;
- an English language layer for grammar, wording patterns, sentence counts, and cadence;
- a Chinese language layer for conservative sentence-boundary, cadence, and repeated correction/reveal and insight-signpost candidates. The explicit `chinese-editorial` workflow also checks numbered surveys, tutorial/application matrices, and generic terminal sections. Under the `natural` profile it applies declared hard stops for stock pivots, explanatory colons, and em dashes. It does not apply English word limits, a universal Chinese-character cap, or an authorship score.

Profiles change deterministic severity:

- `strict-ste`: source-derived punctuation and sentence controls can be hard;
- `controlled`: the same controls are review warnings;
- `clear`: ordinary contractions, semicolons, passive voice, and `-ing` forms are allowed; longer sentences use a wider review threshold;
- `natural`: turns off mechanical STE style warnings, keeps the cross-script structure layer, and applies the declared English or Chinese cadence review. Editorial hard stops stay off unless `--workflow chinese-editorial` is also selected;
- `auto`: picks `controlled` for procedure/safety, `natural` for an explicit `chinese-editorial` workflow, and `clear` otherwise.

Checker workflows are `controlled-document`, `standard-explanation`, and `chinese-editorial`. `auto` keeps editorial-only findings off unless the caller selects that route. For a qualified author sample, pass `--profile natural --author-voice`.

The language layer masks code, frontmatter, tables, blockquotes, quoted spans, links, and citations. The structure layer still records their block shape and leaves their contents alone. Language detection is a Unicode-script heuristic, not a general classifier.

Chinese and Chinese-dominant mixed prose get a complete, deliberately narrow Chinese language layer. Languages outside the declared English and Chinese scopes, or unsupported script mixtures, report `structure_analysis.status: complete`, `language_analysis.status: unsupported`, and `analysis_status: partial`, then exit 4. Structural findings stay visible. The result is not reported as a pass. A zero-finding result is a `no-change-candidate`, not a truth or quality certification.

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

The package does not include the official ASD-STE100 PDF, dictionary, examples, or logos. It also does not ship upstream prose samples or checker files, a language model, embedding model, evaluation harness, or a separate test skill. The Chinese editorial workflow and selected surface checks include attributed adaptations from the MIT-licensed `human-writing` project. See the notice.

## Important notice

This project is an original and unofficial operational adaptation of controlled-writing principles. ASD and the ASD Simplified Technical English Maintenance Group did not produce, approve, certify, or endorse this project.

ASD-STE100 Simplified Technical English is a copyright and registered trademark of the Aerospace, Security and Defence Industries Association of Europe. Read the full [third-party notice](skills/anti-slop-writing/NOTICE.md) and obtain the official standard from [asd-ste100.org](https://www.asd-ste100.org/STE_downloads.html) for strict work.

## License

The original code and original project text are available under the [MIT License](LICENSE). The license does not grant rights to ASD-STE100, its official text, dictionary, examples, logos, or trademarks.
