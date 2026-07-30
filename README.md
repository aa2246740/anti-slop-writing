# Anti-slop Writing

[![npm version](https://img.shields.io/npm/v/anti-slop-writing.svg)](https://www.npmjs.com/package/anti-slop-writing)
[![license](https://img.shields.io/badge/license-MIT-111827.svg)](LICENSE)

An explicitly invoked Agent Skill for writing, rewriting, and auditing clear
technical prose.

The skill controls four things:

- meaning before wording
- one stable term for one concept
- sentence structure and information density
- claims through evidence and checks

It includes a progressive knowledge tree, a control-sheet workflow, test
fixtures, and a deterministic review tool.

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

The default mode is an adapted controlled-writing workflow. Strict
ASD-STE100 work requires the complete official source and the project's
terminology set.

## Deterministic checks

Run the checker through the package:

```bash
npx anti-slop-writing check docs/procedure.md --kind procedure
```

Supported document kinds:

- `procedure`
- `description`
- `safety`
- `general-technical`

The checker finds review candidates. It cannot determine whether text is true,
complete, safe, or ASD-STE100 conformant.

Run the bundled tests:

```bash
npx anti-slop-writing test
```

You need Node.js 20 or newer and Python 3.

## What is included

```text
skills/anti-slop-writing/
├── SKILL.md
├── agents/openai.yaml
├── data/
├── fixtures/
├── references/
├── scripts/
└── templates/
```

The package does not include the official ASD-STE100 PDF, dictionary, examples,
or logos.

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
