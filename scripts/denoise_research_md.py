#!/usr/bin/env python3
"""
投研Markdown降噪脚本 (denoise_research_md.py)

对华尔街投行研报 PDF 转 Markdown 后的文件进行规则降噪，不调用 LLM。
覆盖噪声类型：
  1. Disclosure / 合规法务大段（分段处理：保留有投研价值的段落）
  2. 分析师信息块（姓名/职称/邮箱/电话）
  3. 图片引用行
  4. LaTeX 公式残留
  5. 微信/数据引流水印（含表格内嵌水印）
  6. ZeroHedge 重复水印
  7. OCR 乱码行
  8. 版权声明行
  9. Stock Rating / Price Target History
 10. 独立机构名称行
 11. BofA 特有噪声（水印/boilerplate/碎片标题）
 12. 连续空行压缩
 13. Source 引用独立行（图片已删后无意义）
 14. 乱码 LaTeX 电话号码

用法:
  python scripts/denoise_research_md.py --input-dir documents/ --output-dir documents/denoised/
  python scripts/denoise_research_md.py --input-dir documents/ --in-place --dry-run
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


# ---------------------------------------------------------------------------
# 规则定义
# ---------------------------------------------------------------------------

# ===== Disclosure 分段处理 =====

# Level 1: 进入 disclosure 区域的入口标题
DISCLOSURE_ENTRY_HEADINGS = [
    r"^#+\s*Disclosure\s+(?:Appendix|Section)",
    r"^#+\s*Important\s+(?:Regulatory\s+)?Disclosures",
    r"^#+\s*Analyst\s*Certification",
    r"^#+\s*Global\s+Stock\s+Ratings?\s+Distribution",
    r"^#+\s*Global\s+Research\s+Conflict\s+Management\s+Policy",
    r"^#+\s*Other\s+Important\s+Disclosures",
    r"^#+\s*STOCK\s+RATINGS",
    r"^#+\s*INDUSTRY\s+COVERAGE",
    r"^#+\s*General\s+disclosures",
    r"^#+\s*Stock\s+Price,?\s+Price\s+Target\s+and\s+Rating\s+History",
    r"^#+\s*Important\s+Disclosures\s+for\s+Morgan\s+Stanley",
    r"^#+\s*Analyst\s*Stock\s*Ratings?",
    r"^#+\s*Analyst\s+Industry\s+Views?",
    r"^#+\s*Explanation\s+of\s+Equity\s+Research\s+Ratings",
]
DISCLOSURE_ENTRY_RE = re.compile(
    "|".join(DISCLOSURE_ENTRY_HEADINGS), re.IGNORECASE
)

# --- 基于内容特征判断段落是否有投研价值（核心：看内容而非标题）---

# 投研价值信号：段落中出现这些内容 → 保留
# 1. 具体公司评级+价格：CompanyName (Buy, $123.45) 等
RATING_WITH_PRICE_RE = re.compile(
    r"\("
    r"(?:Buy|Sell|Neutral|Hold|Outperform|Underperform|"
    r"Overweight|Equal-?weight|Underweight|Market\s*Perform|"
    r"Sector\s*Perform|Strong\s*Buy|Reduce|Accumulate|Add)"
    r"[,\s]+"
    r"(?:PT[:\s]*)?[A-Z]?\s*[\$€£¥₹₩A-Z]*\s*[\d,.]+",
    re.IGNORECASE,
)

# 2. coverage universe 列表（含 5+ 公司名）
COVERAGE_UNIVERSE_RE = re.compile(
    r"coverage\s+universe", re.IGNORECASE
)

# 3. 具体利益关系披露（某投行对具体公司的 IB/做市等关系）
SPECIFIC_RELATIONSHIP_RE = re.compile(
    r"(?:expects?\s+to\s+receive|intends?\s+to\s+seek)\s+compensation|"
    r"makes?\s+a\s+market\s+in\s+the\s+securities|"
    r"received\s+compensation\s+for\s+investment\s+banking|"
    r"had\s+an?\s+(?:investment\s+banking|non-investment\s+banking|"
    r"non-securities)\s+(?:services?\s+)?(?:client\s+)?relationship|"
    r"beneficially\s+own(?:s|ed)?\s+\d",
    re.IGNORECASE,
)

# 4. 具体公司评级（不带价格但含公司名列表的评级声明）
RATING_IS_RELATIVE_RE = re.compile(
    r"(?:rating|rated)\(?s?\)?\s+(?:for|of)\s+.{3,}\s+"
    r"(?:is|are)\s*/?\s*(?:are)?\s+relative\s+to",
    re.IGNORECASE,
)

# 5. 机构通用所有权模板（GS/Citi may beneficially own X% — 通用 disclosure）
BOILERPLATE_FIRM_OWNERSHIP_RE = re.compile(
    r"(?:Goldman\s+Sachs|Citi(?:group)?|Morgan\s+Stanley|J\.?P\.?\s*Morgan|"
    r"UBS|Barclays|BofA|Nomura|HSBC|Deutsche\s+Bank)\s+may\s+beneficially\s+own",
    re.IGNORECASE,
)

# Boilerplate 信号：段落中出现这些内容 → 删除
# 1. 分析师认证套话
BOILERPLATE_CERTIFY_RE = re.compile(
    r"hereby\s+certif(?:y|ies)\s+that\s+all\s+of\s+the\s+views|"
    r"accurately\s+reflect\s+(?:our|my)\s+personal\s+views|"
    r"no\s+part\s+of\s+(?:our|my)\s+compensation\s+was,?\s+is",
    re.IGNORECASE,
)

# 2. 多国法务声明（超长的跨国合规段落）
JURISDICTION_COUNTRIES_RE = re.compile(
    r"(?:Australia|Brazil|Canada|Hong\s+Kong|India|Japan|Korea|"
    r"Singapore|Russia|Taiwan|United\s+Kingdom|New\s+Zealand|"
    r"European\s+(?:Union|Economic\s+Area))\s*:",
    re.IGNORECASE,
)

# 3. 通用政策性 boilerplate
GENERIC_POLICY_RE = re.compile(
    r"policy\s+(?:prohibits|generally\s+prohibits)\s+its\s+analysts|"
    r"Analysts?\s+(?:are|is)\s+paid\s+in\s+part\s+based\s+on\s+the\s+"
    r"profitability|"
    r"not\s+be\s+(?:associated\s+persons?|subject\s+to\s+FINRA)|"
    r"This\s+research\s+is\s+for\s+our\s+clients\s+only|"
    r"past\s+performance\s+is\s+not\s+(?:a\s+)?guide\s+to\s+"
    r"future\s+performance|"
    r"not\s+(?:an?\s+)?offer\s+to\s+(?:buy|sell)|"
    r"give\s+rise\s+to\s+substantial\s+risk\s+and\s+(?:are|is)\s+"
    r"not\s+suitable|"
    r"authorised\s+by\s+the\s+Prudential\s+Regulation\s+Authority|"
    r"disseminates?\s+research\s+in\s+the\s+following\s+jurisdictions|"
    r"Financial\s+Instrument\s+Dealer\s+registered\s+with\s+the\s+"
    r"Kanto|"
    r"subject\s+to\s+(?:direct\s+)?prudential\s+supervision\s+by|"
    r"The\s+following\s+disclosures\s+are\s+those\s+required\s+by\s+"
    r"the\s+jurisdiction|"
    r"Goldman\s+Sachs\s+Global\s+Investment\s+Research\s+produces\s+and\s+"
    r"distributes\s+research|"
    r"conducts\s+a\s+global\s+full-service,?\s+integrated\s+investment\s+"
    r"banking|"
    r"You\s+are\s+permitted\s+to\s+store,\s+display,\s+analyze,\s+"
    r"modify.*via\s+this|"
    r"Goldman\s+Sachs\s+International\s+\(\"?GSI\"?\)",
    re.IGNORECASE,
)

# 4. 评级方法论通用说明（适用所有报告的通用解释，非特定公司）
RATING_METHODOLOGY_RE = re.compile(
    r"Buy\s*\(B\)\s*,?\s*Neutral\s*\(N\)\s*,?\s*Sell\s*\(S\)|"
    r"(?:Rating|Coverage)\s+Suspended|"
    r"Not\s+Rated\s+\(NR\)|Not\s+Covered\s+\(NC\)|"
    r"Early-Stage\s+Biotech\s+\(ES\)|"
    r"total\s+return\s+potential\s+represents\s+the\s+upside",
    re.IGNORECASE,
)

# 5. 投行方法论说明性 boilerplate（GS Factor Profile / M&A Bank 等）
METHODOLOGY_BOILERPLATE_RE = re.compile(
    r"(?:GS|Goldman\s+Sachs)\s+Factor\s+Profile\s+provides|"
    r"four\s+key\s+attributes\s+depicted\s+are.*Growth.*Financial\s+"
    r"Returns|"
    r"forward-looking\s+(?:sales\s+growth|ROE|P/E)|"
    r"we\s+examine\s+stocks\s+using\s+an\s+M&A\s+framework|"
    r"M\s*&\s*A\s+rank\s+as\s+a\s+means\s+of\s+scoring|"
    r"proprietary\s+database\s+providing\s+access\s+to\s+detailed\s+"
    r"financial\s+statement|"
    r"for\s+a\s+more\s+detailed\s+description\s+of\s+how\s+we\s+"
    r"calculate|"
    r"please\s+contact\s+your\s+GS\s+representative|"
    r"Investment\s+Banking\s+Relationships\s+chart\s+reflects|"
    r"had\s+investment\s+ratings\s+on\s+[\d,]+\s+equity\s+securities|"
    r"price\s+targets?\s+shown\s+should\s+be\s+considered\s+in\s+the\s+"
    r"context|"
    r"European\s+(?:Commission\s+Delegated\s+Regulation|Policy\s+for\s+"
    r"Managing\s+Conflicts)|"
    r"Regulation\s+\(EU\)\s+No\s+596/2014|"
    r"individuals\s+listed\s+on\s+the\s+cover\s+page\s+of\s+this\s+"
    r"report\s+are\s+analysts|"
    r"See\s+company-specific\s+(?:regulatory\s+)?disclosures\s+above|"
    r"(?:manager|co-manager)\s+in\s+a\s+pending\s+transaction|"
    r"trades?\s+or\s+may\s+trade\s+as\s+a\s+principal\s+in\s+debt\s+"
    r"securities",
    re.IGNORECASE,
)

# 6. 通用 disclosure 引用句
DISCLOSURE_REFERENCE_RE = re.compile(
    r"See\s+(?:the\s+)?distribution\s+of\s+ratings|"
    r"See\s+(?:the\s+)?price\s+chart|"
    r"See\s+['\u2018\u2019]?Ratings|"
    r"list\s+of\s+all\s+stocks\s+in\s+each\s+coverage\s+universe\s+"
    r"is\s+available",
    re.IGNORECASE,
)

# 通用标题检测（任何 # 开头的行）
HEADING_RE = re.compile(r"^#+\s+\S")

# ===== 分析师信息 =====

ANALYST_TITLES = re.compile(
    r"^\s*(?:Equity\s+Analyst|Research\s+Associate|Analyst|"
    r"Sr\.?\s+(?:Internet\s+)?Analyst|Managing\s+Director|"
    r"Equity\s+Strategist|VP,?\s+Analyst|AVP,?\s+Analyst|"
    r"Associate\s+Analyst|Investment\s+Strategist|"
    r"Equity\s+Analyst\s+and\s+Commodity\s+Strategist|"
    r"Industry\s+View|In-Line|Attractive|Cautious)\s*$",
    re.IGNORECASE,
)

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"^\s*\+?\d[\d\s\-\(\)]{6,}\s*$")

# ===== 图片引用 =====

IMAGE_RE = re.compile(r"^\s*!\[.*?\]\(.*?\)\s*$")

# ===== LaTeX 清理 =====

LATEX_INLINE_RE = re.compile(r"\$([^$]+?)\$")  # $...$
LATEX_SUPERSCRIPT_RE = re.compile(r"\^\{[^}]*\}")  # ^{AC} ^{+} etc
LATEX_CMD_RE = re.compile(r"\\(mathrm|text|textit|textbf)\{([^}]*)\}")

# 乱码 LaTeX 电话号码（PDF->LaTeX 严重乱码后的电话格式）
GARBLED_LATEX_PHONE_RE = re.compile(
    r"^\s*\[\s*\+\s*\d+\\left\(.*?\\right\)\s*\]\s*$"
)

# ===== 水印 =====

# 微信引流 + 数据引流（可能嵌在表格 cell 中）
WATERMARK_RE = re.compile(
    r"更多一手调研纪要|加V[：:]|shuimu\d+|"
    r"数据加[：:]\s*\w+|行研报数据加[：:]"
)

# ZeroHedge 水印
ZEROHEDGE_HEADING_RE = re.compile(r"^#+\s*ZeroHedge\s*$")
ZEROHEDGE_TAGLINE_RE = re.compile(
    r"On a long enough timeline the survival rate for everyone drops to zero"
)

# ===== BofA 特有噪声 =====

# BofA 水印重复行
BOFA_WATERMARK_RE = re.compile(
    r"^\s*(?:BofA|BoFA)\s+GLOBAL\s+RESEARCH\s*$", re.IGNORECASE
)

# BofA 分析师声明（>> 开头）
BOFA_ANALYST_DECL_RE = re.compile(
    r"^\s*>>.*(?:Employed\s+by|non-US\s+affiliate|BofAS|"
    r"not\s+registered.*research\s+analyst|FINRA\s+rules)",
    re.IGNORECASE,
)

# BofA 标准 boilerplate 段落（精确匹配开头）
BOFA_BOILERPLATE_RE = re.compile(
    r"^\s*(?:Refer\s+to\s+\"?Other\s+Important\s+Disclosures|"
    r"Refer\s+to\s+important\s+disclosures\s+on\s+page|"
    r"BofA\s+Securities\s+does\s+and\s+seeks\s+to\s+do\s+business|"
    r"Trading\s+ideas\s+and\s+investment\s+strategies\s+discussed\s+"
    r"herein\s+may\s+give\s+rise)",
    re.IGNORECASE,
)

# BofA 碎片标题（PDF logo 被拆散成多行标题）
BOFA_FRAGMENT_HEADING_RE = re.compile(
    r"^#+\s*(?:BofA|Data|Analytics)\s*$", re.IGNORECASE
)

# ===== OCR 乱码 =====


def _is_garbled_line(line: str) -> bool:
    """Check if a line is OCR garbled text (single chars separated by spaces)."""
    stripped = line.strip()
    if not stripped or len(stripped) > 200:
        return False
    tokens = stripped.split()
    if len(tokens) < 5:
        return False
    single_char_count = sum(1 for t in tokens if len(t) == 1 and t.isalpha())
    return single_char_count / len(tokens) > 0.7


# ===== 其他噪声 =====

COPYRIGHT_RE = re.compile(r"^\s*©\s*\d{4}")

RATING_HISTORY_RE = re.compile(
    r"^\s*(?:Stock\s+Rating\s+History|Price\s+Target\s+History)\s*:",
    re.IGNORECASE,
)

INSTITUTION_LINE_RE = re.compile(
    r"^\s*(?:MORGAN\s+STANLEY|GOLDMAN\s+SACHS|UBS|CITI(?:GROUP)?|"
    r"DEUTSCHE\s+BANK|J\.?P\.?\s*MORGAN|BARCLAYS|"
    r"CREDIT\s+SUISSE|NOMURA|BERNSTEIN|BOFA|JEFFERIES)"
    r"(?:\s+(?:ASIA|EUROPE|INDIA|AUSTRALIA|MUFG|CANADA|"
    r"(?:&\s*CO\.?\s*)?(?:INTERNATIONAL|LLC|PLC|LIMITED|PTE|LTD)"
    r"[^a-z]*))*\s*\+?\s*$",
    re.IGNORECASE,
)

SOURCE_LINE_RE = re.compile(
    r"^\s*Source\s*:\s*(?:Company\s+data|Bloomberg|Morgan\s+Stanley|"
    r"Goldman\s+Sachs|Refinitiv|FactSet|Haver|MSCI|LBMA|UBS|"
    r"iStock|EPFR|S&P|IEX|EMA|AEMO|EPSIS|EPPO)",
    re.IGNORECASE,
)

RATING_LEGEND_RE = re.compile(
    r"^\s*(?:Stock\s+Ratings?\s*:|Industry\s+View\s*:|"
    r"Overweight\s+\(O|Equal-weight\s+\(E|Underweight\s+\(U|"
    r"Not-Rated\s+\(NR|No\s+Rating\s+Available|"
    r"Effective\s+January\s+\d+|"
    r"Stock\s+and\s+Industry\s+Ratings|"
    r"Stock\s+Price\s+\(Not\s+Covered|"
    r"Stock\s+Price\s+\(Covered|"
    r"Date\s+Format:\s*MM/DD/YY)",
    re.IGNORECASE,
)

DOWNLOAD_RE = re.compile(
    r"^\s*#?\s*(?:Download\s+PDF|Download\s+PowerPoint|"
    r"To\s+subscribe\s+to\s+)",
    re.IGNORECASE,
)


# ---------------------------------------------------------------------------
# 降噪函数
# ---------------------------------------------------------------------------


def clean_latex(text: str) -> str:
    """Clean LaTeX artifacts from a line of text."""
    # Replace \command{content} -> content
    text = LATEX_CMD_RE.sub(r"\2", text)
    # Remove superscript markers
    text = LATEX_SUPERSCRIPT_RE.sub("", text)

    def _replace_inline(m):
        inner = m.group(1).strip()
        # Common replacements
        inner = inner.replace("\\sim", "~")
        inner = inner.replace("\\%", "%")
        inner = inner.replace("\\$", "$")
        inner = inner.replace("\\times", "x")
        inner = inner.replace("\\cdot", ".")
        inner = inner.replace("\\spadesuit", "")
        inner = inner.replace("\\ge", ">=")
        inner = inner.replace("\\le", "<=")
        inner = inner.replace("\\approx", "~")
        inner = inner.replace("\\pm", "+/-")
        # Remove remaining backslash commands
        inner = re.sub(r"\\[a-zA-Z]+\s*", "", inner)
        # Remove extraneous braces
        inner = inner.replace("{", "").replace("}", "")
        return inner.strip()

    text = LATEX_INLINE_RE.sub(_replace_inline, text)
    # Also clean stray backslash-escapes outside of $...$
    text = text.replace("\\%", "%")
    text = text.replace("\\$", "$")
    text = text.replace("\\sim", "~")
    return text


def clean_watermark_inline(text: str) -> str:
    """Remove watermark text embedded inline (e.g. in table cells)."""
    return WATERMARK_RE.sub("", text)


def is_analyst_block_line(line: str) -> bool:
    """Check if a line is part of an analyst info block."""
    stripped = line.strip()
    if not stripped:
        return False
    if EMAIL_RE.search(stripped):
        return True
    if PHONE_RE.match(stripped):
        return True
    if ANALYST_TITLES.match(stripped):
        return True
    return False


def _is_analyst_context(line: str) -> bool:
    """Check if a line is likely part of an analyst info block context."""
    stripped = line.strip()
    if not stripped:
        return True  # blank lines within blocks
    if EMAIL_RE.search(stripped):
        return True
    if PHONE_RE.match(stripped):
        return True
    if ANALYST_TITLES.match(stripped):
        return True
    # Heading that looks like a person's name (short, no special chars)
    if stripped.startswith("#"):
        name_part = stripped.lstrip("#").strip()
        words = name_part.split()
        if 1 <= len(words) <= 5 and all(
            re.match(r"^[A-Z][a-zA-Z.\-,]+$", w) for w in words
        ):
            return True
    return False


def _is_analyst_block_or_blank(lines: list[str], idx: int) -> bool:
    """Check if current line is part of an ongoing analyst block."""
    if idx >= len(lines):
        return False
    stripped = lines[idx].strip()
    if not stripped:
        # Blank line: only consume if next non-blank is still analyst content
        j = idx + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines):
            return is_analyst_block_line(lines[j]) or _is_analyst_context(
                lines[j]
            )
        return False
    return is_analyst_block_line(stripped) or _is_analyst_context(lines[idx])


def _is_bofa_fragment_heading_block(lines: list[str], start: int):
    """
    Detect consecutive BofA fragment headings:
    # BofA
    # Data
    # Analytics
    This is BofA Data Analytics logo split into multiple headings by PDF.
    Only remove when 2+ such headings appear consecutively.
    Returns (is_block, end_index).
    """
    count = 0
    j = start
    while j < len(lines):
        stripped = lines[j].strip()
        if not stripped:
            j += 1
            continue
        if BOFA_FRAGMENT_HEADING_RE.match(stripped):
            count += 1
            j += 1
        else:
            break
    return count >= 2, j


# ---------------------------------------------------------------------------
# Phase 1: Disclosure 分段处理（基于内容特征，段落级粒度判断 keep/delete）
# ---------------------------------------------------------------------------


def _paragraph_has_investment_value(text: str) -> bool | None:
    """
    基于内容特征判断一个段落是否有投研价值。

    Returns:
      True  → 有投研价值，保留
      False → 纯 boilerplate，删除
      None  → 不确定（交给调用者决定默认策略）
    """
    if not text.strip():
        return None  # 空段落，不确定

    # --- Boilerplate 信号优先（强信号先判断，避免被弱的 value 信号误判）---

    # 多国法务声明（1 个以上明确国家标注即可）
    jurisdiction_hits = len(set(JURISDICTION_COUNTRIES_RE.findall(text)))
    if jurisdiction_hits >= 1:
        return False

    # 分析师认证套话
    if BOILERPLATE_CERTIFY_RE.search(text):
        return False

    # 通用政策性 boilerplate
    if GENERIC_POLICY_RE.search(text):
        return False

    # 机构通用所有权模板（GS/Citi may beneficially own X%）
    if BOILERPLATE_FIRM_OWNERSHIP_RE.search(text):
        return False

    # 通用评级方法论（Buy (B), Neutral (N), Sell (S) ...）
    if RATING_METHODOLOGY_RE.search(text):
        return False

    # GS / 投行方法论说明性 boilerplate（标题或正文中出现）
    if METHODOLOGY_BOILERPLATE_RE.search(text):
        return False

    # 通用 disclosure 引用句（See ... above / below / chart）
    if DISCLOSURE_REFERENCE_RE.search(text):
        return False

    # --- 有投研价值的信号（在 boilerplate 检查之后才看）---

    # 1. 具体评级+价格：(Buy, $123.45) / (Outperform, €81.90) 等
    if RATING_WITH_PRICE_RE.search(text):
        return True

    # 2. coverage universe 且包含多个公司名
    if COVERAGE_UNIVERSE_RE.search(text) and text.count(",") >= 5:
        return True

    # 3. 具体利益关系披露（非机构通用所有权模板）
    if SPECIFIC_RELATIONSHIP_RE.search(text):
        return True

    # 4. rating(s) for X is/are relative to ... (覆盖范围声明)
    if RATING_IS_RELATIVE_RE.search(text):
        return True

    # --- 不确定 ---
    return None


def _process_disclosure_section(lines: list[str], start: int, stats: Counter):
    """
    Process the disclosure area starting at `start`.
    Returns lines to keep from the disclosure area.

    Strategy:
    1. 先按标题分大段（section）
    2. 每个 section 内，再按空行分段落（paragraph）
    3. 每个段落独立做内容特征检测
    4. 对于不确定的段落：如果所在 section 整体偏 boilerplate 则删除
    """
    kept_lines = []
    i = start

    # 逐行扫描，按空行分段落
    current_para_lines: list[str] = []
    # disclosure 入口标题本身是 boilerplate，先删掉
    in_disclosure = True

    def _flush_para():
        """判断当前段落是否保留。"""
        nonlocal current_para_lines
        if not current_para_lines:
            return

        para_text = "\n".join(current_para_lines)
        verdict = _paragraph_has_investment_value(para_text)

        if verdict is True:
            kept_lines.extend(current_para_lines)
        elif verdict is False:
            stats["disclosure_section_deleted_lines"] += len(
                current_para_lines
            )
        else:
            # 不确定 → 在 disclosure 区域默认删除
            # （宁可多删 disclosure 的不确定段落，也不保留大量 boilerplate）
            # 注意：disclosure 内的子标题行（如 # Regulatory disclosures）
            # 都是法务结构，不是有价值的内容标题，一律删除
            stats["disclosure_section_deleted_lines"] += len(
                current_para_lines
            )

        current_para_lines = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            # 空行：结束当前段落
            _flush_para()
            # 空行本身保留到 kept（后续 Phase 3 会压缩）
            kept_lines.append(line)
            i += 1
            continue

        # 如果遇到标题，也算新段落边界
        if HEADING_RE.match(stripped) and current_para_lines:
            _flush_para()

        current_para_lines.append(line)
        i += 1

    # 最后一段
    _flush_para()

    return kept_lines


# ---------------------------------------------------------------------------
# Main denoise function
# ---------------------------------------------------------------------------


def denoise(content: str) -> tuple[str, Counter]:
    """Apply all denoising rules. Returns (cleaned_text, stats)."""
    stats = Counter()
    lines = content.split("\n")
    out = []

    # --- Phase 1: Disclosure section processing ---
    disclosure_start = None
    for i, line in enumerate(lines):
        if DISCLOSURE_ENTRY_RE.match(line.strip()):
            disclosure_start = i
            break

    if disclosure_start is not None:
        # Keep everything before disclosure
        pre_disclosure = lines[:disclosure_start]
        # Process the disclosure area with section-level granularity
        disclosure_kept = _process_disclosure_section(
            lines, disclosure_start, stats
        )
        lines = pre_disclosure + disclosure_kept

    # --- Phase 2: Line-by-line filtering ---
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Image references
        if IMAGE_RE.match(line):
            stats["image_refs_removed"] += 1
            i += 1
            continue

        # Watermark (line-level): if entire line is watermark content
        if stripped and WATERMARK_RE.search(line):
            cleaned_wm = clean_watermark_inline(line)
            if not cleaned_wm.strip() or cleaned_wm.strip() == "|":
                # Entire line was watermark
                stats["watermark_removed"] += 1
                i += 1
                continue
            else:
                # Watermark embedded in content (e.g. table cell)
                stats["watermark_inline_cleaned"] += 1
                line = cleaned_wm

        # BofA GLOBAL RESEARCH watermark
        if BOFA_WATERMARK_RE.match(stripped):
            stats["bofa_watermark_removed"] += 1
            i += 1
            continue

        # BofA analyst declaration (>> Employed by...)
        if BOFA_ANALYST_DECL_RE.match(stripped):
            stats["bofa_analyst_decl_removed"] += 1
            i += 1
            continue

        # BofA boilerplate paragraphs (consume entire paragraph)
        if BOFA_BOILERPLATE_RE.match(stripped):
            stats["bofa_boilerplate_removed"] += 1
            i += 1
            # Consume remaining lines of this paragraph (until blank line)
            while i < len(lines) and lines[i].strip():
                stats["bofa_boilerplate_removed"] += 1
                i += 1
            continue

        # BofA fragment headings (# BofA / # Data / # Analytics)
        if BOFA_FRAGMENT_HEADING_RE.match(stripped):
            is_block, end_idx = _is_bofa_fragment_heading_block(lines, i)
            if is_block:
                stats["bofa_fragment_heading_removed"] += end_idx - i
                i = end_idx
                continue
            # If not a block, keep as normal heading (could be real content)

        # ZeroHedge watermark (heading + tagline)
        if ZEROHEDGE_HEADING_RE.match(stripped):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and ZEROHEDGE_TAGLINE_RE.search(lines[j]):
                stats["zerohedge_watermark_removed"] += 1
                i = j + 1
                continue
            else:
                stats["zerohedge_watermark_removed"] += 1
                i += 1
                continue

        # Garbled LaTeX phone number
        if GARBLED_LATEX_PHONE_RE.match(stripped):
            stats["garbled_latex_phone_removed"] += 1
            i += 1
            continue

        # OCR garbled lines
        if _is_garbled_line(line):
            stats["garbled_lines_removed"] += 1
            i += 1
            continue

        # Copyright lines
        if COPYRIGHT_RE.match(stripped):
            stats["copyright_removed"] += 1
            i += 1
            continue

        # Rating/Price history lines
        if RATING_HISTORY_RE.match(stripped):
            stats["rating_history_removed"] += 1
            i += 1
            continue

        # Rating legend lines (stray ones outside disclosure)
        if RATING_LEGEND_RE.match(stripped):
            stats["rating_legend_removed"] += 1
            i += 1
            continue

        # Institution name standalone lines
        if INSTITUTION_LINE_RE.match(line) and len(stripped) < 80:
            stats["institution_lines_removed"] += 1
            i += 1
            continue

        # Source citation standalone lines
        if SOURCE_LINE_RE.match(stripped):
            stats["source_lines_removed"] += 1
            i += 1
            continue

        # Download/subscribe lines
        if DOWNLOAD_RE.match(stripped):
            stats["download_lines_removed"] += 1
            i += 1
            continue

        # Analyst info blocks: detect start and consume entire block
        if is_analyst_block_line(line):
            block_removed = 0
            # Remove preceding lines that are part of the block
            while out and _is_analyst_context(out[-1]):
                out.pop()
                block_removed += 1
            # Skip forward through the block
            while i < len(lines) and _is_analyst_block_or_blank(lines, i):
                block_removed += 1
                i += 1
            stats["analyst_block_lines_removed"] += block_removed
            continue

        # LaTeX cleanup (applied to kept lines)
        cleaned = clean_latex(line)
        if cleaned != line:
            stats["latex_cleaned"] += 1
            line = cleaned

        out.append(line)
        i += 1

    # --- Phase 3: Compress consecutive blank lines ---
    final = []
    blank_count = 0
    for line in out:
        if not line.strip():
            blank_count += 1
            if blank_count <= 2:
                final.append(line)
            else:
                stats["excess_blank_lines_removed"] += 1
        else:
            blank_count = 0
            final.append(line)

    # Strip trailing blank lines
    while final and not final[-1].strip():
        final.pop()

    return "\n".join(final), stats


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def process_file(
    filepath: Path,
    output_dir: Path | None,
    in_place: bool,
    dry_run: bool,
    verbose: bool,
) -> dict:
    """Process a single markdown file. Returns stats dict."""
    content = filepath.read_text(encoding="utf-8")
    orig_lines = content.count("\n") + 1
    orig_chars = len(content)

    cleaned, stats = denoise(content)
    new_lines = cleaned.count("\n") + 1
    new_chars = len(cleaned)

    reduction_pct = (1 - new_chars / orig_chars) * 100 if orig_chars > 0 else 0

    result = {
        "file": filepath.name,
        "orig_lines": orig_lines,
        "orig_chars": orig_chars,
        "new_lines": new_lines,
        "new_chars": new_chars,
        "reduction_pct": reduction_pct,
        "stats": stats,
    }

    if verbose:
        print(f"\n{'=' * 60}")
        print(f"  {filepath.name}")
        print(
            f"  {orig_lines} -> {new_lines} 行  |  "
            f"{orig_chars:,} -> {new_chars:,} 字符  |  "
            f"降噪 {reduction_pct:.1f}%"
        )
        if stats:
            for rule, count in stats.most_common():
                print(f"    {rule}: {count}")

    if not dry_run:
        if in_place:
            filepath.write_text(cleaned, encoding="utf-8")
        elif output_dir:
            out_path = output_dir / filepath.name
            out_path.write_text(cleaned, encoding="utf-8")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="投研 Markdown 降噪脚本 - 规则驱动，不调用 LLM"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="输出每个文件的详细降噪日志",
    )
    args = parser.parse_args()

    DEFAULT_DIR = "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents"

    # --- 交互式流程 ---
    print("投研 Markdown 降噪脚本")
    print("=" * 40)

    # Step 1: 是否手动输入地址
    manual = input("是否手动输入目录地址？(y/N): ").strip().lower()
    if manual in ("y", "yes"):
        user_path = input("请输入目录路径: ").strip()
        if not user_path:
            print("未输入路径，退出。", file=sys.stderr)
            sys.exit(1)
        input_dir = Path(user_path).resolve()
        if not input_dir.is_dir():
            print(f"错误: 目录不存在: {input_dir}", file=sys.stderr)
            sys.exit(1)
        # 手动输入路径后，再确认模式
        dry = input("是否 dry run（仅预览不写入）？(y/N): ").strip().lower()
        dry_run = dry in ("y", "yes")
        in_place = not dry_run
    else:
        # Step 2: 是否 dry run
        input_dir = Path(DEFAULT_DIR).resolve()
        if not input_dir.is_dir():
            print(f"错误: 默认目录不存在: {input_dir}", file=sys.stderr)
            sys.exit(1)
        dry = input(f"是否 dry run（仅预览不写入）？(y/N): ").strip().lower()
        dry_run = dry in ("y", "yes")
        in_place = not dry_run

    # 统计文件数
    md_files = sorted(input_dir.glob("*.md"))
    if not md_files:
        print(f"在 {input_dir} 下未找到 .md 文件")
        sys.exit(0)

    # 写入模式时二次确认
    if in_place:
        print(f"\n⚠️  原地写入模式")
        print(f"  目录: {input_dir}")
        print(f"  共 {len(md_files)} 个 .md 文件将被直接覆盖，此操作不可撤销！")
        confirm = input("  确认执行？(y/N): ").strip().lower()
        if confirm not in ("y", "yes"):
            print("已取消。")
            sys.exit(0)

    print(f"\n目录: {input_dir}")
    print(f"共找到 {len(md_files)} 个 Markdown 文件")
    if dry_run:
        print("[ DRY RUN 模式 - 不写入任何文件 ]\n")

    total_stats = Counter()
    total_orig_chars = 0
    total_new_chars = 0
    results = []

    for f in md_files:
        result = process_file(
            f, None, in_place, dry_run, args.verbose
        )
        results.append(result)
        total_stats.update(result["stats"])
        total_orig_chars += result["orig_chars"]
        total_new_chars += result["new_chars"]

    # Summary
    total_reduction = (
        (1 - total_new_chars / total_orig_chars) * 100
        if total_orig_chars > 0
        else 0
    )

    print(f"\n{'=' * 60}")
    print("汇总统计")
    print(f"{'=' * 60}")
    print(f"  文件总数:       {len(md_files)}")
    print(f"  原始总字符:     {total_orig_chars:,}")
    print(f"  降噪后总字符:   {total_new_chars:,}")
    print(f"  总降噪比例:     {total_reduction:.1f}%")
    print()
    print("各规则命中次数:")
    for rule, count in total_stats.most_common():
        print(f"    {rule}: {count:,}")

    # Top 10 most reduced files
    results_sorted = sorted(
        results, key=lambda r: r["reduction_pct"], reverse=True
    )
    print("\n降噪幅度 Top 10 文件:")
    for r in results_sorted[:10]:
        print(f"  {r['reduction_pct']:5.1f}%  {r['file'][:70]}")

    if not dry_run:
        print(f"\n降噪结果已写入: 原文件（in-place）")


if __name__ == "__main__":
    main()
