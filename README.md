# Anti-slop Writing

[中文](README.md) | [English](README.en.md)

[![npm version](https://img.shields.io/npm/v/anti-slop-writing.svg)](https://www.npmjs.com/package/anti-slop-writing)
[![license](https://img.shields.io/badge/license-MIT-111827.svg)](LICENSE)

显式调用的 Agent Skill，用来写、改、审中英文技术说明，并且先保住意思。对外能跑的是 CLI：`install`、`check`、`receipt`。

## 先做什么

技能不会自己跑。在 agent 里点名：

```text
$anti-slop-writing Rewrite this technical explanation.
Preserve all numbers, identifiers, and required terminology.
```

然后对一份真实 markdown 跑检查器，看 findings，或看它报 `no-change-candidate`：

```bash
npx anti-slop-writing check docs/samples/cooling-loop.md \
  --kind procedure --profile controlled --workflow controlled-document
```

`docs/samples/cooling-loop.md` 是为本页截图写的夹具，不是成品手册。

![对本仓库 docs/samples/cooling-loop.md 跑 check 的终端回放](docs/screenshots/check.gif)

2026-08-21，在本仓库的 xfce4-terminal 里对 `docs/samples/cooling-loop.md` 跑上面这条命令。回放从已打开的 `workspace $` 提示符开始，接着键入命令并打出 8 条 warning。`outcome=review`，`hard=0`。这不是 pass。零 finding 也只是 `no-change-candidate`，不是质量证明。

![同一条 check 跑完后的终端](docs/screenshots/check.png)

## 安装

给 Codex 装技能：

```bash
npx anti-slop-writing install
```

装到共享 Agent Skills 目录：

```bash
npx anti-slop-writing install \
  --target ~/.agents/skills/anti-slop-writing
```

装完后开一轮新的 agent 会话。需要 Node.js 20+ 和 Python 3.10+。

默认 profile：程序和安全文本用 `controlled`，说明和普通技术解释用 `clear`。中文或中文占主导的整篇编辑非虚构默认 `natural`。`author-voice` 只在有合格的同作者、同语言、可比样本时使用。严格 ASD-STE100 只做英文，而且要有完整官方源和项目术语表。

## 路径回执

技能内部用 SHA-256 记录它声明选中的 OKF Concept：

```bash
npx anti-slop-writing receipt \
  foundation/fit-and-modes quality/meaning-lock signals/cadence
```

![对三个 named Concept 打印 SHA-256 的终端](docs/screenshots/receipt.png)

2026-08-21，同一台终端跑上面这条命令。输出是 live JSON：三个 `conceptId` 各带 SHA-256，另有 `bundleIndexSha256` 和 `routeSha256`。回执只证明声明的 Concept 文件字节。它不证明文件被读过，也不证明模型用过这些 Concept。

回执是运行时证据，不是正文，不要接到普通 Write / Rewrite 回复后面。

## 检查器会报什么、不会报什么

检查器找的是复查候选。它不能判断文本是否真实、完整、安全、语义重复、AI 写的，或是否符合 ASD-STE100。它有两层，故意分开：

- Markdown 结构层始终跑：标题树、空节、精确和近表面重复、重复的兄弟块形状、互相竞争的结尾候选。
- 英文语言层：语法、用词模式、句长、节奏。
- 中文语言层：保守的分句、节奏，以及重复的纠正/揭示和洞察路标候选。显式的 `chinese-editorial` workflow 还会查编号总览、教程/应用矩阵、套话收尾；在 `natural` profile 下，对套话转折、解释性冒号和破折号有已声明的硬停。它不套用英文词数上限，也不给中文设万能字数帽，更不算作者身份分。

Profile 只改确定性严重度：

- `strict-ste`：源自规范的标点和句子控制可以是 hard。
- `controlled`：同一批控制是复查 warning。
- `clear`：普通缩写、分号、被动和 `-ing` 放过；长句用更宽的复查阈值。
- `natural`：关掉机械 STE 文风警告，保留跨文种结构层，并做已声明的英文或中文节奏复查。除非同时选 `--workflow chinese-editorial`，编辑向硬停保持关闭。
- `auto`：procedure/safety 选 `controlled`；显式 `chinese-editorial` 选 `natural`；其余选 `clear`。

Workflow 是 `controlled-document`、`standard-explanation`、`chinese-editorial`。`auto` 故意让编辑向 finding 保持关闭，除非调用方显式选那条路。合格作者样本用 `--profile natural --author-voice`。

语言层会遮住代码、frontmatter、表格、引用块、引号片段、链接和文献。结构层仍记录它们的块形状，但不改内容。语言检测是 Unicode 文种启发式，不是通用分类器。

中文和中文占主导的混合文本会跑完整、但故意收窄的中文语言层。声明范围以外的语言，或不受支持的文种混合物，会报 `structure_analysis.status: complete`、`language_analysis.status: unsupported`、`analysis_status: partial`，退出码 4。结构 finding 仍可见；结果不报成 pass。零 finding 是 `no-change-candidate`，不是真实性或质量认证。

## 包含什么

```text
skills/anti-slop-writing/
├── SKILL.md
├── agents/openai.yaml
├── data/
├── references/
├── scripts/
└── templates/
```

包里没有官方 ASD-STE100 PDF、词典、例句或标志。也不带上游散文样本、检查器文件、语言模型、嵌入模型、评测框架或另一套测试 skill。中文编辑 workflow 和部分表面检查含对 MIT 许可的 `human-writing` 项目的有归属改编，见声明。

## 重要声明

本项目是对受控写作原则的原创、非官方操作改编。ASD 和 ASD Simplified Technical English Maintenance Group 没有制作、批准、认证或背书本项目。

ASD-STE100 Simplified Technical English 是 Aerospace, Security and Defence Industries Association of Europe 的版权和注册商标。读完整 [第三方声明](skills/anti-slop-writing/NOTICE.md)。做严格工作请从 [asd-ste100.org](https://www.asd-ste100.org/STE_downloads.html) 取得官方标准。

## 许可

原创代码和原创项目文本按 [MIT License](LICENSE) 提供。许可不授予 ASD-STE100、其官方文本、词典、例句、标志或商标的权利。
