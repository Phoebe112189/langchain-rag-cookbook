"""QueryPlan → SQL 模板层（P0-4）

把"问题"收敛成一个中间表示，再由模板生成 SQL；不直接让模型拼字符串。
好处有三：

1. 可审计：日志里既有 plan（结构）也有 sql（文本），两者可对账。
2. 可替换：P0 用模板填 plan，P1 让 LLM 填 plan，下游校验与执行完全复用。
3. 可门禁：plan 先过 `StructuredCatalog.validate_plan`，再交 `SqlExecutor`
   做 AST 与单位校验，两层各管一段。

六种形态（shape 只作文档用途，真正决定 SQL 的是字段）：

    latest     取时间列最大值那一行
    series     时间区间内的序列
    rank       按某列排序取前 N
    lookup     按主键/外键等值取行
    aggregate  group by + 聚合
    count      计数

用法：
    from rag.structured_query import QueryPlan, run_plan
    plan = QueryPlan(table="industry_heat_factor_daily",
                     select=["industry_name", "heat_score"],
                     filters={"snapshot_date": "2026-03-18"},
                     order=[("heat_score", "desc")], limit=5, shape="rank")
    run_plan(plan).rows
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable, Optional, Sequence

from rag.sql_executor import QueryResult, SqlExecutor
from rag.structured_catalog import StructuredCatalog

ALLOWED_SHAPES = ("latest", "series", "rank", "lookup", "aggregate", "count")
ALLOWED_DIRECTIONS = ("asc", "desc")
SQL_OPS = {"eq": "=", "ne": "<>", "gt": ">", "gte": ">=", "lt": "<", "lte": "<="}
ALLOWED_OPS = set(SQL_OPS) | {"in"}


class PlanError(ValueError):
    def __init__(self, errors: Sequence[str]) -> None:
        super().__init__("; ".join(errors))
        self.errors = list(errors)


@dataclass
class QueryPlan:
    table: str
    select: list[str] = field(default_factory=list)
    aggregate: Optional[dict[str, str]] = None  # {func, column, alias}
    group_by: list[str] = field(default_factory=list)
    filters: dict[str, Any] = field(default_factory=dict)
    predicates: list[dict[str, Any]] = field(default_factory=list)
    time_range: Optional[tuple[str, str]] = None  # (start, end) on the table's time column
    order: list[tuple[str, str]] = field(default_factory=list)
    limit: int = 200
    variant: Optional[str] = None
    shape: str = "lookup"

    # ------------------------------------------------------------ rendering
    def to_sql(self, catalog: StructuredCatalog) -> tuple[str, list[Any]]:
        spec = catalog.tables.get(self.table)
        if spec is None:
            raise PlanError([f"unknown_table: {self.table}"])

        params: list[Any] = []
        projections: list[str] = list(self.select)

        if self.aggregate:
            func = self.aggregate["func"].lower()
            column = self.aggregate["column"]
            alias = self.aggregate.get("alias", f"{func}_{column}")
            projections.append(f"{func.upper()}({column}) AS {alias}")
        if not projections:
            raise PlanError(["empty_projection"])

        where: list[str] = []
        for key in sorted(self.filters):
            value = self.filters[key]
            if isinstance(value, (dict, list, tuple)):
                raise PlanError([f"invalid_filter_value: {key} 只接受标量，比较请用 predicates"])
            if value is None:
                where.append(f"{key} IS NULL")
            else:
                where.append(f"{key} = ?")
                params.append(value)

        for pred in self.predicates:
            column = pred.get("column", "")
            op = str(pred.get("op", "")).lower()
            value = pred.get("value")
            if op not in ALLOWED_OPS:
                raise PlanError([f"invalid_predicate_op: {op}"])
            if op == "in":
                values = list(value or [])
                if not values:
                    raise PlanError([f"empty_in_predicate: {column}"])
                marks = ", ".join("?" for _ in values)
                where.append(f"{column} IN ({marks})")
                params.extend(values)
            elif value is None and op in ("eq", "ne"):
                where.append(f"{column} IS{' NOT' if op == 'ne' else ''} NULL")
            else:
                where.append(f"{column} {SQL_OPS[op]} ?")
                params.append(value)

        if self.time_range:
            if not spec.time_column:
                raise PlanError([f"missing_time_column: {self.table}"])
            start, end = self.time_range
            where.append(f"{spec.time_column} >= ?")
            where.append(f"{spec.time_column} <= ?")
            params.extend([start, end])

        if self.variant:
            # 口径值来自封闭枚举，可以内联；其余一律走占位符
            escaped = self.variant.replace("'", "''")
            where.append(f"source_variant = '{escaped}'")

        sql = f"SELECT {', '.join(projections)} FROM {self.table}"
        if where:
            sql += " WHERE " + " AND ".join(where)
        if self.group_by:
            sql += " GROUP BY " + ", ".join(self.group_by)
        if self.order:
            terms = []
            for column, direction in self.order:
                if direction.lower() not in ALLOWED_DIRECTIONS:
                    raise PlanError([f"invalid_order_direction: {direction}"])
                terms.append(f"{column} {direction.upper()}")
            sql += " ORDER BY " + ", ".join(terms)
        sql += f" LIMIT {int(self.limit)}"
        return sql, params

    # ------------------------------------------------------------ validation
    def to_validation_dict(self) -> dict[str, Any]:
        metrics = list(self.select)
        metrics.extend(str(p.get("column", "")) for p in self.predicates if p.get("column"))
        if self.aggregate and str(self.aggregate.get("column", "")) not in ("", "1", "*"):
            metrics.append(str(self.aggregate["column"]))
        if self.aggregate:
            column = str(self.aggregate["column"])
            if not column.isdigit():  # COUNT(1) 这类字面量不是列
                metrics.append(column)
        return {
            "table": self.table,
            "metrics": metrics,
            "filters": dict(self.filters),
            "predicates": [dict(p) for p in self.predicates],
            "group_by": list(self.group_by),
            "aggregate": self.aggregate,
            "order": list(self.order),
            "limit": self.limit,
            "variant": self.variant,
            "time_range": self.time_range,
        }


def validate(plan: QueryPlan, catalog: StructuredCatalog) -> None:
    errors = catalog.validate_plan(plan.to_validation_dict())
    if plan.shape not in ALLOWED_SHAPES:
        errors.append(f"invalid_shape: {plan.shape}")
    if plan.aggregate and plan.aggregate.get("func", "").lower() not in (
        "sum",
        "avg",
        "min",
        "max",
        "count",
    ):
        errors.append(f"invalid_aggregate: {plan.aggregate.get('func')}")

    # 聚合查询里塞了维度列却没给 group_by：SQL 会把任意一行的维度值带出来，
    # 出现"21 条 + 半导体产品"这种误导性结果。语义只有两种，二选一：
    #   要分组 → 给 group_by；只要总数 → 把维度列从 select 里拿掉。
    # 这里直接判错让它重试，不做自动改写（自动补 group_by 会把"总数"悄悄变成"分组"）。
    if plan.aggregate:
        stray = [c for c in plan.select if "(" not in c]
        if stray and not plan.group_by:
            errors.append(
                "dimension_without_group_by: "
                f"select={stray} 与聚合同时出现但没有 group_by，"
                "要么给 group_by，要么只留聚合列"
            )

    if errors:
        raise PlanError(errors)


def run_plan(
    plan: QueryPlan,
    executor: Optional[SqlExecutor] = None,
    catalog: Optional[StructuredCatalog] = None,
) -> QueryResult:
    ex = executor or SqlExecutor()
    cat = catalog or ex.catalog
    validate(plan, cat)
    sql, params = plan.to_sql(cat)
    result = ex.run(sql, params=params)
    result.sql_original = sql
    return result


def scalar(plan: QueryPlan, executor: Optional[SqlExecutor] = None) -> Any:
    """取第一行第一列；没有行返回 None。"""
    result = run_plan(plan, executor)
    if not result.ok or not result.rows:
        return None
    return next(iter(result.rows[0].values()))


# ---------------------------------------------------------------- 便捷构造
def latest_value(table: str, column: str, alias: str = "latest") -> QueryPlan:
    return QueryPlan(
        table=table,
        aggregate={"func": "max", "column": column, "alias": alias},
        limit=1,
        shape="latest",
    )


def rows_by(
    table: str,
    select: Iterable[str],
    filters: dict[str, Any],
    order: Optional[list[tuple[str, str]]] = None,
    limit: int = 200,
) -> QueryPlan:
    return QueryPlan(
        table=table,
        select=list(select),
        filters=dict(filters),
        order=list(order or []),
        limit=limit,
        shape="rank" if order else "lookup",
    )


def grouped_count(
    table: str,
    group_by: Iterable[str],
    filters: dict[str, Any],
    alias: str = "n",
) -> QueryPlan:
    return QueryPlan(
        table=table,
        select=list(group_by),
        aggregate={"func": "count", "column": "1", "alias": alias},
        group_by=list(group_by),
        filters=dict(filters),
        shape="aggregate",
    )


def series(
    table: str,
    select: Iterable[str],
    start: str,
    end: str,
    order: Optional[list[tuple[str, str]]] = None,
    limit: int = 200,
    variant: Optional[str] = None,
) -> QueryPlan:
    return QueryPlan(
        table=table,
        select=list(select),
        time_range=(start, end),
        order=list(order or []),
        limit=limit,
        variant=variant,
        shape="series",
    )
