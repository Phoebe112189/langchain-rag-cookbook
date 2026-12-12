"""实体链接：把问题里出现的公司名 / ETF 名 / 行业名，落到库里的 ticker 或 industry_name。

为什么需要它：`company_valuation_snapshot` 的主键是 ticker（`AAPL.O`），而人只会说
"苹果"。没有这一层，"苹果的市盈率"只能查到某只随机股票。

设计取舍：
  - 只做**子串**匹配，不做编辑距离。名字是专有名词，错一个字就是另一家公司，
    模糊匹配在这里是负收益。
  - ticker 只认大写 token（`AAPL` / `AAPL.O`），避免把普通字母当成代码。
  - 命中多个同分候选时**不猜**，抛 ambiguous_entity 让上层拒答并列出候选。
  - 索引只从库读一次，进程内缓存；库变了由上层重建。

用法：
  linker = EntityLinker()
  linker.link("苹果的市盈率", "company")   -> [EntityHit(company, AAPL.O, 苹果, 1.2)]
"""
from __future__ import annotations

import re
import sqlite3
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "artifacts" / "quant" / "quant_structured.db"

# 这些词是"类型词"不是"实体名"，命中它们没有意义
STOPWORDS = {
    "行业", "板块", "公司", "个股", "市场", "全市场", "大盘", "基金", "指数",
    "股票", "美股", "港股", "a股", "etf", "reits", "信托", "证券", "交易所",
    "美国", "中国", "全球", "国际", "科技", "金融", "能源", "医疗", "消费",
}

SUFFIXES = (
    "股份有限公司", "有限责任公司", "有限公司", "控股集团", "集团", "控股",
    "公司", "股份", "incorporated", "inc.", "inc", "corporation", "corp.",
    "corp", "company", "co.", "ltd.", "ltd", "plc", "holdings", "holding",
    "group", "the",
)

_TICKER_RE = re.compile(r"\b([A-Z]{1,6}(?:[.\-][A-Z])?)\b")


def norm(text: str) -> str:
    """用于比对的归一化：全半角、大小写、空白、常见标点。"""
    t = unicodedata.normalize("NFKC", str(text)).lower()
    t = re.sub(r"[\s，。？！、；：\"'“”‘’（）()《》<>\-_/\\|·]+", "", t)
    return t


def strip_suffix(name: str) -> str:
    t = norm(name)
    changed = True
    while changed:
        changed = False
        for suffix in SUFFIXES:
            s = norm(suffix)
            if s and t.endswith(s) and len(t) > len(s) + 1:
                t = t[: -len(s)]
                changed = True
    return t


@dataclass
class EntityHit:
    type: str  # company | etf | industry
    key: str  # ticker 或 industry_name
    label: str
    score: float
    matched: str

    def to_dict(self) -> dict:
        return {
            "type": self.type,
            "key": self.key,
            "label": self.label,
            "score": round(self.score, 4),
            "matched": self.matched,
        }


