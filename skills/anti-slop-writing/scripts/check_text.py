#!/usr/bin/env python3
"""Profile-aware checks for fidelity-first technical and explanatory writing.

The document layer reports reproducible Markdown structure evidence across
scripts. The language layer has declared English and Chinese scopes: English
adds grammar, pattern, count, and cadence heuristics; Chinese adds conservative
sentence-boundary and cadence candidates. An explicit chinese-editorial
workflow adds a small declared set of editorial shape and surface controls
without importing English word limits or an authorship score. Neither layer
certifies ASD-STE100 conformance, decides whether a statement is true, detects
AI authorship, or judges semantic redundancy. Exit 4 means that the document
layer ran but the language layer was not supported.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from itertools import combinations
from pathlib import Path
from typing import Iterable


KINDS = ("procedure", "description", "explanation", "safety", "general-technical")
PROFILES = ("auto", "controlled", "clear", "natural", "strict-ste")
LANGUAGES = ("auto", "en", "zh")
WORKFLOWS = (
    "auto",
    "controlled-document",
    "standard-explanation",
    "chinese-editorial",
)
AUTO_PROFILE = {
    "procedure": "controlled",
    "safety": "controlled",
    "description": "clear",
    "explanation": "clear",
    "general-technical": "clear",
}
CONTROLLED_LIMITS = {
    "procedure": 20,
    "safety": 20,
    "description": 25,
    "explanation": 25,
    "general-technical": 25,
}
CLEAR_LIMITS = {
    "procedure": 30,
    "safety": 25,
    "description": 35,
    "explanation": 35,
    "general-technical": 35,
}
PROFILE_POLICY: dict[str, dict[str, str | None]] = {
    "strict-ste": {
        "semicolon": "hard",
        "contraction": "hard",
        "latin": "warning",
        "bare_this": "warning",
        "passive": "warning",
        "ing": "warning",
        "sentence_length": "hard",
        "paragraph_length": "hard",
    },
    "controlled": {
        "semicolon": "warning",
        "contraction": "warning",
        "latin": "warning",
        "bare_this": "warning",
        "passive": "warning",
        "ing": "warning",
        "sentence_length": "warning",
        "paragraph_length": "warning",
    },
    "clear": {
        "semicolon": None,
        "contraction": None,
        "latin": None,
        "bare_this": "warning",
        "passive": None,
        "ing": None,
        "sentence_length": "warning",
        "paragraph_length": "warning",
    },
    "natural": {
        "semicolon": None,
        "contraction": None,
        "latin": None,
        "bare_this": "warning",
        "passive": None,
        "ing": None,
        "sentence_length": None,
        "paragraph_length": None,
    },
}

CONTRACTION_RE = re.compile(
    r"\b(?:"
    r"aren't|can't|couldn't|didn't|doesn't|don't|hadn't|hasn't|haven't|"
    r"he'd|he'll|he's|isn't|it's|mustn't|shan't|she'd|she'll|she's|"
    r"shouldn't|that's|there's|they'd|they'll|they're|they've|wasn't|"
    r"we'd|we'll|we're|we've|weren't|what's|who's|won't|wouldn't|"
    r"you'd|you'll|you're|you've"
    r")\b",
    re.IGNORECASE,
)
PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+"
    r"(?:\w+\s+){0,2}\w+(?:ed|en)\b",
    re.IGNORECASE,
)
LATIN_RE = re.compile(r"(?<!\w)(?:e\.g\.|i\.e\.|etc\.)(?!\w)", re.IGNORECASE)
BARE_THIS_RE = re.compile(
    r"\bthis\s+(?:is|was|can|could|will|would|has|had|does|did|may|might|must|"
    r"should)\b",
    re.IGNORECASE,
)
ENGLISH_CORRECTIVE_PAIR_RE = re.compile(
    r"\b(?:not(?:\s+(?:just|merely|only))?|isn't|aren't|wasn't|weren't)\b"
    r"[^.!?\n]{1,100}\b(?:but|rather)\b",
    re.IGNORECASE,
)
CHINESE_CORRECTIVE_FAMILY_RE = re.compile(
    r"而不是|不等于|并非|(?:并|也|都|就|绝)?不是"
)
CHINESE_CORRECTIVE_PAIR_RE = re.compile(
    r"(?:不是|并非)[^。！？\n]{0,80}(?:而是|而在于)"
)
CHINESE_REVEAL_FRAME_RE = re.compile(
    r"(?:你|人们|大家|很多人)(?:一直|常常|往往|可能)?(?:以为|觉得)"
    r"[^。！？\n]{1,80}(?:其实|实际上|后来才发现|回头才发现)"
    r"|(?:看似|乍看|表面上?)[^。！？\n]{1,80}(?:其实|实则|实际上|真正)"
    r"|(?:真正的)?(?:问题|重点|关键)(?:其实|从来)?(?:并)?不(?:在于|是)"
    r"[^。！？\n]{1,80}(?:而在于|而是|才是)"
    r"|(?:答案|事实|真相)[^。！？\n]{0,30}(?:恰恰相反|其实(?:是|在于)|却(?:是|在于))"
)
CHINESE_INSIGHT_SIGNPOST_RE = re.compile(
    r"这(?:也|就)?(?:说明|意味着|表明)"
    r"|这就是[^。！？\n]{0,30}(?:关键|问题|区别|价值|第一性原理)"
    r"|真正(?:的)?(?:问题|目标|答案|关键|价值|力量|转折|区别)"
    r"|真正(?:有用|需要|想要|值得)"
    r"|最(?:关键|重要|容易忽略|常见)(?:的)?(?:一步|动作|问题|是)"
    r"|更(?:关键|重要|实用)(?:的)?(?:是|理解)"
    r"|(?:简单说|换句话说|说到底|归根结底)"
)
CHINESE_EDITORIAL_PIVOT_RE = re.compile(
    r"(?:并)?不是[^。！？\n]{0,90}(?:而是|而在于)"
    r"|并非[^。！？\n]{0,90}而是"
    r"|不在于[^。！？\n]{0,90}而在于"
    r"|与其说[^。！？\n]{0,90}(?:不如|毋宁|倒不如)"
)
CHINESE_EDITORIAL_REVEAL_RE = re.compile(
    r"(?:你|人们|大家|很多人)(?:一直|常常|往往|可能)?(?:以为|觉得)"
    r"[^。！？\n]{1,80}(?:其实|实际上|后来才发现|回头才发现)"
    r"|(?:看似|乍看|表面上?)[^。！？\n]{1,80}(?:其实|实则|实际上)"
    r"|[^，。！？\n]{1,16}不重要，(?:重要|要紧)的是"
)
CHINESE_EDITORIAL_HARD_STOP_RE = re.compile(r"说白了|说穿了|先说结论")
CHINESE_EDITORIAL_JARGON_RE = re.compile(
    r"赋能|抓手|商业闭环|价值闭环|能力沉淀|拉通|底层逻辑|顶层设计"
    r"|认知跃迁|价值释放|降本增效|内容矩阵|全链路|组合拳|打开想象空间"
    r"|关键命题|深层逻辑|技术底座|认知增量|迭代闭环"
)
CHINESE_EDITORIAL_CTA_RE = re.compile(
    r"(?:下次|从今天|今天就|现在就)[^。！？\n]{0,50}(?:试|开始|写下|拿出|行动)"
    r"|(?:最后|请)?记住(?:一句|这句|一点)"
)
CHINESE_DIRECT_SPEECH_COLON_RE = re.compile(
    r"((?:^|[，,。！？；;]\s*)"
    r"(?:我|我们|你|你们|他|她|他们|她们|作者|记者|负责人|研究者|"
    r"受访者|发言人|"
    r"(?:[赵钱孙李周吴郑王冯陈蒋沈韩杨朱秦尤许何吕施张孔曹严华金"
    r"魏陶姜戚谢邹喻柏水窦章云苏潘葛范彭郎鲁韦昌马苗凤花方俞任袁"
    r"柳唐罗薛伍余米贝姚孟顾尹江钟蔡田胡凌霍虞万支柯管卢莫经房裘"
    r"缪干解应宗丁宣邓郁单杭洪包诸左石崔吉龚程嵇邢裴陆荣翁荀羊甄"
    r"曲封芮储靳汲邴糜松井段富巫乌焦巴弓牧隗山谷侯宓蓬全班仰秋仲"
    r"伊宫宁仇栾暴甘厉戎祖武符刘景詹束龙叶幸司韶郜黎蓟薄印宿白怀"
    r"蒲台从鄂索咸籍赖卓蔺屠蒙池乔阴胥能苍双闻莘党翟谭贡劳逄姬申"
    r"扶堵冉宰郦雍郤璩桑桂濮牛寿通边扈燕冀浦尚农温别庄晏柴瞿阎充"
    r"慕连茹习艾鱼容向古易慎戈庾终暨居衡步都耿满弘匡国文寇广禄阙"
    r"东欧利师巩聂晁勾敖融冷訾辛阚那简饶空曾毋沙乜养鞠须丰巢关蒯"
    r"相查后荆红游竺权逯盖益桓公][\u3400-\u4DBF\u4E00-\u9FFF]{1,2})|"
    r"(?:欧阳|太史|端木|上官|司马|东方|独孤|南宫|万俟|闻人|夏侯|"
    r"诸葛|尉迟|公羊|赫连|澹台|皇甫|宗政|濮阳|公冶|太叔|申屠|"
    r"公孙|慕容|仲孙|钟离|长孙|宇文|司徒|鲜于|司空)[\u3400-\u4DBF\u4E00-\u9FFF]{1,2}|"
    r"[^，,。！？；;：:\s]{1,12}(?:先生|女士|老师|教授|经理|主任)|"
    r"[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,2})\s*"
    r"(?:说|问|回答|答道|写道|喊道|表示|补充道|解释道|提醒道)\s*)[：:]"
)
CHINESE_MACHINE_FIELD_RE = re.compile(
    r"^\s*(?:[-*+]\s*)?(?:[A-Za-z_][A-Za-z0-9_.\-]{0,31}|"
    r"状态|版本|标识|编号|代码|错误码|模式|类型|阶段|优先级|负责人|"
    r"所有者)\s*[：:]\s*"
    r"[A-Za-z0-9_\u3400-\u4DBF\u4E00-\u9FFF.\-/+ ]{1,64}"
    r"\s*[。.!]?\s*$"
)
METHOD_HEADING_RE = re.compile(
    r"方法|步法|步骤|框架|实操|如何|怎么做"
)
APPLICATION_HEADING_RE = re.compile(
    r"^(?:(?:用在|应用于|迁移到|落到)(?:工作|学习|生活)"
    r"(?:中|里|上|场景|实践|应用|[：:]|\s|$)|"
    r"(?:工作|学习|生活)(?:中的|里的|场景|实践|应用|[：:]|\s|$))"
)
ING_ALLOWLIST = {
    "during",
    "lighting",
    "mating",
    "missing",
    "opening",
    "remaining",
    "routing",
    "servicing",
    "something",
}
IMPERATIVE_VERBS = {
    "add",
    "adjust",
    "apply",
    "attach",
    "check",
    "clean",
    "close",
    "compare",
    "connect",
    "continue",
    "copy",
    "create",
    "delete",
    "disconnect",
    "do",
    "examine",
    "find",
    "install",
    "keep",
    "make",
    "measure",
    "move",
    "open",
    "put",
    "read",
    "record",
    "remove",
    "replace",
    "run",
    "save",
    "select",
    "set",
    "start",
    "stop",
    "turn",
    "use",
    "verify",
    "write",
}


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    concept_id: str
    line: int
    message: str
    excerpt: str


@dataclass(frozen=True)
class Sentence:
    line: int
    text: str


@dataclass
class DocumentBlock:
    kind: str
    line: int
    end_line: int
    text: str
    items: int = 1


@dataclass
class DocumentSection:
    index: int
    line: int
    end_line: int
    level: int
    heading: str
    parent_index: int | None
    explicit: bool = True
    blocks: list[DocumentBlock] = field(default_factory=list)
    children: list[int] = field(default_factory=list)


@dataclass(frozen=True)
class PatternRule:
    code: str
    concept_id: str
    pattern: re.Pattern[str]
    message: str
    cluster: str
    profile_minimums: dict[str, int]


HEADING_RE = re.compile(
    r"^\s{0,3}(#{1,6})(?:[ \t]+|$)(.*?)[ \t]*#*[ \t]*$"
)
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)]|[A-Za-z][.)])\s+(.+)$")
OUTLINE_PREFIX_RE = re.compile(
    r"^\s*(?:"
    r"第[一二三四五六七八九十百零〇两\d]+[章节部分篇]"
    r"|[一二三四五六七八九十百零〇两]+[、.．)]"
    r"|\d{1,2}(?:\.\d+)*(?:[、.．):：]\s*|\s+(?=\S))"
    r")\s*"
)
ENDING_HEADING_PREFIXES = (
    "结论",
    "总结",
    "小结",
    "结语",
    "最后",
    "收尾",
    "下一步",
    "从今天开始",
    "现在开始",
    "行动建议",
    "conclusion",
    "summary",
    "closing",
    "finalthought",
    "finalword",
    "nextstep",
    "starttoday",
    "whatnext",
    "takeaway",
    "keytakeaway",
)
PROCESS_NOTE_PREFIX_RE = re.compile(
    r"^\s*(?:(?:写作|改写|编辑|处理)说明|(?:writing|editing|rewrite) notes?)[：:]",
    re.IGNORECASE,
)
PROCESS_NOTE_INTERNAL_RE = re.compile(
    r"\b(?:write|rewrite|audit|checker|profile|concept|asd-ste100)\b|路径完成|合规",
    re.IGNORECASE,
)


def load_slop_patterns(skill_root: Path) -> list[PatternRule]:
    path = skill_root / "data" / "slop-patterns.json"
    records = json.loads(path.read_text(encoding="utf-8"))
    rules: list[PatternRule] = []
    for item in records:
        profile_minimums = item.get("profiles") or {
            "strict-ste": 1,
            "controlled": 1,
            "clear": 1,
            "natural": 1,
        }
        rules.append(
            PatternRule(
                code=item["id"],
                concept_id=item.get("concept_id", "quality/anti-slop-gates"),
                pattern=re.compile(item["pattern"], re.IGNORECASE),
                message=item["message"],
                cluster=item.get("cluster", item["id"]),
                profile_minimums={
                    str(profile): int(minimum)
                    for profile, minimum in profile_minimums.items()
                },
            )
        )
    return rules


def mask_protected_spans(line: str) -> str:
    """Mask secondhand text and exact-token Markdown structures."""
    protected = line
    protected = re.sub(r"`[^`]*`", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"!\[[^\]]*\]\([^)]+\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"\[[^\]]+\]\([^)]+\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"<https?://[^>]+>", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"https?://\S+", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"\[\^[^\]]+\]|\[\d+\]", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r"“[^”]*”", " PROTECTED_TOKEN ", protected)
    protected = re.sub(r'"(?:\\.|[^"\\])*"', " PROTECTED_TOKEN ", protected)
    return protected


def visible_lines(text: str) -> list[tuple[int, str]]:
    """Return editable prose while blanking protected Markdown structures."""
    result: list[tuple[int, str]] = []
    in_fence = False
    in_frontmatter = False
    frontmatter_done = False
    in_comment = False

    for number, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()

        if number == 1 and stripped == "---":
            in_frontmatter = True
            result.append((number, ""))
            continue
        if in_frontmatter:
            result.append((number, ""))
            if stripped == "---":
                in_frontmatter = False
                frontmatter_done = True
            continue
        if not frontmatter_done and number > 1:
            frontmatter_done = True

        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            result.append((number, ""))
            continue
        if in_fence:
            result.append((number, ""))
            continue

        if in_comment:
            result.append((number, ""))
            if "-->" in raw:
                in_comment = False
            continue
        if "<!--" in raw:
            result.append((number, ""))
            if "-->" not in raw:
                in_comment = True
            continue

        if stripped.startswith(("#", ">")):
            result.append((number, ""))
            continue
        if re.match(r"^\s*\[[^\]]+\]:\s+", raw):
            result.append((number, ""))
            continue
        if re.fullmatch(r"\|?[\s:|-]+\|?", stripped):
            result.append((number, ""))
            continue
        if stripped.startswith("|") and stripped.endswith("|"):
            result.append((number, ""))
            continue

        line = mask_protected_spans(raw)
        line = re.sub(r"^\s*(?:[-*+]|\d+[.)]|[A-Za-z][.)])\s+", "", line)
        result.append((number, line))

    return result


def heading_label(text: str) -> str:
    """Normalize a heading for script-agnostic structural comparison."""
    label = unicodedata.normalize("NFKC", text)
    label = re.sub(r"`([^`]*)`", r"\1", label)
    label = re.sub(r"!?(?:\[([^\]]*)\])\([^)]+\)", r"\1", label)
    label = OUTLINE_PREFIX_RE.sub("", label)
    label = re.sub(r"\s+", " ", label).strip().casefold()
    return label


def heading_key(text: str) -> str:
    return "".join(char for char in heading_label(text) if char.isalnum())


def surface_key(text: str) -> str:
    """Return a Unicode-compatible surface fingerprint, not a semantic key."""
    normalized = unicodedata.normalize("NFKC", text).casefold()
    normalized = normalized.replace("protected_token", "")
    return "".join(char for char in normalized if char.isalnum())


def append_document_block(
    section: DocumentSection,
    kind: str,
    line: int,
    text: str,
    *,
    items: int = 1,
    merge_with_previous: bool,
) -> None:
    if (
        merge_with_previous
        and section.blocks
        and section.blocks[-1].kind == kind
        and section.blocks[-1].end_line == line - 1
    ):
        block = section.blocks[-1]
        block.end_line = line
        block.text = f"{block.text}\n{text}" if text else block.text
        block.items += items
        return
    section.blocks.append(DocumentBlock(kind, line, line, text, items))


def parse_document_structure(text: str) -> tuple[list[DocumentSection], dict[str, int]]:
    """Parse conservative Markdown blocks without tokenizing the prose language."""
    raw_lines = text.splitlines()
    total_lines = len(raw_lines)
    sections = [
        DocumentSection(
            index=0,
            line=1,
            end_line=total_lines,
            level=0,
            heading="",
            parent_index=None,
            explicit=False,
        )
    ]
    current_index = 0
    heading_stack: list[int] = []
    in_frontmatter = False
    frontmatter_done = False
    in_fence = False
    fence_marker = ""
    in_comment = False
    previous_was_blank = True

    for number, raw in enumerate(raw_lines, start=1):
        stripped = raw.strip()

        if number == 1 and stripped == "---":
            in_frontmatter = True
            previous_was_blank = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
                frontmatter_done = True
            previous_was_blank = True
            continue
        if not frontmatter_done and number > 1:
            frontmatter_done = True

        if in_comment:
            if "-->" in raw:
                in_comment = False
            previous_was_blank = True
            continue
        if "<!--" in raw:
            if "-->" not in raw:
                in_comment = True
            previous_was_blank = True
            continue

        fence_match = re.match(r"^\s{0,3}(`{3,}|~{3,})", raw)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
                append_document_block(
                    sections[current_index],
                    "code",
                    number,
                    "",
                    merge_with_previous=False,
                )
            elif marker[0] == fence_marker:
                in_fence = False
                fence_marker = ""
            previous_was_blank = True
            continue
        if in_fence:
            previous_was_blank = True
            continue

        heading_match = HEADING_RE.match(raw)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            while heading_stack and sections[heading_stack[-1]].level >= level:
                closed = heading_stack.pop()
                sections[closed].end_line = number - 1
            parent_index = heading_stack[-1] if heading_stack else None
            section_index = len(sections)
            sections.append(
                DocumentSection(
                    index=section_index,
                    line=number,
                    end_line=total_lines,
                    level=level,
                    heading=title,
                    parent_index=parent_index,
                )
            )
            if parent_index is not None:
                sections[parent_index].children.append(section_index)
            heading_stack.append(section_index)
            current_index = section_index
            previous_was_blank = True
            continue

        if not stripped:
            previous_was_blank = True
            continue
        if re.match(r"^\s*\[[^\]]+\]:\s+", raw):
            previous_was_blank = True
            continue
        if re.fullmatch(r"\s{0,3}(?:-{3,}|\*{3,}|_{3,})\s*", raw):
            previous_was_blank = True
            continue

        section = sections[current_index]
        list_match = LIST_ITEM_RE.match(raw)
        if list_match:
            append_document_block(
                section,
                "list",
                number,
                mask_protected_spans(list_match.group(1)),
                merge_with_previous=not previous_was_blank,
            )
        elif stripped.startswith(">"):
            append_document_block(
                section,
                "quote",
                number,
                "",
                merge_with_previous=not previous_was_blank,
            )
        elif stripped.startswith("|") and stripped.endswith("|"):
            append_document_block(
                section,
                "table",
                number,
                mask_protected_spans(stripped),
                merge_with_previous=not previous_was_blank,
            )
        else:
            append_document_block(
                section,
                "paragraph",
                number,
                mask_protected_spans(raw),
                merge_with_previous=not previous_was_blank,
            )
        previous_was_blank = False

    while heading_stack:
        sections[heading_stack.pop()].end_line = total_lines

    stats = {
        "headings_checked": len(sections) - 1,
        "sections_checked": len(sections) - 1,
        "blocks_checked": sum(len(section.blocks) for section in sections),
    }
    return sections, stats


def section_blocks(
    section: DocumentSection, sections: list[DocumentSection]
) -> list[DocumentBlock]:
    blocks = list(section.blocks)
    for candidate in sections[1:]:
        if section.line < candidate.line <= section.end_line:
            blocks.extend(candidate.blocks)
    return sorted(blocks, key=lambda block: (block.line, block.end_line))


def section_surface_text(
    section: DocumentSection, sections: list[DocumentSection]
) -> str:
    parts: list[tuple[int, str]] = []
    for candidate in sections[1:]:
        if section.line < candidate.line <= section.end_line:
            parts.append((candidate.line, candidate.heading))
    for block in section_blocks(section, sections):
        if block.kind != "code":
            parts.append((block.line, block.text))
    return "\n".join(value for _, value in sorted(parts) if value)


def character_ngrams(text: str, size: int = 4) -> set[str]:
    if len(text) < size:
        return {text} if text else set()
    return {text[index : index + size] for index in range(len(text) - size + 1)}


def section_shape(section: DocumentSection) -> tuple[tuple[str, int], ...]:
    shape = tuple((block.kind, block.items) for block in section.blocks)
    if section.children:
        shape += (("child-section", len(section.children)),)
    return shape


def shape_complexity(section: DocumentSection) -> int:
    return (
        len(section.blocks)
        + len(section.children)
        + sum(
            max(0, block.items - 1)
            for block in section.blocks
            if block.kind in {"list", "table"}
        )
    )


def is_ending_heading(heading: str) -> bool:
    key = heading_key(heading)
    return any(key.startswith(prefix) for prefix in ENDING_HEADING_PREFIXES)


def add_document_structure_findings(
    text: str,
    workflow: str,
) -> tuple[list[Finding], dict[str, int]]:
    """Find structure evidence without claiming semantic or authorship judgment."""
    sections, stats = parse_document_structure(text)
    explicit_sections = sections[1:]
    findings: list[Finding] = []
    concept_id = "signals/discourse"
    exact_section_pairs: set[frozenset[int]] = set()

    editable = [(line_no, line) for line_no, line in visible_lines(text) if line.strip()]
    for line_no, line in editable[-3:]:
        if PROCESS_NOTE_PREFIX_RE.search(line) and PROCESS_NOTE_INTERNAL_RE.search(line):
            findings.append(
                Finding(
                    "warning",
                    "DOC-INTERNAL-PROCESS-RESIDUE",
                    concept_id,
                    line_no,
                    "Remove internal route, profile, checker, or conformance metadata from the finished artifact.",
                    excerpt(line),
                )
            )

    previous: DocumentSection | None = None
    for section in explicit_sections:
        if not heading_label(section.heading):
            findings.append(
                Finding(
                    "warning",
                    "DOC-EMPTY-HEADING",
                    concept_id,
                    section.line,
                    "Give this heading a reader-facing label or remove it.",
                    excerpt(section.heading or "#" * section.level),
                )
            )
        if previous is not None and section.level > previous.level + 1:
            findings.append(
                Finding(
                    "warning",
                    "DOC-HEADING-LEVEL-JUMP",
                    concept_id,
                    section.line,
                    (
                        f"Heading level jumps from H{previous.level} to "
                        f"H{section.level}; confirm the hierarchy."
                    ),
                    excerpt(section.heading),
                )
            )
        previous = section
        if not section.blocks and not section.children:
            findings.append(
                Finding(
                    "warning",
                    "DOC-EMPTY-SECTION",
                    concept_id,
                    section.line,
                    "This leaf section has no content; complete it or remove the heading.",
                    excerpt(section.heading),
                )
            )

    siblings: dict[int | None, list[DocumentSection]] = defaultdict(list)
    for section in explicit_sections:
        siblings[section.parent_index].append(section)

    for sibling_group in siblings.values():
        headings: dict[str, list[DocumentSection]] = defaultdict(list)
        for section in sibling_group:
            key = heading_key(section.heading)
            if key:
                headings[key].append(section)
        for duplicates in headings.values():
            for duplicate in duplicates[1:]:
                first = duplicates[0]
                findings.append(
                    Finding(
                        "warning",
                        "DOC-DUPLICATE-HEADING",
                        concept_id,
                        duplicate.line,
                        (
                            f"This sibling heading repeats line {first.line}; "
                            "confirm that the sections have distinct jobs."
                        ),
                        excerpt(duplicate.heading),
                    )
                )

        numbered = [
            section
            for section in sibling_group
            if OUTLINE_PREFIX_RE.match(unicodedata.normalize("NFKC", section.heading))
        ]
        if workflow == "chinese-editorial" and len(numbered) >= 4:
            findings.append(
                Finding(
                    "warning",
                    "DOC-NUMBERED-SURVEY",
                    "signals/chinese-longform-review",
                    numbered[0].line,
                    (
                        f"This sibling group contains {len(numbered)} numbered "
                        "article sections. Confirm that the sequence comes from "
                        "material dependencies rather than an introductory survey template."
                    ),
                    excerpt(" | ".join(section.heading for section in numbered[:6])),
                )
            )

        method_sections = [
            section
            for section in sibling_group
            if METHOD_HEADING_RE.search(heading_label(section.heading))
        ]
        application_sections = [
            section
            for section in sibling_group
            if APPLICATION_HEADING_RE.search(heading_label(section.heading))
        ]
        matrix_candidate: tuple[DocumentSection, list[DocumentSection]] | None = None
        if workflow == "chinese-editorial":
            for method_section in method_sections:
                following_applications = [
                    section
                    for section in application_sections
                    if section.line > method_section.line
                ]
                if len(following_applications) >= 3:
                    matrix_candidate = (method_section, following_applications)
                    break
        if matrix_candidate is not None:
            method_section, following_applications = matrix_candidate
            findings.append(
                Finding(
                    "warning",
                    "DOC-TUTORIAL-APPLICATION-MATRIX",
                    "signals/chinese-longform-review",
                    method_section.line,
                    (
                        "A method heading is followed by three or more application-domain "
                        "headings. Keep this matrix only for an explicitly requested modular "
                        "guide with independent material in every domain."
                    ),
                    excerpt(
                        " | ".join(
                            section.heading
                            for section in ([method_section] + following_applications[:4])
                        )
                    ),
                )
            )

        payloads = {
            section.index: surface_key(section_surface_text(section, sections))
            for section in sibling_group
        }
        ngram_cache = {
            section.index: character_ngrams(payloads[section.index])
            for section in sibling_group
            if len(payloads[section.index]) >= 100
        }
        for left, right in combinations(sibling_group, 2):
            left_text = payloads[left.index]
            right_text = payloads[right.index]
            if min(len(left_text), len(right_text)) < 60:
                continue
            if left_text == right_text:
                exact_section_pairs.add(frozenset((left.index, right.index)))
                findings.append(
                    Finding(
                        "warning",
                        "DOC-EXACT-DUPLICATE-SECTION",
                        concept_id,
                        right.line,
                        (
                            "This section has the same normalized surface text as "
                            f"the sibling at line {left.line}."
                        ),
                        excerpt(right.heading),
                    )
                )
                continue
            length_ratio = min(len(left_text), len(right_text)) / max(
                len(left_text), len(right_text)
            )
            if min(len(left_text), len(right_text)) < 100 or length_ratio < 0.65:
                continue
            left_ngrams = ngram_cache[left.index]
            right_ngrams = ngram_cache[right.index]
            union = left_ngrams | right_ngrams
            shared = left_ngrams & right_ngrams
            jaccard = len(shared) / len(union) if union else 0.0
            overlap = len(shared) / min(len(left_ngrams), len(right_ngrams))
            if jaccard < 0.72 and overlap < 0.90:
                continue
            findings.append(
                Finding(
                    "warning",
                    "DOC-NEAR-SURFACE-SECTION",
                    concept_id,
                    right.line,
                    (
                        f"This section closely reuses the surface text at line {left.line} "
                        f"(4-gram Jaccard {jaccard:.2f}, overlap {overlap:.2f}); review the pair."
                    ),
                    excerpt(right.heading),
                )
            )

        shapes: dict[tuple[tuple[str, int], ...], list[DocumentSection]] = defaultdict(
            list
        )
        for section in sibling_group:
            if shape_complexity(section) >= 4:
                shapes[section_shape(section)].append(section)
        for repeated in shapes.values():
            if len(repeated) < 3:
                continue
            locations = ", ".join(str(section.line) for section in repeated)
            findings.append(
                Finding(
                    "warning",
                    "DOC-REPEATED-SECTION-SHAPE",
                    concept_id,
                    repeated[0].line,
                    (
                        f"Sibling sections at lines {locations} share the same "
                        "nontrivial block shape; confirm that the symmetry helps "
                        "comparison."
                    ),
                    excerpt(" | ".join(section.heading for section in repeated)),
                )
            )

        trailing_start = max(0, len(sibling_group) - 3)
        endings = [
            section
            for position, section in enumerate(sibling_group)
            if position >= trailing_start and is_ending_heading(section.heading)
        ]
        if len(endings) >= 2:
            locations = ", ".join(
                f"line {section.line} ({section.heading})" for section in endings
            )
            findings.append(
                Finding(
                    "warning",
                    "DOC-MULTIPLE-ENDING-CANDIDATES",
                    concept_id,
                    endings[0].line,
                    (
                        "Several ending-like sibling headings appear in the "
                        "final section group: " + locations
                    ),
                    excerpt(" | ".join(section.heading for section in endings)),
                )
            )
        elif workflow == "chinese-editorial" and len(endings) == 1:
            findings.append(
                Finding(
                    "warning",
                    "DOC-GENERIC-ENDING-CANDIDATE",
                    "signals/chinese-longform-review",
                    endings[0].line,
                    (
                        "This final sibling has an ending-like heading. Keep it only when "
                        "it performs a distinct reader job that the last material-bearing "
                        "section cannot complete."
                    ),
                    excerpt(endings[0].heading),
                )
            )

    blocks_by_key: dict[
        str, list[tuple[DocumentSection, DocumentBlock]]
    ] = defaultdict(list)
    for section in sections:
        for block in section.blocks:
            if block.kind not in {"paragraph", "list", "table"}:
                continue
            key = surface_key(block.text)
            if len(key) >= 60:
                blocks_by_key[key].append((section, block))
    for duplicates in blocks_by_key.values():
        first_section, first = duplicates[0]
        for duplicate_section, duplicate in duplicates[1:]:
            if frozenset(
                (first_section.index, duplicate_section.index)
            ) in exact_section_pairs:
                continue
            findings.append(
                Finding(
                    "warning",
                    "DOC-EXACT-DUPLICATE-BLOCK",
                    concept_id,
                    duplicate.line,
                    f"This block repeats the normalized surface text at line {first.line}.",
                    excerpt(duplicate.text),
                )
            )

    findings.sort(key=lambda item: (item.line, item.code))
    return findings, stats


def iter_paragraphs(lines: Iterable[tuple[int, str]]) -> Iterable[list[tuple[int, str]]]:
    paragraph: list[tuple[int, str]] = []
    for item in lines:
        if not item[1].strip():
            if paragraph:
                yield paragraph
                paragraph = []
            continue
        paragraph.append(item)
    if paragraph:
        yield paragraph


def split_english_sentences(lines: list[tuple[int, str]]) -> list[Sentence]:
    sentences: list[Sentence] = []
    for paragraph in iter_paragraphs(lines):
        start_line = paragraph[0][0]
        joined = " ".join(value.strip() for _, value in paragraph)
        parts = re.split(r"(?<=[.!?])\s+|:\s+", joined)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                sentences.append(Sentence(start_line, cleaned))
    return sentences


def split_chinese_sentences(lines: list[tuple[int, str]]) -> list[Sentence]:
    """Split Chinese prose conservatively at full sentence punctuation.

    This is surface evidence only. Chinese discourse-unit boundaries can occur
    inside or across these spans and still require model or human review.
    """
    sentences: list[Sentence] = []
    for paragraph in iter_paragraphs(lines):
        start_line = paragraph[0][0]
        joined = " ".join(value.strip() for _, value in paragraph)
        parts = re.findall(r".+?(?:[。！？!?]+[”’」』）》】]*|$)", joined)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                sentences.append(Sentence(start_line, cleaned))
    return sentences


def ste_word_count(text: str) -> int:
    """Approximate Issue 9 counting without claiming linguistic parsing."""
    protected = mask_protected_spans(text)
    protected = re.sub(r"\([^()]*\)", " PROTECTED_TOKEN ", protected)
    protected = re.sub(
        r"\b\d+(?:[.,]\d+)?\s*(?:%|°[CF]?|[A-Za-zΩµ/.-]+)\b",
        " MEASURE_TOKEN ",
        protected,
    )
    tokens = re.findall(
        r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*|[^\W_]+(?:-[^\W_]+)*",
        protected,
        flags=re.UNICODE,
    )
    return len(tokens)


def excerpt(text: str, limit: int = 120) -> str:
    flat = re.sub(r"\s+", " ", text).strip()
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def is_han_character(char: str) -> bool:
    codepoint = ord(char)
    return (
        0x3400 <= codepoint <= 0x4DBF
        or 0x4E00 <= codepoint <= 0x9FFF
        or 0xF900 <= codepoint <= 0xFAFF
        or 0x20000 <= codepoint <= 0x323AF
    )


def detect_language(lines: list[tuple[int, str]]) -> str:
    prose = " ".join(value for _, value in lines)
    latin = 0
    han = 0
    other_alphabetic = 0
    for char in prose:
        if is_han_character(char):
            han += 1
            continue
        if not char.isalpha():
            continue
        name = unicodedata.name(char, "")
        if "LATIN" in name:
            latin += 1
        else:
            other_alphabetic += 1
    if han:
        if other_alphabetic:
            return "mixed-unsupported"
        if latin:
            if latin >= 20 and latin >= han * 4:
                return "en-mixed"
            return "zh-mixed"
        return "zh"
    if other_alphabetic and latin:
        if latin >= 20 and latin >= other_alphabetic * 4:
            return "en-mixed"
        return "mixed-unsupported"
    if other_alphabetic:
        return "unsupported"
    if latin:
        return "en"
    return "unknown"


def resolve_profile(args: argparse.Namespace) -> str:
    if args.strict:
        if args.profile not in {"auto", "strict-ste"}:
            raise ValueError("--strict cannot be combined with a non-strict --profile")
        return "strict-ste"
    if args.profile == "auto":
        if args.workflow == "chinese-editorial":
            return "natural"
        return AUTO_PROFILE[args.kind]
    return args.profile


def add_pattern_findings(
    lines: list[tuple[int, str]], rules: list[PatternRule], profile: str
) -> list[Finding]:
    findings: list[Finding] = []
    for paragraph in iter_paragraphs(lines):
        joined = " ".join(value.strip() for _, value in paragraph)
        matches = {rule.code: list(rule.pattern.finditer(joined)) for rule in rules}
        cluster_counts: dict[str, int] = {}
        for rule in rules:
            cluster_counts[rule.cluster] = cluster_counts.get(rule.cluster, 0) + len(
                matches[rule.code]
            )
        for rule in rules:
            minimum = rule.profile_minimums.get(profile)
            rule_matches = matches[rule.code]
            if not minimum or not rule_matches:
                continue
            if cluster_counts[rule.cluster] < minimum:
                continue
            match = rule_matches[0]
            findings.append(
                Finding(
                    "warning",
                    rule.code,
                    rule.concept_id,
                    paragraph[0][0],
                    rule.message,
                    excerpt(match.group(0)),
                )
            )
    return findings


def add_line_findings(
    lines: list[tuple[int, str]], rules: list[PatternRule], profile: str
) -> list[Finding]:
    findings: list[Finding] = []
    policy = PROFILE_POLICY[profile]
    for line_no, line in lines:
        if not line.strip():
            continue
        if policy["semicolon"] and ";" in line:
            findings.append(
                Finding(
                    str(policy["semicolon"]),
                    "PUNCT-SEMICOLON",
                    "rules/punctuation-and-count",
                    line_no,
                    "Use separate sentences or a clear list in controlled prose.",
                    excerpt(line),
                )
            )
        if policy["contraction"] and CONTRACTION_RE.search(line):
            findings.append(
                Finding(
                    str(policy["contraction"]),
                    "SENT-CONTRACTION",
                    "rules/sentences",
                    line_no,
                    "Use the full form in controlled prose.",
                    excerpt(line),
                )
            )
        if policy["latin"] and LATIN_RE.search(line):
            findings.append(
                Finding(
                    str(policy["latin"]),
                    "AMB-LATIN",
                    "rules/writing-practices",
                    line_no,
                    "Use the English phrase or a finite list.",
                    excerpt(line),
                )
            )
        if policy["bare_this"] and BARE_THIS_RE.search(line):
            findings.append(
                Finding(
                    str(policy["bare_this"]),
                    "AMB-BARE-THIS",
                    "rules/writing-practices",
                    line_no,
                    "Name the referent after 'this' when more than one reading is possible.",
                    excerpt(line),
                )
            )
        passive = PASSIVE_RE.search(line) if policy["passive"] else None
        if passive:
            findings.append(
                Finding(
                    str(policy["passive"]),
                    "VERB-PASSIVE-CANDIDATE",
                    "rules/verbs",
                    line_no,
                    "Identify the agent when responsibility matters.",
                    excerpt(passive.group(0)),
                )
            )
        if policy["ing"]:
            for token in re.findall(r"\b[A-Za-z]+ing\b", line, flags=re.IGNORECASE):
                if token.lower() not in ING_ALLOWLIST:
                    findings.append(
                        Finding(
                            str(policy["ing"]),
                            "VERB-ING-CANDIDATE",
                            "rules/verbs",
                            line_no,
                            "Confirm that the -ing form is accurate in controlled prose.",
                            token,
                        )
                    )
    findings.extend(add_pattern_findings(lines, rules, profile))
    return findings


def english_opening_key(text: str) -> tuple[str, ...]:
    tokens = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text.lower())
    return tuple(tokens[:2])


def first_pattern_line(
    lines: list[tuple[int, str]], patterns: tuple[re.Pattern[str], ...]
) -> int:
    for line_no, line in lines:
        if any(pattern.search(line) for pattern in patterns):
            return line_no
    return lines[0][0] if lines else 1


def add_english_cadence_findings(
    lines: list[tuple[int, str]], kind: str, profile: str
) -> list[Finding]:
    if kind not in {"description", "explanation", "general-technical"} or profile not in {
        "clear",
        "natural",
    }:
        return []

    findings: list[Finding] = []
    for paragraph in iter_paragraphs(lines):
        sentences = split_english_sentences(paragraph)
        short_run: list[Sentence] = []
        for sentence in sentences + [Sentence(paragraph[0][0], "")]:
            if sentence.text and ste_word_count(sentence.text) <= 5:
                short_run.append(sentence)
                continue
            if len(short_run) >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-STACCATO-RUN",
                        "signals/cadence",
                        short_run[0].line,
                        "Connect or vary the clipped run unless the cadence is deliberate.",
                        excerpt(" ".join(item.text for item in short_run)),
                    )
                )
            short_run = []

        keys = [english_opening_key(sentence.text) for sentence in sentences]
        start = 0
        while start < len(keys):
            end = start + 1
            while end < len(keys) and keys[end] and keys[end] == keys[start]:
                end += 1
            if keys[start] and end - start >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-REPEATED-OPENING",
                        "signals/cadence",
                        sentences[start].line,
                        "Vary the sentence openings unless repetition carries meaning.",
                        excerpt(" ".join(item.text for item in sentences[start:end])),
                    )
                )
            start = end

    prose = " ".join(value.strip() for _, value in lines if value.strip())
    corrective_pairs = list(ENGLISH_CORRECTIVE_PAIR_RE.finditer(prose))
    if len(corrective_pairs) >= 3:
        findings.append(
            Finding(
                "warning",
                "CADENCE-REPEATED-CORRECTIVE-FRAME",
                "signals/cadence",
                first_pattern_line(lines, (ENGLISH_CORRECTIVE_PAIR_RE,)),
                (
                    f"The draft uses {len(corrective_pairs)} corrective-negation "
                    "frames. Keep each only when it resolves a distinct, real contrast."
                ),
                excerpt(" | ".join(match.group(0) for match in corrective_pairs[:3])),
            )
        )
    return findings


def chinese_surface_length(text: str) -> int:
    """Return a cadence-only surface size, never a writing limit."""
    han_count = sum(is_han_character(char) for char in text)
    non_han = "".join(" " if is_han_character(char) else char for char in text)
    token_count = len(re.findall(r"[A-Za-z0-9]+", non_han))
    return han_count + token_count


def chinese_opening_key(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text)
    match = re.search(r"[\u3400-\u4DBF\u4E00-\u9FFF]+|[A-Za-z]+", normalized)
    if not match:
        return ""
    token = match.group(0)
    if is_han_character(token[0]):
        return token[:3] if len(token) >= 2 else ""
    return token.casefold() if len(token) >= 2 else ""


def add_chinese_cadence_findings(
    lines: list[tuple[int, str]],
    kind: str,
    profile: str,
    workflow: str,
    author_voice: bool,
    heading_lines: list[tuple[int, str]] | None = None,
) -> list[Finding]:
    if kind not in {"description", "explanation", "general-technical"} or profile not in {
        "clear",
        "natural",
    }:
        return []

    findings: list[Finding] = []
    for paragraph in iter_paragraphs(lines):
        sentences = split_chinese_sentences(paragraph)
        short_run: list[Sentence] = []
        for sentence in sentences + [Sentence(paragraph[0][0], "")]:
            if sentence.text and chinese_surface_length(sentence.text) <= 6:
                short_run.append(sentence)
                continue
            if len(short_run) >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-STACCATO-RUN",
                        "signals/cadence",
                        short_run[0].line,
                        "Review this run of compact Chinese units; keep it when the separate beats carry a reader function.",
                        excerpt("".join(item.text for item in short_run)),
                    )
                )
            short_run = []

        keys = [chinese_opening_key(sentence.text) for sentence in sentences]
        start = 0
        while start < len(keys):
            end = start + 1
            while end < len(keys) and keys[end] and keys[end] == keys[start]:
                end += 1
            if keys[start] and end - start >= 3:
                findings.append(
                    Finding(
                        "warning",
                        "CADENCE-REPEATED-OPENING",
                        "signals/cadence",
                        sentences[start].line,
                        "Review the repeated Chinese surface opening; preserve it when it carries topic continuity or deliberate emphasis.",
                        excerpt("".join(item.text for item in sentences[start:end])),
                    )
                )
            start = end

        if (
            profile == "natural"
            and workflow == "chinese-editorial"
            and not author_voice
        ):
            for sentence in sentences:
                clauses = [
                    clause.strip()
                    for clause in re.split(r"[，、；,;]", sentence.text)
                    if chinese_surface_length(clause) >= 3
                ]
                run = 1
                for previous, current in zip(clauses, clauses[1:]):
                    previous_key = chinese_opening_key(previous)
                    current_key = chinese_opening_key(current)
                    if previous_key and current_key and previous_key == current_key:
                        run += 1
                        if run >= 3:
                            findings.append(
                                Finding(
                                    "warning",
                                    "ZH-EDITORIAL-ISOMORPHIC-TRIAD",
                                    "signals/chinese-longform-review",
                                    sentence.line,
                                    "Review this three-part isomorphic Chinese construction; keep it only for a real model or exhaustive set.",
                                    excerpt(sentence.text),
                                )
                            )
                            break
                    else:
                        run = 1

    if (
        profile == "natural"
        and workflow == "chinese-editorial"
        and not author_voice
    ):
        editorial_lines = list(lines)
        if heading_lines:
            editorial_lines.extend(heading_lines)
        for line_no, line in sorted(editorial_lines):
            if not line.strip():
                continue
            punctuation_line = line
            punctuation_line = re.sub(r"(?<=\d)[：:](?=\d)", "", punctuation_line)
            punctuation_line = CHINESE_DIRECT_SPEECH_COLON_RE.sub(
                r"\1", punctuation_line
            )
            if CHINESE_MACHINE_FIELD_RE.fullmatch(punctuation_line):
                punctuation_line = punctuation_line.replace("：", "").replace(":", "")
            if "：" in punctuation_line or ":" in punctuation_line:
                findings.append(
                    Finding(
                        "hard",
                        "ZH-EDITORIAL-COLON",
                        "signals/chinese-longform-review",
                        line_no,
                        "In Chinese editorial prose, reserve a colon for direct speech; rewrite this prompt-like or explanatory colon.",
                        excerpt(line),
                    )
                )
            if "—" in line or "–" in line:
                findings.append(
                    Finding(
                        "hard",
                        "ZH-EDITORIAL-DASH",
                        "signals/chinese-longform-review",
                        line_no,
                        "Remove the editorial em dash or connection-mark dash and state the relation in ordinary syntax.",
                        excerpt(line),
                    )
                )
            pivot = CHINESE_EDITORIAL_PIVOT_RE.search(line)
            if pivot:
                findings.append(
                    Finding(
                        "hard",
                        "ZH-EDITORIAL-STOCK-PIVOT",
                        "signals/chinese-longform-review",
                        line_no,
                        "State the supported judgment directly; do not deliver a stock correction-and-reveal frame.",
                        excerpt(pivot.group(0)),
                    )
                )
            hard_stop = CHINESE_EDITORIAL_HARD_STOP_RE.search(line)
            if hard_stop:
                findings.append(
                    Finding(
                        "hard",
                        "ZH-EDITORIAL-HARD-STOP",
                        "signals/chinese-longform-review",
                        line_no,
                        "Remove the performative lead-in and give the fact or judgment directly.",
                        excerpt(hard_stop.group(0)),
                    )
                )
            reveal = CHINESE_EDITORIAL_REVEAL_RE.search(line)
            if reveal:
                findings.append(
                    Finding(
                        "warning",
                        "ZH-EDITORIAL-REVEAL",
                        "signals/chinese-longform-review",
                        line_no,
                        "Confirm that sourced material records a real change of belief; otherwise state the judgment without casting the reader as mistaken.",
                        excerpt(reveal.group(0)),
                    )
                )
            jargon = CHINESE_EDITORIAL_JARGON_RE.search(line)
            if jargon:
                findings.append(
                    Finding(
                        "warning",
                        "ZH-EDITORIAL-JARGON",
                        "signals/chinese-longform-review",
                        line_no,
                        "Replace report or model jargon with the actor, action, amount, condition, or consequence unless this is the required technical term.",
                        excerpt(jargon.group(0)),
                    )
                )
            cta = CHINESE_EDITORIAL_CTA_RE.search(line)
            if cta:
                findings.append(
                    Finding(
                        "warning",
                        "ZH-EDITORIAL-GENERIC-CTA",
                        "signals/chinese-longform-review",
                        line_no,
                        "Remove this generic invitation or maxim unless the user requested an action prompt as a separate terminal job.",
                        excerpt(cta.group(0)),
                    )
                )

    prose = " ".join(value.strip() for _, value in lines if value.strip())
    family_matches = list(CHINESE_CORRECTIVE_FAMILY_RE.finditer(prose))
    pair_matches = list(CHINESE_CORRECTIVE_PAIR_RE.finditer(prose))
    reveal_matches = list(CHINESE_REVEAL_FRAME_RE.finditer(prose))
    construction_count = len(family_matches) + len(reveal_matches)
    if construction_count >= 3:
        findings.append(
            Finding(
                "warning",
                "CADENCE-REPEATED-CORRECTIVE-FRAME",
                "signals/cadence",
                first_pattern_line(
                    lines,
                    (
                        CHINESE_CORRECTIVE_PAIR_RE,
                        CHINESE_CORRECTIVE_FAMILY_RE,
                        CHINESE_REVEAL_FRAME_RE,
                    ),
                ),
                (
                    f"全文出现 {construction_count} 个纠正或揭示式构式候选"
                    f"（{len(family_matches)} 个否定构式、"
                    f"{len(pair_matches)} 个完整否定对照、"
                    f"{len(reveal_matches)} 个语义变体）。"
                    "仅在每处都解决不同且真实的误解、比较或边界时保留。"
                ),
                excerpt(
                    " / ".join(
                        match.group(0)
                        for match in (family_matches + reveal_matches)[:6]
                    )
                ),
            )
        )

    signpost_matches = list(CHINESE_INSIGHT_SIGNPOST_RE.finditer(prose))
    if len(signpost_matches) >= 4:
        findings.append(
            Finding(
                "warning",
                "CADENCE-REPEATED-INSIGHT-SIGNPOST",
                "signals/cadence",
                first_pattern_line(lines, (CHINESE_INSIGHT_SIGNPOST_RE,)),
                (
                    f"全文出现 {len(signpost_matches)} 个洞察路标候选。"
                    "检查它们是否真的引出新材料或推理；若只给普通判断抬高语气，"
                    "直接陈述判断。"
                ),
                excerpt(" / ".join(match.group(0) for match in signpost_matches[:6])),
            )
        )
    return findings


def add_english_structure_findings(
    lines: list[tuple[int, str]], kind: str, profile: str
) -> tuple[list[Finding], list[Sentence]]:
    findings: list[Finding] = []
    sentences = split_english_sentences(lines)
    policy = PROFILE_POLICY[profile]
    limit = CLEAR_LIMITS[kind] if profile == "clear" else CONTROLLED_LIMITS[kind]
    length_severity = policy["sentence_length"]
    length_concept = {
        "procedure": "rules/procedures",
        "safety": "rules/safety",
        "description": "rules/descriptions",
        "explanation": "rules/descriptions",
        "general-technical": "rules/descriptions",
    }[kind]

    if length_severity:
        for sentence in sentences:
            count = ste_word_count(sentence.text)
            if count > limit:
                findings.append(
                    Finding(
                        str(length_severity),
                        "COUNT-SENTENCE",
                        length_concept,
                        sentence.line,
                        f"Heuristic count is {count} words; the {profile} review threshold is {limit}.",
                        excerpt(sentence.text),
                    )
                )

    if kind in {"procedure", "safety"}:
        for sentence in sentences:
            lowered = sentence.text.lower()
            first_match = re.match(r"^[^a-z]*([a-z]+)", lowered)
            first = first_match.group(1) if first_match else ""
            if first not in IMPERATIVE_VERBS:
                continue
            second = re.search(
                r"\band\s+(" + "|".join(sorted(IMPERATIVE_VERBS)) + r")\b",
                lowered,
            )
            if second:
                findings.append(
                    Finding(
                        "warning",
                        "PROC-MULTI-ACTION",
                        "rules/procedures",
                        sentence.line,
                        "Confirm that both actions occur together or split the instruction.",
                        excerpt(sentence.text),
                    )
                )

    paragraph_severity = policy["paragraph_length"]
    if kind in {"description", "explanation", "general-technical"} and paragraph_severity:
        paragraph_limit = 10 if profile == "clear" else 6
        for paragraph in iter_paragraphs(lines):
            paragraph_sentences = split_english_sentences(paragraph)
            if len(paragraph_sentences) > paragraph_limit:
                findings.append(
                    Finding(
                        str(paragraph_severity),
                        "PARA-SENTENCES",
                        "rules/descriptions",
                        paragraph[0][0],
                        f"Paragraph has {len(paragraph_sentences)} sentences; the {profile} review threshold is {paragraph_limit}.",
                        excerpt(" ".join(item[1] for item in paragraph)),
                    )
                )

    findings.extend(add_english_cadence_findings(lines, kind, profile))
    return findings, sentences


def add_chinese_structure_findings(
    lines: list[tuple[int, str]],
    kind: str,
    profile: str,
    workflow: str,
    author_voice: bool,
    heading_lines: list[tuple[int, str]] | None = None,
) -> tuple[list[Finding], list[Sentence]]:
    sentences = split_chinese_sentences(lines)
    findings = add_chinese_cadence_findings(
        lines,
        kind,
        profile,
        workflow,
        author_voice,
        heading_lines=heading_lines,
    )
    return findings, sentences


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--kind", choices=KINDS, required=True)
    parser.add_argument("--profile", choices=PROFILES, default="auto")
    parser.add_argument("--language", choices=LANGUAGES, default="auto")
    parser.add_argument(
        "--workflow",
        choices=WORKFLOWS,
        default="auto",
        help=(
            "Select route-specific checks. Auto keeps editorial-only controls "
            "inactive; use chinese-editorial for that explicit workflow."
        ),
    )
    parser.add_argument(
        "--author-voice",
        action="store_true",
        help=(
            "Preserve a qualified author sample's surface choices. Editorial "
            "macro-shape checks remain active, but generic ZH-EDITORIAL surface "
            "rules do not override the sample."
        ),
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Backward-compatible alias for --profile strict-ste.",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument(
        "--fail-on-warning",
        action="store_true",
        help="Return exit status 3 when warnings remain and no hard finding exists.",
    )
    return parser.parse_args(argv)


def emit(payload: dict[str, object], output_format: str) -> None:
    if output_format == "json":
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return
    structure_analysis = payload["structure_analysis"]
    language_analysis = payload["language_analysis"]
    assert isinstance(structure_analysis, dict)
    assert isinstance(language_analysis, dict)
    print(
        f"checked={payload['path']} kind={payload['kind']} "
        f"profile={payload['profile']} workflow={payload['workflow']} "
        f"author_voice={str(payload['author_voice']).lower()} "
        f"language={payload['language']} "
        f"status={payload['analysis_status']} outcome={payload['outcome']} "
        f"structure={structure_analysis['status']} "
        f"language_checks={language_analysis['status']} "
        f"hard={payload['summary']['hard']} warning={payload['summary']['warning']}"
    )
    for raw in payload["findings"]:
        item = raw
        print(
            f"{item['severity'].upper()} {item['code']} line {item['line']}: "
            f"{item['message']} [{item['excerpt']}] ({item['concept_id']})"
        )
    print(str(payload["note"]))


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    if not args.path.is_file():
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 2
    try:
        profile = resolve_profile(args)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.kind == "safety" and profile in {"clear", "natural"}:
        print("error: safety text requires controlled or strict-ste profile", file=sys.stderr)
        return 2
    if args.author_voice and profile != "natural":
        print("error: --author-voice requires --profile natural", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    lines = visible_lines(text)
    detected_language = detect_language(lines)
    language = args.language if args.language != "auto" else detected_language
    if args.workflow == "auto":
        workflow = (
            "controlled-document"
            if args.kind in {"procedure", "safety"}
            else "standard-explanation"
        )
    else:
        workflow = args.workflow
    if profile == "strict-ste" and language not in {"en", "en-mixed", "unknown"}:
        print(
            "error: strict-ste is English-only; use controlled for Chinese or another language",
            file=sys.stderr,
        )
        return 2

    if args.language == "en":
        language_family = "en"
    elif args.language == "zh":
        language_family = "zh"
    elif detected_language in {"en", "en-mixed"}:
        language_family = "en"
    elif detected_language in {"zh", "zh-mixed"}:
        language_family = "zh"
    else:
        language_family = None
    if workflow == "chinese-editorial":
        if args.kind not in {"description", "explanation", "general-technical"}:
            print(
                "error: chinese-editorial workflow requires description, "
                "explanation, or general-technical kind",
                file=sys.stderr,
            )
            return 2
        if language_family != "zh":
            print(
                "error: chinese-editorial workflow requires Chinese or "
                "Chinese-dominant text",
                file=sys.stderr,
            )
            return 2

    document_findings, document_stats = add_document_structure_findings(text, workflow)
    language_supported = language_family is not None
    language_findings: list[Finding] = []
    sentences: list[Sentence] = []
    if language_family == "en":
        skill_root = Path(__file__).resolve().parents[1]
        rules = load_slop_patterns(skill_root)
        language_findings.extend(add_line_findings(lines, rules, profile))
        english_structure_findings, sentences = add_english_structure_findings(
            lines, args.kind, profile
        )
        language_findings.extend(english_structure_findings)
    elif language_family == "zh":
        parsed_sections, _ = parse_document_structure(text)
        heading_lines = [
            (section.line, mask_protected_spans(section.heading))
            for section in parsed_sections[1:]
            if section.heading.strip()
        ]
        chinese_structure_findings, sentences = add_chinese_structure_findings(
            lines,
            args.kind,
            profile,
            workflow,
            args.author_voice,
            heading_lines=heading_lines,
        )
        language_findings.extend(chinese_structure_findings)

    findings = document_findings + language_findings
    findings.sort(key=lambda item: (item.line, item.severity != "hard", item.code))

    hard_count = sum(item.severity == "hard" for item in findings)
    warning_count = sum(item.severity == "warning" for item in findings)
    structure_hard = sum(item.severity == "hard" for item in document_findings)
    structure_warning = sum(
        item.severity == "warning" for item in document_findings
    )
    language_hard = sum(item.severity == "hard" for item in language_findings)
    language_warning = sum(
        item.severity == "warning" for item in language_findings
    )
    if hard_count:
        outcome = "changes-required"
    elif warning_count:
        outcome = "review"
    elif not language_supported and detected_language != "unknown":
        outcome = "unsupported"
    else:
        outcome = "no-change-candidate"

    if language_supported:
        analysis_status = "complete"
        language_status = "complete"
    elif detected_language == "unknown":
        analysis_status = "no-prose"
        language_status = "no-prose"
    else:
        analysis_status = "partial"
        language_status = "unsupported"

    structure_analysis = {
        "status": "complete",
        **document_stats,
        "summary": {"hard": structure_hard, "warning": structure_warning},
        "scope": (
            "Markdown heading tree, empty sections, exact and near-surface "
            "reuse, repeated block shape, and explicit competing endings; the "
            "chinese-editorial workflow also checks numbered surveys, "
            "tutorial/application matrices, and generic terminal sections"
        ),
    }
    language_analysis = {
        "status": language_status,
        "language": language,
        "mode": "forced" if args.language != "auto" else "auto",
        "sentences_checked": len(sentences),
        "summary": {"hard": language_hard, "warning": language_warning},
        "scope": (
            "English grammar, wording patterns, sentence counts, and cadence"
            if language_family == "en"
            else (
                "Chinese sentence boundaries, cadence, and conservative "
                "repeated-structure candidates; the explicit chinese-editorial "
                "workflow adds declared hard constructions under the natural "
                "profile unless a qualified --author-voice run protects the "
                "sample; no English word limits or authorship score"
                if language_family == "zh"
                else "No supported English or Chinese language layer"
            )
        ),
    }

    if language_status == "unsupported":
        note = (
            "Document structure checks completed. English and Chinese language "
            "checks were skipped; semantic contribution and coherence still "
            "require model or manual review."
        )
    elif language_status == "no-prose":
        note = (
            "Document structure checks completed, but no editable alphabetic prose "
            "was available for language checks."
        )
    elif language_family == "zh":
        note = (
            "Chinese structure and cadence warnings are conservative review "
            "candidates. Only the explicit chinese-editorial workflow under the "
            "natural profile enforces the declared editorial punctuation, "
            "stock-pivot, and hard-stop rules as hard findings; --author-voice "
            "keeps those generic surface rules inactive for a qualified sample. "
            "Neither layer is "
            "an authorship or quality score; proposition relations, movement, and "
            "paragraph handoffs still require model or manual review."
        )
    else:
        note = (
            "Structure evidence is deterministic or thresholded surface evidence; "
            "grammar, counts, cadence, and wording patterns are heuristic. Manual "
            "meaning and section-contribution review remains required."
        )

    payload = {
        "path": str(args.path),
        "kind": args.kind,
        "profile_requested": args.profile,
        "profile": profile,
        "strict": profile == "strict-ste",
        "language_requested": args.language,
        "language": language,
        "workflow_requested": args.workflow,
        "workflow": workflow,
        "author_voice": args.author_voice,
        "language_family": language_family,
        "language_detection": "unicode-script-heuristic",
        "analysis_status": analysis_status,
        "outcome": outcome,
        "counts_are_heuristic": True,
        "sentences_checked": len(sentences),
        "summary": {"hard": hard_count, "warning": warning_count},
        "structure_analysis": structure_analysis,
        "language_analysis": language_analysis,
        "active_concepts": sorted({item.concept_id for item in findings}),
        "findings": [asdict(item) for item in findings],
        "note": note,
    }
    emit(payload, args.format)

    if hard_count:
        return 2
    if analysis_status == "partial":
        return 4
    if warning_count and args.fail_on_warning:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
