#!/usr/bin/env python3
"""
build_doc_tree.py — 文档内部结构索引构建

核心目标:
  为单篇投研 Markdown 构建 **内部目录树索引**。
  这不是把文档打散成 chunks（那是 embedding 的事），
  而是为文档生成一份结构化目录, 让 LLM 在检索/阅读时:
    1. 先看目录, 定位相关章节
    2. 按需精读具体章节内容
    3. 结构元数据注入 chunk, 使向量检索结果带上下文路径

设计原则:
  - "强正则优先, 弱结构兜底":
      Phase 1: 尝试从文档中提取原生目录 (# Contents)
      Phase 2: 正则推断所有 # 标题的层级 (噪声过滤 + 层级分类)
      Phase 3: 对无标题的长段落, 按空行分段提供弱结构
  - 输出: 每个文档一份 JSON, 包含:
      · toc (目录索引): [{title, depth, line_start, line_end, char_range}]
      · tree (嵌套树): 可视化层级关系
      · section_texts: {node_id: 该节点的完整原文} (按需精读用)

使用方式:
  python scripts/build_doc_tree.py                          # 交互式
  python scripts/build_doc_tree.py --verbose                 # 详细日志
  python scripts/build_doc_tree.py --file path/to/file.md    # 单文件处理
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


# ═══════════════════════════════════════════════════════════════════
#  1. 标题分类正则 (强正则层)
# ═══════════════════════════════════════════════════════════════════

# --- 噪声标题: 直接跳过, 不进入目录 ---

ANALYST_NAME_RE = re.compile(
    r"^[A-Z][a-z]+(?:\s+[A-Z]\.?)?"
    r"(?:\s+(?:de|van|von|di|el|al|bin))?"
    r"\s+[A-Z][a-z]+$"
)
CN_ANALYST_NAME_RE = re.compile(r"^[\u4e00-\u9fff]{2,4}$")

CHART_TABLE_RE = re.compile(
    r"^(?:Chart|Table|Exhibit|Figure|EXHIBIT|FIGURE|TABLE|CHART)"
    r"\s*\d+\s*[:\.]",
    re.IGNORECASE,
)

DATE_HEADING_RE = re.compile(
    r"^(?:\d{1,2}\s+(?:January|February|March|April|May|June|July|August|"
    r"September|October|November|December)\s+\d{4}|"
    r"(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*\s+\d{1,2}/\d{1,2}|"
    r"\d{4}\s*年\s*\d{1,2}\s*月)$",
    re.IGNORECASE,
)

COPYRIGHT_RE = re.compile(r"^\(c\)\s*\d{4}", re.IGNORECASE)

SENTENCE_HEADING_RE = re.compile(
    r"\b(?:continues?|reflects?|fell|rose|increased?|decreased?|appears?|"
    r"remains?|moved?|expects?|estimates?|suggests?|indicates?|"
    r"moves?|see\b|sees?\b|driven|weighed)\b",
    re.IGNORECASE,
)

# 表格标签: "Real GDP growth (%Y)", "Headline CPI inflation (%Y)"
TABLE_LABEL_RE = re.compile(
    r"^(?:Real\s+GDP|Headline\s+CPI|Core\s+CPI|Policy\s+rates|"
    r"Fiscal\s+policy|Consumption|Trade$|Labor\s+force|"
    r"Global\s+Stock\s+Ratings)",
    re.IGNORECASE,
)

DISCLOSURE_START_RE = re.compile(
    r"^(?:Disclosure(?:s|\s+Appendix|\s+Section)?|"
    r"Reg\s+AC|"
    r"I+\.\s+REQUIRED\s+DISCLOSURES|"
    r"Important\s+Disclosures?|"
    r"Analyst\s+Certification|"
    r"CERTIFICATION|"
    r"(?:Other\s+)?Important\s+(?:Regulatory\s+)?Disclosures?|"
    r"General\s+(?:Investment\s+)?Related\s+Disclosures|"
    r"Copyright\s+and\s+General|"
    r"LEGAL|"
    r"Acronyms)$",
    re.IGNORECASE,
)

METHODOLOGY_NOISE_RE = re.compile(
    r"^(?:GS\s+Factor\s+Profile|M&A\s+Bank|Quantum|"
    r"STOCK\s+RATINGS|Global\s+Stock\s+Ratings|"
    r"AnalystStockRatings|Analyst\s+Industry\s+Views|"
    r"EQUITY\s+RATINGS\s+DEFINITIONS|"
    r"CREDIT\s+RATINGS\s+DEFINITIONS|"
    r"AUTONOMOUS\s+CREDIT\s+RESEARCH|"
    r"PRICE\s+CHARTS|CONFLICTS\s+OF\s+INTEREST|"
    r"OTHER\s+MATTERS|"
    r"Ratings(?:,|\s+)coverage\s+universe|"
    r"Ratings\s+dispersion|"
    r"Distribution\s+of\s+ratings|"
    r"Price\s+target\s+and\s+rating\s+history|"
    r"Global\s+(?:product|Economics\s+Team)|"
    r"General\s+disclosures|"
    r"Regulatory\s+disclosures|"
    r"Disclosures\s+required\s+by|"
    r"Additional\s+disclosures|"
    r"Company-specific\s+regulatory|"
    r"Rating\s+and\s+pricing\s+information|"
    r"(?:Investment\s+)?rating|"
    r"Total\s+return\s+expectation|"
    r"Bernstein\s+brand|"
    r"Autonomous\s+brand|"
    r"Contributors)$",
    re.IGNORECASE,
)

BRAND_LINE_RE = re.compile(
    r"^(?:BofA|Goldman\s+Sachs|Morgan\s+Stanley|JPMorgan|"
    r"Citi(?:group)?|UBS|HSBC|Barclays|Nomura|"
    r"Bernstein|Jefferies|Deutsche\s+Bank|"
    r"Credit\s+Suisse|Macquarie)$",
    re.IGNORECASE,
)

TOO_SHORT_RE = re.compile(r"^\S{1,4}$")

# --- 可复用降噪模式 (供外部 Hook 调用) ---
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
RIC_RE = re.compile(r"\((?:RIC|BB):[^)]+\)", re.IGNORECASE)
TICKER_BRACKET_RE = re.compile(r"\([A-Z]{1,5}(?:\.[A-Z]{1,3})?\)")
DISCLAIMER_LINE_RE = re.compile(
    r"^(?:important disclosures?|analyst certification|for important disclosures|"
    r"this communication|not an offer|investment ratings|copyright|all rights reserved|"
    r"免责声明|风险提示|评级说明)\b",
    re.IGNORECASE,
)
ANALYST_LINE_RE = re.compile(
    r"^(?:analyst|analysts|analysis by|author|authors|分析师|作者)\s*[:：]",
    re.IGNORECASE,
)
PHONE_RE = re.compile(r"\+?\d[\d\-\s]{6,}\d")


def classify_noise_line(line: str) -> list[str]:
    """Identify compliance/noise signals on a single line."""
    s = (line or "").strip()
    if not s:
        return []
    hits: list[str] = []
    if EMAIL_RE.search(s):
        hits.append("email")
    if RIC_RE.search(s):
        hits.append("ric_code")
    if TICKER_BRACKET_RE.search(s) and len(s) <= 48:
        hits.append("ticker_bracket_code")
    if ANALYST_LINE_RE.search(s) or ANALYST_NAME_RE.match(s) or CN_ANALYST_NAME_RE.match(s):
        hits.append("analyst_identity")
    if DISCLAIMER_LINE_RE.search(s) or DISCLOSURE_START_RE.search(s):
        hits.append("disclaimer")
    if PHONE_RE.search(s):
        hits.append("phone")
    return hits


def denoise_research_text(
    text: str,
    *,
    extra_noise_patterns: Optional[list[str]] = None,
) -> dict:
    """
    External denoise hook for report metadata/fact extraction.
    Removes high-confidence compliance-noise lines and returns cleaned text + pattern stats.
    """
    lines = (text or "").splitlines()
    extra_re = [re.compile(p, re.IGNORECASE) for p in (extra_noise_patterns or []) if str(p).strip()]
    kept: list[str] = []
    removed: list[dict] = []
    pattern_counter: Counter = Counter()

    for i, line in enumerate(lines, start=1):
        raw = line.rstrip("\n")
        hits = classify_noise_line(raw)
        low = raw.lower()
        for rx in extra_re:
            if rx.search(raw):
                hits.append(f"extra:{rx.pattern[:80]}")
        # Keep more context for long narrative lines even if they include minor signals.
        hard_noise = any(
            h in hits for h in ["email", "ric_code", "analyst_identity", "disclaimer", "phone"]
        )
        if hard_noise and len(raw) <= 220:
            removed.append(
                {
                    "line_no": i,
                    "line_text": raw[:260],
                    "patterns": sorted(set(hits)),
                }
            )
            for h in set(hits):
                pattern_counter[h] += 1
            continue
        kept.append(raw)

    return {
        "cleaned_text": "\n".join(kept),
        "removed_count": len(removed),
        "removed_lines": removed[:120],
        "pattern_counts": dict(pattern_counter),
    }

# --- 层级推断 ---

NUMBERED_SECTION_RE = re.compile(r"^#\d+\s*[:\.]")
ALLCAPS_SECTION_RE = re.compile(r"^[A-Z][A-Z\s&:,]{4,}$")

STANDARD_SECTION_NAMES = {
    "key takeaways", "executive summary", "summary", "overview",
    "investment implications", "investment thesis", "details",
    "key forecasts", "growth", "inflation", "monetary policy",
    "fiscal", "global trade", "alternative scenarios",
    "baseline forecasts", "country snapshots", "contents",
    "tearsheet", "selected key research", "valuation",
    "financial summary", "risk factors", "risks",
    "our global views in charts", "forecasts",
    "upcoming central bank meetings", "global strategy forecasts",
}

COUNTRY_SECTION_RE = re.compile(
    r"^(?:US|UK|China|India|Japan|Germany|France|Italy|Spain|"
    r"Canada|Australia|Brazil|Mexico|Argentina|Chile|Colombia|"
    r"Korea|Taiwan|Indonesia|Thailand|Malaysia|Philippines|"
    r"Hong Kong|Singapore|Saudi\s+Arabia|Egypt|Turkey|Israel|"
    r"Czech\s+Republic|Poland|Hungary|South\s+Africa|"
    r"Euro\s+Area|Norway|Sweden)\s*:",
    re.IGNORECASE,
)

SUB_LIST_HEADING_RE = re.compile(
    r"^(?:Industry\s+updates|All\s+things|Company-specific|"
    r"Trackers|Earnings\s+Recaps|Policy\s+Response|"
    # Alternative Scenarios 子标题
    r"Demand-driven|Productivity-driven|"
    r"Mild\s+recession|"
    # 其他常见子标题
    r"The\s+Fed|The\s+ECB|The\s+BoE|The\s+BoJ|"
    r"Flows\s+to\s+Know)\b",
    re.IGNORECASE,
)


def classify_heading(text: str, is_first: bool, in_disclosure: bool) -> str:
    """
    分类一个 H1 标题 (去掉 '# ' 前缀后的文本).

    Returns: "noise" | "disclosure_start" | "h1" | "h2" | "h3"
    """
    stripped = text.strip()

    if COPYRIGHT_RE.match(stripped):
        return "noise"
    if DISCLOSURE_START_RE.match(stripped):
        return "disclosure_start"
    if in_disclosure:
        return "noise"

    # --- 优先: 标准章节名检测 (防止被 ANALYST_NAME 误杀) ---
    lower = stripped.lower().rstrip(":")
    if lower in STANDARD_SECTION_NAMES:
        if is_first:
            return "h1"
        return "h2"

    if CHART_TABLE_RE.match(stripped):
        return "noise"
    if DATE_HEADING_RE.match(stripped):
        return "noise"
    if BRAND_LINE_RE.match(stripped):
        return "noise"
    if METHODOLOGY_NOISE_RE.match(stripped):
        return "noise"
    if ANALYST_NAME_RE.match(stripped):
        return "noise"
    if CN_ANALYST_NAME_RE.match(stripped):
        return "noise"
    if TOO_SHORT_RE.match(stripped) and not stripped.isupper():
        return "noise"
    if TABLE_LABEL_RE.match(stripped):
        return "noise"
    words = stripped.split()
    # 句子片段: >=8 词且含动词 → 大概率是图注/注释伪标题
    if len(words) >= 8 and SENTENCE_HEADING_RE.search(stripped):
        return "noise"
    # 不完整句子: 以小写字母开头
    if stripped[0].islower():
        return "noise"
    if stripped.startswith("-") or stripped.startswith("–"):
        return "noise"

    if is_first:
        return "h1"

    if ALLCAPS_SECTION_RE.match(stripped) and len(stripped) > 4:
        return "h2"
    if NUMBERED_SECTION_RE.match(stripped):
        return "h2"
    if COUNTRY_SECTION_RE.match(stripped):
        return "h3"
    if SUB_LIST_HEADING_RE.match(stripped):
        return "h3"

    if len(words) <= 8:
        return "h2"
    return "h3"


# ═══════════════════════════════════════════════════════════════════
#  2. Phase 1: 提取原生目录 (# Contents)
# ═══════════════════════════════════════════════════════════════════

CONTENTS_HEADING_RE = re.compile(r"^#\s+Contents?\s*$", re.IGNORECASE)
# 目录行: "10 Our Global Views in Charts" 或 "58 US: Emerging from Policy Uncertainty"
TOC_LINE_RE = re.compile(r"^\s*(\d{1,3})\s+(.+)$")


def extract_native_toc(lines: list[str]) -> list[dict] | None:
    """
    如果文档有 # Contents 章节, 提取原生目录.
    Returns: [{page: int, title: str}, ...] 或 None
    """
    toc_start = None
    for i, line in enumerate(lines):
        if CONTENTS_HEADING_RE.match(line):
            toc_start = i + 1
            break

    if toc_start is None:
        return None

    entries = []
    for i in range(toc_start, min(toc_start + 120, len(lines))):
        line = lines[i].strip()
        if not line:
            continue
        # 碰到下一个 # 标题, 说明目录结束
        if line.startswith("#"):
            break
        m = TOC_LINE_RE.match(line)
        if m:
            entries.append({
                "page": int(m.group(1)),
                "title": m.group(2).strip(),
            })

    return entries if entries else None


# ═══════════════════════════════════════════════════════════════════
#  3. Phase 2: 正则推断标题层级 → 构建目录索引
# ═══════════════════════════════════════════════════════════════════

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")


@dataclass
class SectionNode:
    """目录树中的一个节点."""
    node_id: str
    title: str
    depth: int             # 1=文档标题, 2=大章节, 3=子章节
    heading_type: str      # h1/h2/h3/paragraph
    line_start: int        # 该节点在原文中的起始行 (1-based)
    line_end: int = 0      # 该节点在原文中的结束行 (下一节点开始前)
    char_start: int = 0    # 字符偏移
    char_end: int = 0
    char_count: int = 0    # 该节点管辖的字符数
    children: list["SectionNode"] = field(default_factory=list)

    def to_toc_entry(self, include_children: bool = True) -> dict:
        """转为 TOC 条目 (平铺)."""
        d = {
            "node_id": self.node_id,
            "title": self.title,
            "depth": self.depth,
            "line_range": [self.line_start, self.line_end],
            "char_count": self.char_count,
        }
        if include_children and self.children:
            d["children"] = [c.to_toc_entry() for c in self.children]
        return d

    def to_flat_toc(self, result: list | None = None) -> list[dict]:
        """展开为平铺的 TOC 列表 (带缩进 depth)."""
        if result is None:
            result = []
        result.append({
            "node_id": self.node_id,
            "title": self.title,
            "depth": self.depth,
            "line_range": [self.line_start, self.line_end],
            "char_count": self.char_count,
        })
        for c in self.children:
            c.to_flat_toc(result)
        return result


def build_section_index(content: str, doc_id: str = "doc") -> dict:
    """
    核心函数: 解析 Markdown, 推断标题层级, 构建文档内部索引.

    Returns:
    {
        "doc_id": str,
        "native_toc": [...] | null,         # 原生目录 (如果有)
        "toc": [                             # 推断出的结构化目录 (平铺)
            {"node_id", "title", "depth", "line_range", "char_count"},
            ...
        ],
        "tree": {                            # 嵌套树 (含 children)
            "node_id", "title", "depth", "children": [...]
        },
        "section_texts": {                   # 各节点的完整原文
            "node_id": "section full text..."
        },
        "stats": {                           # 统计信息
            "total_sections", "max_depth", ...
        }
    }
    """
    lines = content.split("\n")

    # Phase 1: 提取原生目录
    native_toc = extract_native_toc(lines)

    # Phase 2: 正则推断
    root = SectionNode(
        node_id=f"{doc_id}.root",
        title="(root)",
        depth=0,
        heading_type="root",
        line_start=1,
    )

    stack: list[SectionNode] = [root]
    is_first_heading = True
    in_disclosure = False
    node_counter = Counter()

    # 记录所有已识别的节点及其起始行, 用于后续计算 line_end
    all_nodes_ordered: list[SectionNode] = [root]

    for line_num, line in enumerate(lines, start=1):
        m = HEADING_RE.match(line)
        if not m:
            continue

        raw_title = m.group(2).strip()
        heading_type = classify_heading(raw_title, is_first_heading, in_disclosure)

        if heading_type == "disclosure_start":
            in_disclosure = True
            continue
        if heading_type == "noise":
            continue

        if is_first_heading:
            is_first_heading = False

        depth_map = {"h1": 1, "h2": 2, "h3": 3}
        depth = depth_map.get(heading_type, 2)

        node_counter[depth] += 1
        node_id = f"{doc_id}.s{depth}_{node_counter[depth]}"

        new_node = SectionNode(
            node_id=node_id,
            title=raw_title,
            depth=depth,
            heading_type=heading_type,
            line_start=line_num,
        )

        # 回退栈到合适的父节点
        while len(stack) > 1 and stack[-1].depth >= depth:
            stack.pop()

        parent = stack[-1]
        parent.children.append(new_node)
        stack.append(new_node)
        all_nodes_ordered.append(new_node)

    # 计算每个节点的 line_end 和 char_count
    total_lines = len(lines)
    for i, node in enumerate(all_nodes_ordered):
        if i + 1 < len(all_nodes_ordered):
            node.line_end = all_nodes_ordered[i + 1].line_start - 1
        else:
            node.line_end = total_lines

    # 计算 char_start/char_end/char_count
    char_offsets = []
    offset = 0
    for line in lines:
        char_offsets.append(offset)
        offset += len(line) + 1  # +1 for \n

    for node in all_nodes_ordered:
        if node.line_start >= 1 and node.line_start <= len(char_offsets):
            node.char_start = char_offsets[node.line_start - 1]
        if node.line_end >= 1 and node.line_end <= len(char_offsets):
            node.char_end = char_offsets[min(node.line_end, len(char_offsets)) - 1]
            # 加上最后一行的长度
            if node.line_end <= len(lines):
                node.char_end += len(lines[node.line_end - 1])
        node.char_count = node.char_end - node.char_start

    # 提取各节点的完整原文
    section_texts = {}
    for node in all_nodes_ordered:
        if node.depth == 0:
            continue  # root 不需要
        text = "\n".join(lines[node.line_start - 1 : node.line_end])
        section_texts[node.node_id] = text

    # Phase 3: 弱结构兜底 — 对无子节点且文本超长的节点, 标注段落分界
    # (不创建新节点, 仅在 section_texts 里标注段落边界)
    # 这样 LLM 可以看到段落结构, 但目录不会被无意义的段落撑爆
    # → 改为通过 paragraph_breaks 字段提供

    paragraph_breaks = {}
    for node in all_nodes_ordered:
        if node.depth == 0 or node.children:
            continue
        text = section_texts.get(node.node_id, "")
        if len(text) > 2000:
            # 按空行分段, 记录每段的首行
            breaks = _find_paragraph_breaks(text)
            if len(breaks) >= 2:
                paragraph_breaks[node.node_id] = breaks

    # 生成平铺 TOC
    flat_toc = []
    for node in all_nodes_ordered:
        if node.depth == 0:
            continue
        flat_toc.append({
            "node_id": node.node_id,
            "title": node.title,
            "depth": node.depth,
            "line_range": [node.line_start, node.line_end],
            "char_count": node.char_count,
        })

    # 统计
    depths = [n.depth for n in all_nodes_ordered if n.depth > 0]
    stats = {
        "total_sections": len(flat_toc),
        "max_depth": max(depths) if depths else 0,
        "depth_distribution": dict(Counter(depths)),
        "total_chars": len(content),
        "has_native_toc": native_toc is not None,
        "native_toc_entries": len(native_toc) if native_toc else 0,
    }

    return {
        "doc_id": doc_id,
        "native_toc": native_toc,
        "toc": flat_toc,
        "tree": root.to_toc_entry(),
        "section_texts": section_texts,
        "paragraph_breaks": paragraph_breaks,
        "stats": stats,
    }


def _find_paragraph_breaks(text: str) -> list[dict]:
    """找到文本中的段落分界, 返回每段的 {offset, length, preview}."""
    paragraphs = re.split(r"\n\s*\n", text)
    breaks = []
    offset = 0
    for para in paragraphs:
        stripped = para.strip()
        if not stripped:
            offset += len(para) + 1
            continue
        preview = stripped[:80].replace("\n", " ")
        breaks.append({
            "offset": offset,
            "length": len(stripped),
            "preview": preview,
        })
        offset += len(para) + 1
    return breaks


# ═══════════════════════════════════════════════════════════════════
#  4. 输出格式化
# ═══════════════════════════════════════════════════════════════════

def format_toc_for_llm(result: dict) -> str:
    """
    将目录索引格式化为 LLM 友好的文本.

    这是注入 prompt 的关键产物:
    LLM 看到这份目录后, 可以通过 node_id 或 line_range 精准定位章节.
    """
    lines_out = []
    lines_out.append(f"# 文档目录索引")
    lines_out.append(f"# Doc: {result['doc_id']}")
    lines_out.append("")

    if result.get("native_toc"):
        lines_out.append("## 原生目录 (文档自带)")
        for entry in result["native_toc"]:
            lines_out.append(f"  p.{entry['page']:>3d}  {entry['title']}")
        lines_out.append("")

    lines_out.append("## 结构化目录 (含行号范围)")
    for entry in result["toc"]:
        indent = "  " * (entry["depth"] - 1)
        char_k = entry["char_count"] / 1000
        lines_out.append(
            f"{indent}[{entry['node_id']}] "
            f"L{entry['line_range'][0]}-{entry['line_range'][1]}  "
            f"({char_k:.1f}k chars)  "
            f"{entry['title']}"
        )

    return "\n".join(lines_out)


def format_section_for_llm(result: dict, node_id: str) -> str | None:
    """
    提取指定 node_id 的章节全文 (带段落标注).

    这是 LLM "精读" 时调用的: 先看目录 → 选择 node_id → 读取全文.
    """
    text = result["section_texts"].get(node_id)
    if text is None:
        return None

    breaks = result["paragraph_breaks"].get(node_id)
    if breaks:
        header = f"[Section: {node_id}] ({len(breaks)} paragraphs, {len(text)} chars)\n"
        return header + text
    else:
        return f"[Section: {node_id}] ({len(text)} chars)\n" + text


# ═══════════════════════════════════════════════════════════════════
#  5. chunk 元数据注入 (与向量检索对齐)
# ═══════════════════════════════════════════════════════════════════

def enrich_chunks_with_tree_metadata(
    chunks: list[dict],
    result: dict,
) -> list[dict]:
    """
    给已有的 chunks (来自 SemanticChunker 或其他切片器) 注入树结构元数据.

    对每个 chunk, 根据其在原文中的位置, 找到它属于哪个 section,
    然后注入:
      - section_path: "Growth > The US leads the AI investment surge"
      - section_id: "doc.s2_3"
      - section_depth: 2

    这样向量检索返回的 chunk 就自带结构上下文,
    与树状索引和图谱检索的结果可以通过 section_path 对齐融合.
    """
    toc = result["toc"]
    if not toc:
        return chunks

    for chunk in chunks:
        # 尝试从 chunk metadata 中获取位置信息
        # LangChain Document 通常有 start_index 或类似字段
        start_idx = chunk.get("metadata", {}).get("start_index")

        if start_idx is not None:
            # 按字符偏移定位 section
            matched = _find_section_by_char_offset(toc, start_idx, result)
        else:
            # 按文本匹配定位 (兜底)
            text_preview = chunk.get("text", chunk.get("page_content", ""))[:100]
            matched = _find_section_by_text(toc, text_preview, result)

        if matched:
            path = _build_section_path(matched["node_id"], result)
            meta = chunk.get("metadata", {})
            meta["section_id"] = matched["node_id"]
            meta["section_title"] = matched["title"]
            meta["section_depth"] = matched["depth"]
            meta["section_path"] = path
            chunk["metadata"] = meta

    return chunks


def _find_section_by_char_offset(toc: list, char_offset: int, result: dict) -> dict | None:
    """根据字符偏移找到最匹配的 section."""
    best = None
    for entry in toc:
        # 用 section_texts 计算该 section 的字符范围
        text = result["section_texts"].get(entry["node_id"], "")
        if not text:
            continue
        # 简化: 用 line_range 估算
        # 精确匹配需要 char_start/char_end, 但 flat_toc 里没有存
        # 所以用最后一个 line_start <= offset 的节点
        if entry.get("_char_start", 0) <= char_offset:
            best = entry
    return best


def _find_section_by_text(toc: list, text_preview: str, result: dict) -> dict | None:
    """根据文本前缀匹配找到最匹配的 section."""
    if not text_preview:
        return None
    for entry in reversed(toc):
        section_text = result["section_texts"].get(entry["node_id"], "")
        if text_preview[:50] in section_text:
            return entry
    return None


def _build_section_path(node_id: str, result: dict) -> str:
    """从 node_id 构建完整的章节路径: "Growth > The US leads..."."""
    toc = result["toc"]
    # 找到目标节点和其所有祖先
    target_depth = None
    for entry in toc:
        if entry["node_id"] == node_id:
            target_depth = entry["depth"]
            break

    if target_depth is None:
        return ""

    # 从目标节点往前找各层级的最近祖先
    path_parts = []
    target_idx = next(i for i, e in enumerate(toc) if e["node_id"] == node_id)

    for d in range(1, target_depth + 1):
        for i in range(target_idx, -1, -1):
            if toc[i]["depth"] == d:
                path_parts.append(toc[i]["title"])
                break

    return " > ".join(path_parts)


# ═══════════════════════════════════════════════════════════════════
#  6. CLI
# ═══════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="投研 Markdown 文档内部结构索引构建"
    )
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument(
        "--file", type=str, default=None,
        help="处理单个文件 (不指定则处理整个目录)",
    )
    args = parser.parse_args()

    DEFAULT_DIR = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents"

    print("投研 Markdown 文档内部结构索引构建")
    print("=" * 45)

    # 确定输入
    if args.file:
        files = [Path(args.file)]
        if not files[0].exists():
            print(f"错误: 文件不存在: {args.file}", file=sys.stderr)
            sys.exit(1)
        output_dir = files[0].parent.parent / "doc_trees"
    else:
        manual = input("是否手动输入目录地址？(y/N): ").strip().lower()
        if manual in ("y", "yes"):
            user_path = input("请输入目录路径: ").strip()
            if not user_path:
                print("未输入路径，退出。", file=sys.stderr)
                sys.exit(1)
            input_dir = Path(user_path).resolve()
        else:
            input_dir = Path(DEFAULT_DIR).resolve()

        if not input_dir.is_dir():
            print(f"错误: 目录不存在: {input_dir}", file=sys.stderr)
            sys.exit(1)

        files = sorted(input_dir.glob("*.md"))
        output_dir = input_dir.parent / "doc_trees"

    output_dir.mkdir(exist_ok=True)

    if not files:
        print("未找到 .md 文件")
        sys.exit(0)

    print(f"共 {len(files)} 个文件待处理")
    print(f"输出目录: {output_dir}\n")

    for i, f in enumerate(files, 1):
        doc_id = f"doc_{i:03d}"
        content = f.read_text(encoding="utf-8")
        result = build_section_index(content, doc_id)

        # 保存完整索引 JSON
        index_path = output_dir / f"{f.stem}.index.json"
        # section_texts 可能很大, 单独保存
        output = {
            "doc_id": result["doc_id"],
            "file_name": f.name,
            "native_toc": result["native_toc"],
            "toc": result["toc"],
            "tree": result["tree"],
            "paragraph_breaks": result["paragraph_breaks"],
            "stats": result["stats"],
        }
        index_path.write_text(
            json.dumps(output, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        # 保存 LLM 友好的目录文本
        toc_text_path = output_dir / f"{f.stem}.toc.md"
        toc_text_path.write_text(
            format_toc_for_llm(result), encoding="utf-8"
        )

        # 打印摘要
        s = result["stats"]
        native_tag = "✅ 原生目录" if s["has_native_toc"] else "❌ 无原生目录"
        print(
            f"  [{i:3d}/{len(files)}] "
            f"{s['total_sections']:3d} sections | "
            f"depth {s['max_depth']} | "
            f"{native_tag} | "
            f"{f.name[:60]}"
        )

        if args.verbose:
            print(format_toc_for_llm(result))
            print()

    print(f"\n索引已输出: {output_dir}")


if __name__ == "__main__":
    main()
