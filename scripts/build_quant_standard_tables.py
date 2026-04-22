"""
Build standard fact tables + factor tables from ifind_raw_snapshots.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag.quant_data_adapter import QuantDataAdapter, utc_now_iso


def _to_float(v: Any) -> Optional[float]:
    if v is None:
        return None
    if isinstance(v, (int, float)):
        if isinstance(v, float) and math.isnan(v):
            return None
        return float(v)
    s = str(v).strip().replace(",", "")
    if s in {"", "--", "None", "nan"}:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _norm_date(value: Any) -> Optional[str]:
    if value is None:
        return None
    s = str(value).strip()
    if s == "" or "数据来源" in s:
        return None
    if re.fullmatch(r"\d{8}", s):
        return f"{s[0:4]}-{s[4:6]}-{s[6:8]}"
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return s
    return None


def _fetch_rows(conn, dataset: str) -> List[Tuple[str, Dict[str, Any]]]:
    cur = conn.cursor()
    cur.execute(
        """
        SELECT export_date, row_json
        FROM ifind_raw_snapshots
        WHERE dataset_name = ?
        ORDER BY export_date, row_index
        """,
        (dataset,),
    )
    out: List[Tuple[str, Dict[str, Any]]] = []
    for export_date, row_json in cur.fetchall():
        row = json.loads(row_json)
        out.append((export_date, row))
    return out


def _row_vals(row: Dict[str, Any]) -> List[Any]:
    return list(row.values())


def _truncate_targets(conn) -> None:
    cur = conn.cursor()
    tables = [
        "security_master",
        "company_valuation_snapshot",
        "market_trade_daily",
        "market_valuation_daily",
        "industry_valuation_l1",
        "industry_valuation_l4",
        "industry_trade_l4_daily",
        "etf_snapshot_daily",
        "solvency_factor_periodic",
        "market_regime_factor_daily",
        "industry_heat_factor_daily",
        "industry_relative_valuation_factor",
        "company_relative_valuation_factor",
        "etf_momentum_factor_daily",
        "quality_factor_periodic",
    ]
    for t in tables:
        cur.execute(f"DELETE FROM {t}")
    conn.commit()


def build_facts(conn) -> None:
    now = utc_now_iso()
    cur = conn.cursor()

    # security_master
    for export_date, row in _fetch_rows(conn, "security_master_raw"):
        ticker = str(row.get("股票代码", "")).strip()
        if not ticker or "数据来源" in ticker:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO security_master (
                snapshot_date, ticker, name, close_usd, market_cap_bil_usd, exchange_name,
                english_name, sic_industry, ifind_industry, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                ticker,
                row.get("股票名称"),
                _to_float(row.get("最新收盘价(美元)")),
                _to_float(row.get("总市值(亿美元)")),
                row.get("交易市场"),
                row.get("英文名称"),
                row.get("所属SIC特殊行业"),
                row.get("所属同花顺全球行业"),
                "security_master_raw",
                now,
            ),
        )

    # company_valuation_snapshot
    for export_date, row in _fetch_rows(conn, "company_valuation_snapshot_raw"):
        ticker = str(row.get("证券代码", "")).strip()
        if not ticker or "数据来源" in ticker:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO company_valuation_snapshot (
                snapshot_date, ticker, security_name, market_cap_usd, pe_ttm, pb_mrq,
                ps_ttm, ev_multiple, sector_name, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                ticker,
                row.get("证券简称"),
                _to_float(row.get("总市值(美元)")),
                _to_float(row.get("市盈率(TTM)")),
                _to_float(row.get("市净率(MRQ)")),
                _to_float(row.get("市销率(TTM)")),
                _to_float(row.get("企业倍数")),
                row.get("所属行业"),
                "company_valuation_snapshot_raw",
                now,
            ),
        )

    # market_trade_daily - exchange
    for export_date, row in _fetch_rows(conn, "market_trade_exchange_daily_raw"):
        vals = _row_vals(row)
        if len(vals) < 14:
            continue
        d = _norm_date(vals[0])
        if not d:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO market_trade_daily (
                trade_date, source_variant, total_volume, total_amount, nasdaq_volume,
                nasdaq_amount, nyse_volume, nyse_amount, amex_volume, amex_amount,
                source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                d,
                "exchange",
                _to_float(vals[1]),
                _to_float(vals[2]),
                _to_float(vals[3]),
                _to_float(vals[5]),
                _to_float(vals[7]),
                _to_float(vals[9]),
                _to_float(vals[11]),
                _to_float(vals[13]),
                "market_trade_exchange_daily_raw",
                now,
            ),
        )

    # market_trade_daily - ifind
    for export_date, row in _fetch_rows(conn, "market_trade_ifind_daily_raw"):
        vals = _row_vals(row)
        if len(vals) < 14:
            continue
        d = _norm_date(vals[0])
        if not d:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO market_trade_daily (
                trade_date, source_variant, total_volume, total_amount, nasdaq_volume,
                nasdaq_amount, nyse_volume, nyse_amount, amex_volume, amex_amount,
                source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                d,
                "ifind",
                _to_float(vals[1]),
                _to_float(vals[2]),
                _to_float(vals[3]),
                _to_float(vals[5]),
                _to_float(vals[7]),
                _to_float(vals[9]),
                _to_float(vals[11]),
                _to_float(vals[13]),
                "market_trade_ifind_daily_raw",
                now,
            ),
        )

    # market valuation
    for export_date, row in _fetch_rows(conn, "market_valuation_daily_raw"):
        vals = _row_vals(row)
        if len(vals) < 10:
            continue
        d = _norm_date(vals[0])
        if not d:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO market_valuation_daily (
                trade_date, spx_pe_ttm, spx_pb_mrq, spx_dividend_yield,
                ndx_pe_ttm, ndx_pb_mrq, ndx_dividend_yield,
                djia_pe_ttm, djia_pb_mrq, djia_dividend_yield,
                source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                d,
                _to_float(vals[1]),
                _to_float(vals[2]),
                _to_float(vals[3]),
                _to_float(vals[4]),
                _to_float(vals[5]),
                _to_float(vals[6]),
                _to_float(vals[7]),
                _to_float(vals[8]),
                _to_float(vals[9]),
                "market_valuation_daily_raw",
                now,
            ),
        )

    # industry valuation l1
    for export_date, row in _fetch_rows(conn, "industry_valuation_l1_raw"):
        industry = str(row.get("行业", "")).strip()
        if not industry or "数据来源" in industry:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO industry_valuation_l1 (
                snapshot_date, industry_name, listed_company_count, listed_stock_count,
                market_cap_bil_usd, pe_ttm, pb, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                industry,
                _to_float(row.get("上市公司数量")),
                _to_float(row.get("上市股票数量")),
                _to_float(row.get("总市值(亿美元)")),
                _to_float(row.get("市盈率(ttm)")),
                _to_float(row.get("市净率")),
                "industry_valuation_l1_raw",
                now,
            ),
        )

    # industry valuation l4
    for export_date, row in _fetch_rows(conn, "industry_valuation_l4_raw"):
        industry = str(row.get("行业", "")).strip()
        if not industry or "数据来源" in industry:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO industry_valuation_l4 (
                snapshot_date, industry_name, listed_company_count, listed_stock_count,
                market_cap_bil_usd, pe_ttm, pb, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                industry,
                _to_float(row.get("上市公司数量")),
                _to_float(row.get("上市股票数量")),
                _to_float(row.get("总市值(亿美元)")),
                _to_float(row.get("市盈率(ttm)")),
                _to_float(row.get("市净率")),
                "industry_valuation_l4_raw",
                now,
            ),
        )

    # industry trade l4
    for export_date, row in _fetch_rows(conn, "industry_trade_l4_daily_raw"):
        code = str(row.get("行业代码", "")).strip()
        industry = str(row.get("行业", "")).strip()
        if not code or not industry or "数据来源" in industry:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO industry_trade_l4_daily (
                snapshot_date, industry_code, industry_name, volume_100m_shares,
                volume_pct, amount_100m_usd, amount_pct, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                code,
                industry,
                _to_float(row.get("成交量(亿股)")),
                _to_float(row.get("成交量占比(%)")),
                _to_float(row.get("成交金额(亿美元)")),
                _to_float(row.get("成交金额占比(%)")),
                "industry_trade_l4_daily_raw",
                now,
            ),
        )

    # etf
    for export_date, row in _fetch_rows(conn, "etf_snapshot_daily_raw"):
        ticker = str(row.get("证券代码", "")).strip()
        if not ticker or "数据来源" in ticker:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO etf_snapshot_daily (
                snapshot_date, ticker, etf_name, close_usd, volume_shares,
                change_5d_pct, change_10d_pct, avg_return_pct, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                ticker,
                row.get("证券简称"),
                _to_float(row.get("收盘价(美元)")),
                _to_float(row.get("成交量(股)")),
                _to_float(row.get("5日涨跌幅(%)")),
                _to_float(row.get("10日涨跌幅(%)")),
                _to_float(row.get("平均收益率(%)")),
                "etf_snapshot_daily_raw",
                now,
            ),
        )

    # solvency
    for export_date, row in _fetch_rows(conn, "solvency_factor_periodic_raw"):
        vals = _row_vals(row)
        if len(vals) < 12:
            continue
        ticker = str(vals[0] or "").strip()
        if not ticker or "数据来源" in ticker:
            continue
        cur.execute(
            """
            INSERT OR REPLACE INTO solvency_factor_periodic (
                snapshot_date, ticker, security_name, current_ratio, quick_ratio,
                equity_ratio, opcf_to_debt, source_dataset, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                export_date,
                ticker,
                vals[1],
                _to_float(vals[2]),
                _to_float(vals[5]),
                _to_float(vals[8]),
                _to_float(vals[11]),
                "solvency_factor_periodic_raw",
                now,
            ),
        )
    conn.commit()


