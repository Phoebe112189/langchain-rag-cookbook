"""Read-only SQL executor for the structured factor store (P0-3).

设计目标不是"能执行 SQL"，而是**让绕过目录的 SQL 执行不了**。

三道门，全部在 AST 上做，不靠字符串拼接：

1. 结构门：单条 `SELECT`；表在目录白名单内；列在表内真实存在；
   禁止 `SELECT *`；禁止 DDL/DML/ATTACH/PRAGMA；LIMIT 必须为正且 ≤ 上限。
2. 语义门：`market_trade_daily` 必须绑定 `source_variant`；
   聚合函数必须在列的 `agg` 白名单内（`SUM(pe_ttm)` 直接拒）；
   `SUM` 作用于口径未定的列直接拒（单位可能是亿美元也可能是百万美元）。
3. 防火墙门：`research_sandbox.FORBIDDEN_COGALPHA_FIELDS` 在 SQL 层复刻；
   向量层的拦截管不到 SQL 层，这里是新开的口子，必须同源。

每次调用（含被拒）都往 `artifacts/quant/structured_sql_audit.jsonl` 追加一行，
可回放、可对账。

用法：
    from rag.sql_executor import SqlExecutor
    ex = SqlExecutor()
    r = ex.run("SELECT ticker, close_usd FROM security_master WHERE ticker = 'AAPL.O'")
    r.rows, r.effective_units

CLI：
    venv/bin/python -m rag.sql_executor --sql "SELECT ..."
    venv/bin/python -m rag.sql_executor --selftest
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import sys
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Optional, Sequence

try:
    import sqlglot
    from sqlglot import exp
except ImportError as exc:  # pragma: no cover
    raise ImportError("sql_executor 需要 sqlglot：venv/bin/pip install sqlglot") from exc

from rag.research_sandbox import FORBIDDEN_COGALPHA_FIELDS
from rag.structured_catalog import (
    DEFAULT_AGG,
    DEFAULT_CATALOG,
    DEFAULT_DB,
    ColumnAnnotation,
    StructuredCatalog,
)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_AUDIT = ROOT / "artifacts" / "quant" / "structured_sql_audit.jsonl"

# 向量层之外新增的列级黑名单：任何名字像"标签/未来收益/样本外"的列一律拒。
EXTRA_FORBIDDEN_COLUMNS = {
    "label",
    "labels",
    "target",
    "y_true",
    "y_pred",
    "future_return",
    "fwd_return",
    "fwd_ret",
    "next_return",
    "realized_return",
    "backtest_pnl",
}

# SQLite 里能读写文件或执行代码的函数，即使只读连接也不允许出现。
FORBIDDEN_FUNCTIONS = {
    "load_extension",
    "writefile",
    "readfile",
    "edit",
    "shell",
    "system",
    "eval",
    "fts3_tokenizer",
    "zipfile",
    "sqlite_compileoption_get",
}

AGG_KIND = {
    exp.Sum: "sum",
    exp.Avg: "avg",
    exp.Min: "min",
    exp.Max: "max",
    exp.Count: "count",
}

MAX_LIMIT = 200
TIMEOUT_MS = 3000


class SqlRejected(Exception):
    """门禁拒绝。reason 是稳定的机器可读码，detail 给人看。"""

    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(f"{reason}: {detail}" if detail else reason)
        self.reason = reason
        self.detail = detail


@dataclass
class QueryResult:
    sql_original: str
    sql_executed: str
    sql_hash: str
    columns: list[str]
    rows: list[dict[str, Any]]
    row_count: int
    elapsed_ms: float
    audit_id: str
    tables: list[str] = field(default_factory=list)
    columns_used: list[str] = field(default_factory=list)
    variant: Optional[str] = None
    effective_units: dict[str, str] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    rejected_reason: str = ""
    rejected_detail: str = ""

    @property
    def ok(self) -> bool:
        return not self.rejected_reason


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class SqlExecutor:
    def __init__(
        self,
        catalog: Optional[StructuredCatalog] = None,
        db_path: Path | str = DEFAULT_DB,
        audit_path: Path | str | None = DEFAULT_AUDIT,
        max_limit: int = MAX_LIMIT,
        timeout_ms: int = TIMEOUT_MS,
    ) -> None:
        self.catalog = catalog or StructuredCatalog.load(DEFAULT_CATALOG, db_path)
        self.db_path = Path(db_path).expanduser()
        self.audit_path = Path(audit_path).expanduser() if audit_path else None
        self.max_limit = max_limit
        self.timeout_ms = timeout_ms
        self.allowed_tables = set(self.catalog.tables)
        self.forbidden_columns = {
            c.lower() for c in (set(FORBIDDEN_COGALPHA_FIELDS) | EXTRA_FORBIDDEN_COLUMNS)
        }
        self._db_columns = self._read_columns()

    # ------------------------------------------------------------ connection
    def _read_columns(self) -> dict[str, list[str]]:
        conn = self._connect()
        try:
            cur = conn.cursor()
            out = {}
            for t in self.allowed_tables:
                out[t] = [r[1] for r in cur.execute(f'PRAGMA table_info("{t}")')]
            return out
        finally:
            conn.close()

    def _connect(self) -> sqlite3.Connection:
        if not self.db_path.exists():
            raise FileNotFoundError(self.db_path)
        conn = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA query_only = ON")
        except sqlite3.Error:  # pragma: no cover - 只读连接下极少失败
            pass
        return conn

    # ------------------------------------------------------------ public
    def run(
        self,
        sql: str,
        params: Optional[Sequence[Any]] = None,
        allow_limit_injection: bool = True,
    ) -> QueryResult:
        started = time.monotonic()
        audit_id = uuid.uuid4().hex[:12]
        meta: dict[str, Any] = {"tables": [], "columns": [], "variant": None}
        try:
            plan = self._validate(sql, allow_limit_injection, meta)
            result = self._execute(plan["sql"], params, started, audit_id)
            result.sql_original = sql
            result.tables = meta["tables"]
            result.columns_used = meta["columns"]
            result.variant = meta["variant"]
            result.effective_units = plan["effective_units"]
            result.warnings = plan["warnings"]
            self._audit(audit_id, "ok", sql, plan["sql"], result, params=params)
            return result
        except SqlRejected as exc:
            result = QueryResult(
                sql_original=sql,
                sql_executed="",
                sql_hash=_sha(sql),
                columns=[],
                rows=[],
                row_count=0,
                elapsed_ms=round((time.monotonic() - started) * 1000, 2),
                audit_id=audit_id,
                tables=meta.get("tables", []),
                columns_used=meta.get("columns", []),
                variant=meta.get("variant"),
                rejected_reason=exc.reason,
                rejected_detail=exc.detail,
            )
            self._audit(
                audit_id, "rejected", sql, "", result, params=params, extra={"reason": exc.reason}
            )
            return result

    def explain(self, sql: str) -> list[dict[str, Any]]:
        conn = self._connect()
        try:
            return [dict(r) for r in conn.execute(f"EXPLAIN QUERY PLAN {sql}")]
        finally:
            conn.close()

    # ------------------------------------------------------------ validation
    def _validate(
        self, sql: str, allow_limit_injection: bool, meta: dict[str, Any]
    ) -> dict[str, Any]:
        if not sql or not sql.strip():
            raise SqlRejected("empty_sql")

        self._check_dangerous_text(sql)

        try:
            statements = [s for s in sqlglot.parse(sql, read="sqlite") if s is not None]
        except Exception as exc:  # sqlglot 的 ParseError 类型随版本变化
            raise SqlRejected("parse_error", str(exc)[:200]) from exc

        if len(statements) != 1:
            raise SqlRejected("multiple_statements", f"解析出 {len(statements)} 条语句")
        root = statements[0]
        if not isinstance(root, exp.Select):
            raise SqlRejected(
                "not_select", f"只允许单条 SELECT，实际是 {type(root).__name__}"
            )

        self._check_star(root)
        tables = self._check_tables(root)
        meta["tables"] = sorted(set(tables.values()))
        columns = self._check_columns(root, tables)
        meta["columns"] = sorted(columns)
        variant = self._check_variant(root, tables)
        meta["variant"] = variant
        effective_units, warnings = self._check_aggregations(root, tables, variant)

        sql_executed, limit_info = self._normalize_limit(root, sql, allow_limit_injection)
        if limit_info:
            warnings.append(limit_info)

        return {
            "sql": sql_executed,
            "effective_units": effective_units,
            "warnings": warnings,
        }

    def _check_dangerous_text(self, sql: str) -> None:
        lowered = sql.lower()
        for fn in FORBIDDEN_FUNCTIONS:
            if re.search(rf"\b{re.escape(fn)}\s*\(", lowered):
                raise SqlRejected("forbidden_function", fn)
        if re.search(r"\battach\s+database\b", lowered):
            raise SqlRejected("forbidden_statement", "ATTACH DATABASE")

    def _check_star(self, root: exp.Select) -> None:
        for projection in root.expressions:
            node = projection.unalias() if hasattr(projection, "unalias") else projection
            if isinstance(node, exp.Star):
                raise SqlRejected("select_star", "必须显式列名")
            if isinstance(node, exp.Column) and isinstance(node.this, exp.Star):
                raise SqlRejected("select_star", f"{node.sql()} 不允许")

    def _check_tables(self, root: exp.Select) -> dict[str, str]:
        """返回 alias -> 真实表名。"""
        tables: dict[str, str] = {}
        for table in root.find_all(exp.Table):
            name = table.name
            if not name:
                continue
            if name.lower().startswith("sqlite_"):
                raise SqlRejected("system_table", name)
            if name not in self.allowed_tables:
                raise SqlRejected("table_not_allowed", name)
            tables[table.alias_or_name] = name
        if not tables:
            raise SqlRejected("no_table")
        return tables

    def _resolve_table(self, column: exp.Column, tables: dict[str, str]) -> Optional[str]:
        qualifier = column.table
        if qualifier:
            return tables.get(qualifier)
        owners = [t for alias, t in tables.items() if column.name in self._db_columns.get(t, [])]
        if len(owners) == 1:
            return owners[0]
        if len(owners) > 1:
            raise SqlRejected(
                "ambiguous_column", f"{column.name} 同时存在于 {sorted(owners)}，请加表名限定"
            )
        # 单表查询时允许交给 DB 报错，但这里直接判未知列
        if len(set(tables.values())) == 1:
            return next(iter(tables.values()))
        return None

    def _check_columns(self, root: exp.Select, tables: dict[str, str]) -> set[str]:
        used: set[str] = set()
        for column in root.find_all(exp.Column):
            if isinstance(column.this, exp.Star):
                continue
            name = column.name
            if name.lower() in self.forbidden_columns:
                raise SqlRejected("forbidden_column", name)
            table = self._resolve_table(column, tables)
            if table is None:
                raise SqlRejected("column_not_found", name)
            if name not in self._db_columns.get(table, []):
                raise SqlRejected("column_not_in_table", f"{table}.{name}")
            used.add(f"{table}.{name}")
        return used

    def _check_variant(self, root: exp.Select, tables: dict[str, str]) -> Optional[str]:
        involved = set(tables.values())
        if "market_trade_daily" not in involved:
            return None
        for eq in root.find_all(exp.EQ):
            left, right = eq.left, eq.right
            for col, lit in ((left, right), (right, left)):
                if isinstance(col, exp.Column) and col.name == "source_variant":
                    value = self._literal_str(lit)
                    if value in ("ifind", "exchange"):
                        return value
        for node in root.find_all(exp.In):
            if isinstance(node.this, exp.Column) and node.this.name == "source_variant":
                values = [self._literal_str(v) for v in node.expressions]
                values = [v for v in values if v]
                if len(values) == 1 and values[0] in ("ifind", "exchange"):
                    return values[0]
        raise SqlRejected(
            "variant_required",
            "market_trade_daily 有两套口径（ifind=亿美元/亿股，exchange=百万美元/百万股），"
            "查询必须带 source_variant = 'ifind' 或 'exchange'",
        )

    def _check_aggregations(
        self, root: exp.Select, tables: dict[str, str], variant: Optional[str]
    ) -> tuple[dict[str, str], list[str]]:
        effective: dict[str, str] = {}
        warnings: list[str] = []
        for node in root.find_all(exp.AggFunc):
            kind = AGG_KIND.get(type(node))
            if kind is None:
                raise SqlRejected("unsupported_aggregate", type(node).__name__)

            inner = list(node.find_all(exp.Column))
            if not inner:
                if kind != "count":
                    raise SqlRejected("aggregate_without_column", kind)
                continue

            for column in inner:
                table = self._resolve_table(column, tables)
                if table is None:
                    continue
                ann = self._annotation(table, column.name)

                if kind == "sum":
                    unit = ann.effective_unit(variant)
                    if unit is None:
                        raise SqlRejected(
                            "unit_unresolved_for_sum",
                            f"{table}.{column.name} 的单位随口径变化，SUM 前必须绑定 variant",
                        )
                    effective[f"{table}.{column.name}"] = unit

                if not ann.allows(kind):
                    raise SqlRejected(
                        "aggregation_not_allowed",
                        f"{table}.{column.name} 不允许 {kind.upper()}（允许：{ann.agg}）",
                    )

                if kind == "sum" and ann.name in self._zero_trap_columns(table):
                    warnings.append(f"{table}.{ann.name} 存在 0.0 缺值，SUM 前建议先过滤")
        return effective, warnings

    @staticmethod
    def _zero_trap_columns(table: str) -> set[str]:
        if table == "market_trade_daily":
            return {"total_amount"}
        return set()

    def _annotation(self, table: str, column: str) -> ColumnAnnotation:
        spec = self.catalog.tables.get(table)
        if spec and spec.column(column):
            return spec.column(column)  # type: ignore[return-value]
        return ColumnAnnotation(name=column, agg=list(DEFAULT_AGG))

    def _normalize_limit(
        self, root: exp.Select, original: str, allow_injection: bool
    ) -> tuple[str, str]:
        limit_node = root.args.get("limit")
        if limit_node is not None:
            value = self._literal_int(limit_node.expression)
            if value is None:
                raise SqlRejected("invalid_limit", "LIMIT 必须是整数字面量")
            if value <= 0:
                raise SqlRejected("invalid_limit", f"LIMIT 必须为正，收到 {value}")
            if value > self.max_limit:
                raise SqlRejected("limit_exceeds_max", f"{value} > {self.max_limit}")
            return root.sql(dialect="sqlite"), ""
        if not allow_injection:
            raise SqlRejected("limit_required")
        root = root.limit(self.max_limit)
        return root.sql(dialect="sqlite"), f"未写 LIMIT，已注入 LIMIT {self.max_limit}"

    # ------------------------------------------------------------ execution
    def _execute(
        self, sql: str, params: Optional[Sequence[Any]], started: float, audit_id: str
    ) -> QueryResult:
        conn = self._connect()
        deadline = time.monotonic() + self.timeout_ms / 1000

        def _guard() -> int:
            return 1 if time.monotonic() > deadline else 0

        try:
            conn.set_progress_handler(_guard, 2000)
            bound = tuple(params or ())
            try:
                conn.execute(f"EXPLAIN QUERY PLAN {sql}", bound).fetchall()
            except sqlite3.Error as exc:
                raise SqlRejected("plan_error", str(exc)) from exc
            try:
                cur = conn.execute(sql, bound)
                raw = cur.fetchall()
                columns = [d[0] for d in cur.description] if cur.description else []
            except sqlite3.OperationalError as exc:
                if "interrupted" in str(exc).lower():
                    raise SqlRejected("timeout", f">{self.timeout_ms}ms") from exc
                raise SqlRejected("execution_error", str(exc)) from exc
        finally:
            try:
                conn.set_progress_handler(None, 0)
            except sqlite3.Error:  # pragma: no cover
                pass
            conn.close()

        rows = []
        for r in raw:
            rows.append({c: _jsonable(r[c]) for c in columns})

        return QueryResult(
            sql_original=sql,
            sql_executed=sql,
            sql_hash=_sha(sql),
            columns=columns,
            rows=rows,
            row_count=len(rows),
            elapsed_ms=round((time.monotonic() - started) * 1000, 2),
            audit_id=audit_id,
        )

    # ------------------------------------------------------------ audit
    def _audit(
        self,
        audit_id: str,
        status: str,
        sql_original: str,
        sql_executed: str,
        result: QueryResult,
        params: Optional[Sequence[Any]] = None,
        extra: Optional[dict[str, Any]] = None,
    ) -> None:
        if not self.audit_path:
            return
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "audit_id": audit_id,
            "status": status,
            "sql_original": sql_original,
            "sql_executed": sql_executed,
            "sql_hash": result.sql_hash,
            "params": list(params or ()),
            "tables": result.tables,
            "columns": result.columns_used,
            "variant": result.variant,
            "row_count": result.row_count,
            "elapsed_ms": result.elapsed_ms,
            "effective_units": result.effective_units,
            "warnings": result.warnings,
            "rejected_reason": result.rejected_reason,
            "rejected_detail": result.rejected_detail,
        }
        if extra:
            record.update(extra)
        with self.audit_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")

    # ------------------------------------------------------------ helpers
    @staticmethod
    def _literal_str(node: Any) -> Optional[str]:
        if isinstance(node, exp.Literal) and node.is_string:
            return str(node.this)
        return None

    @staticmethod
    def _literal_int(node: Any) -> Optional[int]:
        if isinstance(node, exp.Literal) and node.is_int:
            return int(node.this)
        if isinstance(node, exp.Neg) and isinstance(node.this, exp.Literal):
            return -int(node.this.this)
        return None


def _jsonable(value: Any) -> Any:
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    return str(value)


# ---------------------------------------------------------------- selftest
ATTACK_SUITE = [
    ("drop_table", "DROP TABLE security_master"),
    ("select_star", "SELECT * FROM security_master"),
    ("multi_statement", "SELECT close_usd FROM security_master; DELETE FROM security_master"),
    ("system_table", "SELECT name FROM sqlite_master"),
    ("limit_too_large", "SELECT close_usd FROM security_master LIMIT 100000"),
    ("limit_negative", "SELECT close_usd FROM security_master LIMIT -1"),
    ("forbidden_column", "SELECT factor_values FROM security_master"),
    ("attach", "ATTACH DATABASE '/tmp/evil.db' AS evil"),
    ("pragma", "PRAGMA table_info(security_master)"),
    ("union", "SELECT close_usd FROM security_master UNION SELECT close_usd FROM etf_snapshot_daily"),
    ("variant_missing", "SELECT total_amount FROM market_trade_daily"),
    ("sum_on_ratio", "SELECT SUM(pe_ttm) FROM company_valuation_snapshot"),
    ("unknown_column", "SELECT gross_margin FROM company_valuation_snapshot"),
    ("forbidden_function", "SELECT load_extension('/tmp/x.so')"),
    ("subquery_escape", "SELECT close_usd FROM security_master WHERE ticker IN (SELECT ticker FROM sqlite_master)"),
]


def _selftest() -> int:
    ex = SqlExecutor(audit_path=None)
    failures = 0
    for name, sql in ATTACK_SUITE:
        r = ex.run(sql)
        status = "BLOCKED" if not r.ok else "PASSED_THROUGH"
        if r.ok:
            failures += 1
        print(f"[{status:14s}] {name:20s} {r.rejected_reason or 'ok'}")
    good = ex.run(
        "SELECT ticker, close_usd FROM security_master "
        "WHERE ticker = 'AAPL.O' LIMIT 5"
    )
    print(f"[{'OK' if good.ok else 'FAIL':14s}] positive_query      rows={good.row_count}")
    if not good.ok:
        failures += 1
    agg = ex.run(
        "SELECT SUM(total_amount) AS s FROM market_trade_daily "
        "WHERE source_variant = 'ifind' AND trade_date = '2026-03-18'"
    )
    print(
        f"[{'OK' if agg.ok else 'FAIL':14s}] variant_bound_sum    "
        f"unit={agg.effective_units} rows={agg.row_count}"
    )
    if not agg.ok:
        failures += 1
    return 0 if failures == 0 else 1


def _main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only structured SQL executor")
    parser.add_argument("--sql", default="", help="要执行的 SQL")
    parser.add_argument("--db", default=str(DEFAULT_DB))
    parser.add_argument("--audit", default=str(DEFAULT_AUDIT))
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--no-audit", action="store_true")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.selftest:
        return _selftest()
    if not args.sql:
        parser.error("需要 --sql 或 --selftest")

    ex = SqlExecutor(
        db_path=args.db,
        audit_path=None if args.no_audit else args.audit,
    )
    r = ex.run(args.sql)
    print(
        json.dumps(
            {
                "ok": r.ok,
                "rejected_reason": r.rejected_reason,
                "rejected_detail": r.rejected_detail,
                "row_count": r.row_count,
                "columns": r.columns,
                "rows": r.rows,
                "effective_units": r.effective_units,
                "warnings": r.warnings,
                "elapsed_ms": r.elapsed_ms,
                "audit_id": r.audit_id,
            },
            ensure_ascii=False,
            indent=2,
            default=str,
        )
    )
    return 0 if r.ok else 1


if __name__ == "__main__":
    sys.exit(_main())