class EntityLinker:
    """一张进程内索引，三种实体。"""

    def __init__(self, db_path: Path | str = DEFAULT_DB) -> None:
        self.db_path = Path(db_path).expanduser()
        self._index: dict[str, list[tuple[str, str, str]]] = {}  # type -> [(alias, key, label)]
        self._tickers: dict[str, dict[str, tuple[str, str]]] = {}  # type -> {ticker: (key,label)}
        self._bases: dict[str, dict[str, list[tuple[str, str]]]] = {}  # 裸代码 -> 候选
        self._loaded = False

    # ------------------------------------------------------------ index
    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
        conn.row_factory = sqlite3.Row
        return conn

    def load(self) -> "EntityLinker":
        if self._loaded:
            return self
        conn = self._connect()
        try:
            cur = conn.cursor()
            company: list[tuple[str, str, str]] = []
            tickers_co: dict[str, tuple[str, str]] = {}
            for row in cur.execute(
                "SELECT ticker, security_name FROM company_valuation_snapshot"
            ):
                ticker, label = row["ticker"], row["security_name"]
                if not ticker:
                    continue
                tickers_co[ticker] = (ticker, label)
                for alias in self._alias_variants(label):
                    company.append((alias, ticker, label))

            # 用 security_master 补英文名/别名（只补已经能查到估值的那批 ticker）
            for row in cur.execute("SELECT ticker, name, english_name FROM security_master"):
                ticker = row["ticker"]
                if ticker not in tickers_co:
                    continue
                for raw in (row["name"], row["english_name"]):
                    for alias in self._alias_variants(raw):
                        company.append((alias, ticker, tickers_co[ticker][1]))

            etf: list[tuple[str, str, str]] = []
            tickers_etf: dict[str, tuple[str, str]] = {}
            for row in cur.execute("SELECT ticker, etf_name FROM etf_snapshot_daily"):
                ticker, label = row["ticker"], row["etf_name"]
                if not ticker:
                    continue
                tickers_etf[ticker] = (ticker, label)
                for alias in self._alias_variants(label):
                    etf.append((alias, ticker, label))

            industry: list[tuple[str, str, str]] = []
            for row in cur.execute("SELECT industry_name FROM industry_valuation_l4"):
                name = row["industry_name"]
                if not name or name == "None":
                    continue
                for alias in self._alias_variants(name):
                    industry.append((alias, name, name))
        finally:
            conn.close()

        self._index = {"company": company, "etf": etf, "industry": industry}
        self._tickers = {"company": tickers_co, "etf": tickers_etf, "industry": {}}
        self._bases = {}
        for kind, table in (("company", tickers_co), ("etf", tickers_etf)):
            bases: dict[str, list[tuple[str, str]]] = {}
            for full, (key, label) in table.items():
                base = full.split(".")[0].split("-")[0]
                if len(base) >= 2:
                    bases.setdefault(base, []).append((key, label))
            self._bases[kind] = bases
        for kind in self._index:
            # 长别名优先，保证"美国航空"不会被"美国"抢先
            self._index[kind].sort(key=lambda x: -len(x[0]))
        self._loaded = True
        return self

    @staticmethod
    def _alias_variants(raw: Optional[str]) -> list[str]:
        if not raw:
            return []
        out = []
        base = norm(raw)
        if len(base) >= 2 and base not in STOPWORDS:
            out.append(base)
        short = strip_suffix(raw)
        if short and short != base and len(short) >= 2 and short not in STOPWORDS:
            out.append(short)
        return out

    # ------------------------------------------------------------ match
    def link(self, question: str, entity_type: str, limit: int = 3) -> list[EntityHit]:
        """返回按分数排序的候选。空列表 = 没提到该类型实体。"""
        self.load()
        q = norm(question)
        if not q or entity_type not in self._index:
            return []

        hits: dict[str, EntityHit] = {}

        def push(key: str, label: str, score: float, matched: str) -> None:
            current = hits.get(key)
            if current is None or score > current.score:
                hits[key] = EntityHit(entity_type, key, label, score, matched)

        # 1) ticker 直击（只认原始文本里的大写 token）
        exact = self._tickers.get(entity_type, {})
        bases = self._bases.get(entity_type, {})
        for token in _TICKER_RE.findall(str(question)):
            if token in exact:
                key, label = exact[token]
                push(key, label, 1.5, token)
                continue
            base = token.split(".")[0].split("-")[0]
            if base in exact:
                key, label = exact[base]
                push(key, label, 1.5, base)
                continue
            # 裸代码（AAPL）：只有唯一候选才认，多个就交给上层当歧义处理
            candidates = bases.get(base, [])
            if len(candidates) == 1:
                key, label = candidates[0]
                push(key, label, 1.4, base)

        # 2) 名字子串（别名已按长度倒序，长名字先命中）
        for alias, key, label in self._index[entity_type]:
            if alias and alias in q:
                score = 1.0 + min(0.3, len(alias) / 30.0)
                push(key, label, score, alias)

        ranked = sorted(hits.values(), key=lambda h: (-h.score, -len(h.matched), h.key))
        return ranked[:limit]

    def link_best(self, question: str, entity_type: str) -> tuple[Optional[EntityHit], list[EntityHit]]:
        """返回 (唯一最佳, 同分候选)。同分候选非空时调用方应当拒答而不是猜。"""
        hits = self.link(question, entity_type, limit=5)
        if not hits:
            return None, []
        top = hits[0]
        tied = [h for h in hits[1:] if abs(h.score - top.score) < 1e-9]
        if tied:
            return None, [top, *tied]
        return top, []

    # ------------------------------------------------------------ 诊断
    def stats(self) -> dict[str, int]:
        self.load()
        return {kind: len(items) for kind, items in self._index.items()}


def _selftest() -> int:
    linker = EntityLinker().load()
    print("索引:", linker.stats())
    cases = [
        ("苹果的市盈率", "company"),
        ("英伟达现在市值多少", "company"),
        ("AAPL.O 的市净率", "company"),
        ("特斯拉股价", "company"),
        ("半导体产品行业最新成交额", "industry"),
        ("半导体", "industry"),
        ("费城半导体ETF 的动量", "etf"),
        ("行业市值最高的五个行业", "industry"),
    ]
    for question, kind in cases:
        hit, tied = linker.link_best(question, kind)
        if tied:
            print(f"  AMBIGUOUS {question!r}: {[t.label for t in tied]}")
        elif hit:
            print(f"  {question!r} -> {hit.key} ({hit.label}) score={hit.score:.2f}")
        else:
            print(f"  {question!r} -> 未命中")
    return 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