def _safe_zscores(values: List[float]) -> List[float]:
    if not values:
        return []
    if len(values) == 1:
        return [0.0]
    mean = statistics.mean(values)
    stdev = statistics.pstdev(values)
    if stdev == 0:
        return [0.0 for _ in values]
    return [(v - mean) / stdev for v in values]


def build_factors(conn) -> None:
    now = utc_now_iso()
    cur = conn.cursor()

    # market regime from market valuation + exchange trade
    cur.execute(
        """
        SELECT v.trade_date, v.spx_pe_ttm, v.ndx_pe_ttm, t.total_amount
        FROM market_valuation_daily v
        LEFT JOIN market_trade_daily t
          ON v.trade_date = t.trade_date AND t.source_variant = 'exchange'
        ORDER BY v.trade_date
        """
    )
    rows = cur.fetchall()
    pe_series = [_to_float(r[1]) for r in rows if _to_float(r[1]) is not None]
    amt_series = [_to_float(r[3]) for r in rows if _to_float(r[3]) is not None]
    pe_med = statistics.median(pe_series) if pe_series else 0.0
    amt_med = statistics.median(amt_series) if amt_series else 0.0
    for trade_date, spx_pe, ndx_pe, total_amount in rows:
        spx = _to_float(spx_pe) or 0.0
        ndx = _to_float(ndx_pe) or 0.0
        amt = _to_float(total_amount) or 0.0
        valuation_pressure = ((spx - pe_med) / pe_med) if pe_med else 0.0
        liquidity_pressure = ((amt - amt_med) / amt_med) if amt_med else 0.0
        regime_score = 0.6 * (-valuation_pressure) + 0.4 * liquidity_pressure
        cur.execute(
            """
            INSERT OR REPLACE INTO market_regime_factor_daily (
                trade_date, regime_score, valuation_pressure, liquidity_pressure,
                source_tag, created_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (trade_date, regime_score, valuation_pressure, liquidity_pressure, "factor_v1", now),
        )

    # industry heat from amount pct
    cur.execute(
        """
        SELECT snapshot_date, industry_code, industry_name, amount_pct
        FROM industry_trade_l4_daily
        """
    )
    grouped: Dict[str, List[Tuple[str, str, float]]] = defaultdict(list)
    for d, code, name, pct in cur.fetchall():
        fpct = _to_float(pct)
        if fpct is None:
            continue
        grouped[d].append((code, name, fpct))
    for d, arr in grouped.items():
        values = [x[2] for x in arr]
        z = _safe_zscores(values)
        for (code, name, pct), zscore in zip(arr, z):
            heat = 0.7 * zscore + 0.3 * (pct / 100.0)
            cur.execute(
                """
                INSERT OR REPLACE INTO industry_heat_factor_daily (
                    snapshot_date, industry_code, industry_name, heat_score,
                    amount_pct, source_tag, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (d, code, name, heat, pct, "factor_v1", now),
            )

    # industry relative valuation factors (L1 and L4 independently)
    for table_name, level in [("industry_valuation_l1", "l1"), ("industry_valuation_l4", "l4")]:
        cur.execute(
            f"""
            SELECT snapshot_date, industry_name, pe_ttm, pb
            FROM {table_name}
            """
        )
        tmp: Dict[str, List[Tuple[str, float, float]]] = defaultdict(list)
        for d, name, pe, pb in cur.fetchall():
            fpe = _to_float(pe)
            fpb = _to_float(pb)
            if fpe is None and fpb is None:
                continue
            tmp[d].append((name, fpe if fpe is not None else 0.0, fpb if fpb is not None else 0.0))
        for d, arr in tmp.items():
            pe_vals = [x[1] for x in arr]
            pb_vals = [x[2] for x in arr]
            pe_z = _safe_zscores(pe_vals)
            pb_z = _safe_zscores(pb_vals)
            for (name, pe, pb), z1, z2 in zip(arr, pe_z, pb_z):
                cur.execute(
                    """
                    INSERT OR REPLACE INTO industry_relative_valuation_factor (
                        snapshot_date, industry_name, level_tag, pe_ttm, pb,
                        pe_zscore, pb_zscore, source_tag, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (d, name, level, pe, pb, z1, z2, "factor_v1", now),
                )

    # company relative valuation factor by sector
    cur.execute(
        """
        SELECT snapshot_date, ticker, sector_name, pe_ttm, pb_mrq
        FROM company_valuation_snapshot
        WHERE pe_ttm IS NOT NULL
        """
    )
    sector_bucket: Dict[Tuple[str, str], List[float]] = defaultdict(list)
    row_cache: List[Tuple[str, str, str, float, float]] = []
    for d, ticker, sector, pe, pb in cur.fetchall():
        fpe = _to_float(pe)
        fpb = _to_float(pb)
        if fpe is None:
            continue
        s = str(sector or "UNKNOWN")
        sector_bucket[(d, s)].append(fpe)
        row_cache.append((d, ticker, s, fpe, fpb if fpb is not None else 0.0))
    med_map = {k: statistics.median(v) for k, v in sector_bucket.items() if v}
    for d, ticker, sector, pe, pb in row_cache:
        med = med_map.get((d, sector), pe)
        rel = (pe / med) if med else 1.0
        cur.execute(
            """
            INSERT OR REPLACE INTO company_relative_valuation_factor (
                snapshot_date, ticker, sector_name, pe_ttm, pb_mrq,
                pe_sector_median, pe_relative, source_tag, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (d, ticker, sector, pe, pb, med, rel, "factor_v1", now),
        )

    # etf momentum factor
    cur.execute(
        """
        SELECT snapshot_date, ticker, change_5d_pct, change_10d_pct, volume_shares
        FROM etf_snapshot_daily
        """
    )
    for d, ticker, c5, c10, vol in cur.fetchall():
        f5 = _to_float(c5) or 0.0
        f10 = _to_float(c10) or 0.0
        v = _to_float(vol) or 0.0
        momentum = 0.6 * f5 + 0.4 * f10
        liquidity = math.log10(max(v, 1.0))
        cur.execute(
            """
            INSERT OR REPLACE INTO etf_momentum_factor_daily (
                snapshot_date, ticker, momentum_score, liquidity_score,
                source_tag, created_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (d, ticker, momentum, liquidity, "factor_v1", now),
        )

    # quality factor
    cur.execute(
        """
        SELECT snapshot_date, ticker, current_ratio, quick_ratio, equity_ratio, opcf_to_debt
        FROM solvency_factor_periodic
        """
    )
    for d, ticker, cr, qr, er, oc in cur.fetchall():
        vals = [x for x in [_to_float(cr), _to_float(qr), _to_float(er), _to_float(oc)] if x is not None]
        if not vals:
            continue
        score = statistics.mean(vals)
        cur.execute(
            """
            INSERT OR REPLACE INTO quality_factor_periodic (
                snapshot_date, ticker, quality_score, source_tag, created_at
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (d, ticker, score, "factor_v1", now),
        )

    conn.commit()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build quant standard fact/factor tables.")
    parser.add_argument("--db-path", default=None, help="Override sqlite path.")
    parser.add_argument("--truncate-targets", action="store_true", help="Truncate target tables first.")
    args = parser.parse_args()

    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    with adapter.connect() as conn:
        if args.truncate_targets:
            _truncate_targets(conn)
        build_facts(conn)
        build_factors(conn)

        cur = conn.cursor()
        checks = [
            "security_master",
            "company_valuation_snapshot",
            "market_trade_daily",
            "market_valuation_daily",
            "industry_trade_l4_daily",
            "market_regime_factor_daily",
            "industry_heat_factor_daily",
            "etf_momentum_factor_daily",
            "quality_factor_periodic",
        ]
        print("✅ built standard fact/factor tables")
        for t in checks:
            cur.execute(f"SELECT COUNT(1) FROM {t}")
            print(f"   {t}: {cur.fetchone()[0]}")


if __name__ == "__main__":
    main()
