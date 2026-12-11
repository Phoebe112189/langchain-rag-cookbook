"""Structured catalog — 结构化库的语义层（P0-2）

把 19 张因子表的**结构**（来自 DB）与**语义**（来自 `config/structured_catalog_v1.yaml`）
合成一个可校验的目录，供后续 QueryPlan / NL→SQL 使用。

三个必须解决的现实问题，本模块各自对应一个机制：

1. **单位不统一**：同一个列名在不同表/不同口径下单位不同
   （`market_trade_daily.total_amount` 在 `ifind` 是亿美元、在 `exchange` 是百万美元；
   `*_bil_usd` 实际是亿美元而非十亿美元）。→ `unit_status` 三态 + 聚合前强校验。
2. **覆盖不统一**：19 张表里只有 4 张是时序，其余是单截面。
   → `grain` + `coverage`，时序查询打在截面上直接拒绝。
3. **指标不确定存在**：库里没有毛利率、营收、EPS。
   → 三态 `mapped / text_only / absent`，未覆盖一律拒答而不是猜。

用法：
    from rag.structured_catalog import StructuredCatalog
    cat = StructuredCatalog.load()
    r = cat.resolve("成交额")
    r.metric.state, r.metric.table, r.confidence
    cat.validate_plan({"table": "market_trade_daily", "metrics": ["total_amount"],
                       "variant": "ifind", "limit": 20})

CLI：
    venv/bin/python -m rag.structured_catalog --check          # 漂移 + 自测
    venv/bin/python -m rag.structured_catalog --resolve 毛利率
    venv/bin/python -m rag.structured_catalog --ddl market_trade_daily
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sqlite3
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

try:  # PyYAML 在 venv 内可用；缺失时给出明确错误而不是静默降级
    import yaml
except ImportError as exc:  # pragma: no cover
    raise ImportError("structured_catalog 需要 PyYAML（venv 内已安装）") from exc

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "config" / "structured_catalog_v1.yaml"
DEFAULT_DB = ROOT / "artifacts" / "quant" / "quant_structured.db"

STATE_MAPPED = "mapped"
STATE_TEXT_ONLY = "text_only"
STATE_ABSENT = "absent"

UNIT_VERIFIED = "verified"
UNIT_INFERRED = "inferred"
UNIT_UNVERIFIED = "unverified"
UNIT_INCONSISTENT = "inconsistent"


# ---------------------------------------------------------------- dataclasses
DEFAULT_AGG = ("avg", "min", "max", "count")


@dataclass
class ColumnAnnotation:
    name: str
    unit: str = ""
    unit_status: str = UNIT_UNVERIFIED
    semantics: str = ""
    unit_evidence: str = ""
    unit_by_variant: dict[str, str] = field(default_factory=dict)
    agg: list[str] = field(default_factory=lambda: list(DEFAULT_AGG))
    caveats: list[str] = field(default_factory=list)

    @property
    def aggregatable(self) -> bool:
        """只有单位已核实的列才允许跨行聚合/排序。"""
        return self.unit_status == UNIT_VERIFIED

    def effective_unit(self, variant: str | None) -> str | None:
        """口径已绑定时返回该口径的单位；否则返回 None（表示不确定）。"""
        if self.unit_by_variant:
            if variant and variant in self.unit_by_variant:
                return self.unit_by_variant[variant]
            return None
        if self.unit_status == UNIT_VERIFIED:
            return self.unit
        return None

    def allows(self, func: str) -> bool:
        return func in self.agg


@dataclass
class TableSpec:
    name: str
    grain: str
    time_column: str
    coverage: dict[str, Any]
    entity_keys: list[str]
    source_dataset: str
    source_file: str
    vectorization_policy: str
    caveats: list[str]
    columns: dict[str, ColumnAnnotation]
    default_variant: str = ""
    dirty_rows: list[str] = field(default_factory=list)

    @property
    def is_series(self) -> bool:
        return self.grain in ("series", "series_by_variant", "raw_landing")

    def column(self, name: str) -> Optional[ColumnAnnotation]:
        return self.columns.get(name)


@dataclass
class Metric:
    id: str
    zh: str
    state: str
    table: str = ""
    column: str = ""
    unit: str = ""
    grain: str = ""
    confidence: float = 0.0
    synonyms: list[str] = field(default_factory=list)
    reason: str = ""
    caveats: list[str] = field(default_factory=list)
    derived_from: str = ""

    @property
    def queryable(self) -> bool:
        return self.state == STATE_MAPPED and bool(self.table) and bool(self.column)


@dataclass
class ResolveResult:
    query: str
    matched_text: str
    confidence: float
    metric: Optional[Metric]
    candidates: list[Metric] = field(default_factory=list)
    rejected_reason: str = ""

    @property
    def ok(self) -> bool:
        return self.metric is not None and self.rejected_reason == ""


# ---------------------------------------------------------------- helpers
_FULLWIDTH = str.maketrans("（）／　％", "()/ %")


def normalize(term: str) -> str:
    t = (term or "").strip().translate(_FULLWIDTH)
    t = re.sub(r"[\s_\-]+", "", t)
    return t.lower()


class StructuredCatalog:
    def __init__(
        self,
        config: dict[str, Any],
        db_path: Optional[Path] = None,
        db_columns: Optional[dict[str, list[str]]] = None,
    ) -> None:
        self.config = config
        self.db_path = Path(db_path) if db_path else None
        self.db_columns = db_columns or {}
        self.policy = config.get("policy", {}) or {}
        self.entity_key = config.get("entity_key", {}) or {}
        self.tables: dict[str, TableSpec] = {}
        self.metrics: list[Metric] = []
        self._alias_index: dict[str, list[Metric]] = {}
        self._load_tables()
        self._load_metrics()

    # ------------------------------------------------------------ loading
    @classmethod
    def load(
        cls,
        catalog_path: Path | str = DEFAULT_CATALOG,
        db_path: Path | str | None = DEFAULT_DB,
    ) -> "StructuredCatalog":
        catalog_path = Path(catalog_path).expanduser()
        with catalog_path.open("r", encoding="utf-8") as fh:
            config = yaml.safe_load(fh) or {}
        db_columns = None
        db_resolved = None
        if db_path:
            db_resolved = Path(db_path).expanduser()
            if db_resolved.exists():
                db_columns = _read_db_columns(db_resolved)
        return cls(config, db_resolved, db_columns)

    def _load_tables(self) -> None:
        for raw in self.config.get("tables", []) or []:
            cols: dict[str, ColumnAnnotation] = {}
            for cname, meta in (raw.get("columns") or {}).items():
                meta = meta or {}
                cols[cname] = ColumnAnnotation(
                    name=cname,
                    unit=str(meta.get("unit", "")),
                    unit_status=str(meta.get("unit_status", UNIT_UNVERIFIED)),
                    semantics=str(meta.get("semantics", "")),
                    unit_evidence=str(meta.get("unit_evidence", "")),
                    unit_by_variant=dict(meta.get("unit_by_variant") or {}),
                    agg=list(meta.get("agg") or DEFAULT_AGG),
                    caveats=list(meta.get("caveats") or []),
                )
            spec = TableSpec(
                name=raw["name"],
                grain=str(raw.get("grain", "unknown")),
                time_column=str(raw.get("time_column", "")),
                coverage=dict(raw.get("coverage") or {}),
                entity_keys=list(raw.get("entity_keys") or []),
                source_dataset=str(raw.get("source_dataset", "")),
                source_file=str(raw.get("source_file", "")),
                vectorization_policy=str(raw.get("vectorization_policy", "")),
                caveats=list(raw.get("caveats") or []),
                columns=cols,
                default_variant=str(raw.get("default_variant", "") or ""),
                dirty_rows=list(raw.get("dirty_rows") or []),
            )
            self.tables[spec.name] = spec

    def _load_metrics(self) -> None:
        for raw in self.config.get("metrics", []) or []:
            metric = Metric(
                id=raw["id"],
                zh=raw["zh"],
                state=raw.get("state", STATE_ABSENT),
                table=raw.get("table", "") or "",
                column=raw.get("column", "") or "",
                unit=str(raw.get("unit", "") or ""),
                grain=raw.get("grain", "") or "",
                confidence=float(raw.get("confidence", 0.0) or 0.0),
                synonyms=list(raw.get("synonyms") or []),
                reason=raw.get("reason", "") or "",
                caveats=list(raw.get("caveats") or []),
                derived_from=raw.get("derived_from", "") or "",
            )
            self.metrics.append(metric)
            for alias in {metric.zh, *metric.synonyms}:
                key = normalize(alias)
                if not key:
                    continue
                self._alias_index.setdefault(key, []).append(metric)

    # ------------------------------------------------------------ resolving
    def resolve(self, term: str) -> ResolveResult:
        """中文/英文指标名 → Metric。未覆盖时返回空结果而不是猜。"""
        norm = normalize(term)
        if not norm:
            return ResolveResult(term, "", 0.0, None, rejected_reason="empty_term")

        exact = self._alias_index.get(norm, [])
        if len(exact) == 1:
            return ResolveResult(term, term, 1.0, exact[0])
        if len(exact) > 1:
            return ResolveResult(
                term, term, 0.6, None, candidates=exact,
                rejected_reason="ambiguous_alias",
            )

        # 子串包含：查询词包含别名，或别名包含查询词
        contains: list[tuple[int, Metric]] = []
        for alias, metrics in self._alias_index.items():
            if len(alias) < 2:
                continue
            if alias in norm or norm in alias:
                for m in metrics:
                    contains.append((len(alias), m))
        if contains:
            contains.sort(key=lambda x: -x[0])
            best_len, best = contains[0]
            same_best = [m for ln, m in contains if ln == best_len]
            uniq = {m.id: m for m in same_best}
            if len(uniq) == 1:
                conf = 0.90 if best_len >= len(norm) else 0.84
                return ResolveResult(term, term, conf, best)
            return ResolveResult(
                term, term, 0.6, None, candidates=list(uniq.values()),
                rejected_reason="ambiguous_substring",
            )

        # 模糊：仅作候选提示，永不直接用于生成 SQL
        pool = list({m.id: m for m in self.metrics}.values())
        scored = []
        for m in pool:
            ratio = max(
                difflib.SequenceMatcher(None, norm, normalize(a)).ratio()
                for a in [m.zh, *m.synonyms] if a
            )
            if ratio >= 0.65:
                scored.append((ratio, m))
        scored.sort(key=lambda x: -x[0])
        if scored:
            top = [m for r, m in scored[:3]]
            return ResolveResult(
                term, term, round(scored[0][0] * 0.7, 3), None,
                candidates=top, rejected_reason="fuzzy_only",
            )
        return ResolveResult(term, term, 0.0, None, rejected_reason="unmapped")

    def scan(self, text: str, min_len: int = 2) -> list[tuple[str, Metric]]:
        """在自然语言句子里做最长别名匹配（不重叠）。

        用于路由前置判断"这句话里有没有可查指标"，比整句 resolve 稳。
        返回 [(matched_alias, metric), ...]，按出现顺序。
        """
        norm = normalize(text)
        if not norm:
            return []
        aliases = sorted(
            (a for a in self._alias_index if len(a) >= min_len), key=len, reverse=True
        )
        taken = [False] * len(norm)
        hits: list[tuple[int, str, Metric]] = []
        for alias in aliases:
            start = 0
            while True:
                idx = norm.find(alias, start)
                if idx < 0:
                    break
                span = range(idx, idx + len(alias))
                if not any(taken[i] for i in span):
                    for i in span:
                        taken[i] = True
                    metrics = self._alias_index[alias]
                    # 同一别名多指标时取置信度最高者，歧义留给上层处理
                    best = max(metrics, key=lambda m: m.confidence)
                    hits.append((idx, alias, best))
                start = idx + 1
        hits.sort(key=lambda x: x[0])
        return [(a, m) for _, a, m in hits]

    # ------------------------------------------------------------ validation
    def drift_report(self) -> dict[str, Any]:
        """YAML 与真实 DB 结构的一致性检查。"""
        issues: list[dict[str, str]] = []
        if not self.db_columns:
            return {"available": False, "issues": [], "note": "db not reachable"}

        db_tables = set(self.db_columns)
        cat_tables = set(self.tables)
        for t in sorted(cat_tables - db_tables):
            issues.append({"type": "table_missing_in_db", "table": t})
        for t in sorted(db_tables - cat_tables):
            issues.append({"type": "table_not_in_catalog", "table": t})

        for name, spec in self.tables.items():
            cols = self.db_columns.get(name)
            if cols is None:
                continue
            for cname in spec.columns:
                if cname not in cols:
                    issues.append(
                        {"type": "column_missing_in_db", "table": name, "column": cname}
                    )
            if spec.time_column and spec.time_column not in cols:
                issues.append(
                    {
                        "type": "time_column_missing",
                        "table": name,
                        "column": spec.time_column,
                    }
                )
            for m in self.metrics:
                if m.table == name and m.state == STATE_MAPPED and m.column not in cols:
                    issues.append(
                        {
                            "type": "metric_column_missing",
                            "table": name,
                            "column": m.column,
                            "metric": m.id,
                        }
                    )
        return {
            "available": True,
            "issue_count": len(issues),
            "issues": issues,
            "db_tables": len(db_tables),
            "catalog_tables": len(cat_tables),
        }

    def validate_plan(self, plan: dict[str, Any]) -> list[str]:
        """QueryPlan 准入校验；返回错误列表，空列表表示可执行。"""
        errors: list[str] = []
        table = plan.get("table", "")
        spec = self.tables.get(table)
        if not spec:
            return [f"unknown_table: {table}"]

        metrics = plan.get("metrics") or []
        if not metrics and not (plan.get("aggregate") or {}).get("column"):
            errors.append("no_metrics")
        for col in metrics:
            if col not in spec.columns and col not in self._db_cols(table):
                errors.append(f"unknown_column: {table}.{col}")
        for pred in plan.get("predicates") or []:
            col = str(pred.get("column", ""))
            if col and col not in spec.columns and col not in self._db_cols(table):
                errors.append(f"unknown_predicate_column: {table}.{col}")

        limit = plan.get("limit", self.policy.get("max_limit", 200))
        if not isinstance(limit, int) or limit <= 0:
            errors.append("invalid_limit")
        elif limit > int(self.policy.get("max_limit", 200)):
            errors.append(f"limit_exceeds_max: {limit}")

        if table == "market_trade_daily" and not plan.get("variant"):
            errors.append("variant_required: market_trade_daily 有两套口径，必须显式指定")

        # 只有真正把多行合并的写法才需要单位已核实；ORDER BY 是单调变换，与单位无关
        aggregates = bool(plan.get("group_by") or plan.get("aggregate"))
        if aggregates and self.policy.get("require_verified_unit_for_aggregation", True):
            for col in metrics:
                ann = spec.column(col)
                if ann is None:
                    continue
                if ann.unit_status != UNIT_VERIFIED:
                    errors.append(
                        f"unit_not_verified: {table}.{col} ({ann.unit_status}) 不允许聚合/排序"
                    )

        if plan.get("aggregate") and not plan.get("group_by") and spec.grain == "series_by_variant":
            errors.append("aggregate_without_variant: 跨口径聚合会混合单位")

        time_range = plan.get("time_range")
        if time_range and not spec.is_series:
            errors.append(f"time_series_on_cross_section: {table} 是单截面，不支持时间区间")
        if time_range and spec.is_series and not spec.time_column:
            errors.append(f"missing_time_column: {table}")

        return errors

    def _db_cols(self, table: str) -> list[str]:
        return self.db_columns.get(table, [])

    # ------------------------------------------------------------ rendering
    def ddl(self, table: str) -> str:
        spec = self.tables.get(table)
        if not spec:
            raise KeyError(table)
        lines = [f"CREATE TABLE {table} ("]
        for cname in self._db_cols(table) or list(spec.columns):
            ann = spec.column(cname)
            note = ""
            if ann and ann.unit:
                note = f"  -- {ann.unit} [{ann.unit_status}]"
            lines.append(f"  {cname},{note}" if note else f"  {cname},")
        lines[-1] = lines[-1].rstrip(",")
        lines.append(")")
        header = [
            f"-- grain: {spec.grain}",
            f"-- time_column: {spec.time_column} coverage {spec.coverage}",
        ]
        if spec.source_file:
            header.append(f"-- source: {spec.source_file}")
        for c in spec.caveats:
            header.append(f"-- caveat: {c}")
        return "\n".join(header + lines)

    def prompt_context(self, table: str) -> str:
        spec = self.tables[table]
        anns = [
            f"  {c}: {a.unit} ({a.unit_status})" + (f" — {a.semantics}" if a.semantics else "")
            for c, a in spec.columns.items()
            if a.unit
        ]
        parts = [self.ddl(table)]
        if anns:
            parts.append("-- 字段口径：\n" + "\n".join(anns))
        return "\n".join(parts)

    # ------------------------------------------------------------ self test
    def self_test(self, min_confidence: float | None = None) -> dict[str, Any]:
        """目录自洽性：每个 mapped 指标的每个别名都必须唯一指回自己。

        只测 canonical zh 会恒过（别名表是精确索引），所以这里遍历
        `zh + synonyms` 全量别名，能抓出跨指标别名冲突。
        """
        threshold = (
            min_confidence
            if min_confidence is not None
            else float(self.policy.get("min_confidence", 0.8))
        )
        fails, oks = [], []
        for m in self.metrics:
            for alias in [m.zh, *m.synonyms]:
                r = self.resolve(alias)
                if r.metric and r.metric.id == m.id and r.confidence >= threshold:
                    oks.append({"metric": m.id, "alias": alias, "confidence": r.confidence})
                else:
                    fails.append(
                        {
                            "metric": m.id,
                            "alias": alias,
                            "got": r.metric.id if r.metric else None,
                            "confidence": r.confidence,
                            "reason": r.rejected_reason,
                            "candidates": [c.id for c in r.candidates],
                        }
                    )
        total = len(oks) + len(fails)
        return {
            "alias_total": total,
            "passed": len(oks),
            "failed": len(fails),
            "pass_rate": round(len(oks) / total, 4) if total else 0.0,
            "threshold": threshold,
            "failures": fails,
        }

    def probe_test(self, probe_path: Path | str) -> dict[str, Any]:
        """用自然语言问句夹具验收："这句话里能不能找到对的指标"。"""
        probe_path = Path(probe_path).expanduser()
        payload = json.loads(probe_path.read_text(encoding="utf-8"))
        cases = payload.get("cases", [])
        rows, passed = [], 0
        for case in cases:
            hits = self.scan(case["text"])
            got = [m.id for _, m in hits]
            states = {m.id: m.state for _, m in hits}
            expect = case.get("expect_metric")
            state = case.get("expect_state", STATE_MAPPED)
            if expect:
                ok = expect in got
            else:  # 期望"找不到"的负例
                ok = not got
            if not ok and expect and state == STATE_MAPPED:
                # 允许经 resolve 兜底（整句就是指标名的情况）
                r = self.resolve(case["text"])
                ok = bool(r.metric and r.metric.id == expect)
                if ok:
                    got = [r.metric.id]
                    states = {r.metric.id: r.metric.state}
            if ok and expect and state != STATE_MAPPED:
                ok = states.get(expect) == state
            passed += int(ok)
            rows.append(
                {
                    "id": case["id"],
                    "text": case["text"],
                    "expect": expect or "(none)",
                    "expect_state": state,
                    "got": got,
                    "got_state": states.get(expect) if expect else None,
                    "ok": ok,
                }
            )
        return {
            "probe_total": len(cases),
            "passed": passed,
            "failed": len(cases) - passed,
            "pass_rate": round(passed / len(cases), 4) if cases else 0.0,
            "rows": rows,
        }

    def coverage_summary(self) -> dict[str, Any]:
        states: dict[str, int] = {}
        for m in self.metrics:
            states[m.state] = states.get(m.state, 0) + 1
        series = [t.name for t in self.tables.values() if t.is_series]
        cross = [t.name for t in self.tables.values() if t.grain == "cross_section"]
        empty = [t.name for t in self.tables.values() if t.grain == "empty"]
        return {
            "metrics_total": len(self.metrics),
            "by_state": states,
            "tables_total": len(self.tables),
            "series_tables": series,
            "cross_section_tables": cross,
            "empty_tables": empty,
        }


# ---------------------------------------------------------------- db access
def _read_db_columns(db_path: Path) -> dict[str, list[str]]:
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        cur = conn.cursor()
        tables = [
            r[0]
            for r in cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%' ORDER BY name"
            )
        ]
        out = {}
        for t in tables:
            out[t] = [r[1] for r in cur.execute(f'PRAGMA table_info("{t}")')]
        return out
    finally:
        conn.close()


# ---------------------------------------------------------------- CLI
def _main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Structured catalog check / resolve")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG))
    parser.add_argument("--db", default=str(DEFAULT_DB))
    parser.add_argument("--check", action="store_true", help="漂移检查 + 自测")
    parser.add_argument("--probe", default="", help="自然语言问句夹具路径")
    parser.add_argument("--resolve", default="", help="解析一个中文指标名")
    parser.add_argument("--scan", default="", help="在一句话里扫描指标")
    parser.add_argument("--ddl", default="", help="打印某张表的 prompt DDL")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)

    cat = StructuredCatalog.load(args.catalog, args.db)

    if args.scan:
        hits = cat.scan(args.scan)
        print(
            json.dumps(
                [{"alias": a, "metric": m.id, "state": m.state} for a, m in hits],
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    if args.resolve:
        r = cat.resolve(args.resolve)
        payload = {
            "query": r.query,
            "confidence": r.confidence,
            "state": r.metric.state if r.metric else None,
            "metric": r.metric.id if r.metric else None,
            "table": r.metric.table if r.metric else None,
            "column": r.metric.column if r.metric else None,
            "rejected_reason": r.rejected_reason,
            "candidates": [m.id for m in r.candidates],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2) if args.json else payload)
        return 0 if r.ok else 1

    if args.ddl:
        print(cat.prompt_context(args.ddl))
        return 0

    drift = cat.drift_report()
    selftest = cat.self_test()
    summary = cat.coverage_summary()
    probe = cat.probe_test(args.probe) if args.probe else None
    if args.json:
        print(
            json.dumps(
                {"drift": drift, "self_test": selftest, "coverage": summary, "probe": probe},
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"tables: {summary['tables_total']}  metrics: {summary['metrics_total']}")
        print(f"  by state: {summary['by_state']}")
        print(f"  series: {len(summary['series_tables'])} -> {summary['series_tables']}")
        print(f"  cross-section: {len(summary['cross_section_tables'])}")
        print(f"  empty: {summary['empty_tables']}")
        print(f"drift: available={drift['available']} issues={drift.get('issue_count', 0)}")
        for issue in drift.get("issues", [])[:20]:
            print("  -", issue)
        print(
            f"self-test: {selftest['passed']}/{selftest['alias_total']} aliases "
            f"pass_rate={selftest['pass_rate']} threshold={selftest['threshold']}"
        )
        for f in selftest["failures"][:20]:
            print("  !", f)
        if probe:
            print(
                f"probe: {probe['passed']}/{probe['probe_total']} "
                f"pass_rate={probe['pass_rate']}"
            )
            for row in probe["rows"]:
                if not row["ok"]:
                    print("  x", row)
    failed = bool(drift.get("issues")) or bool(selftest["failures"])
    if probe:
        failed = failed or bool(probe["failed"])
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(_main())
