"""
Quant structured-store adapter (phase-1 bootstrap).

Responsibilities:
1) Keep non-graph structured data independent from financial-kb.
2) Provide a stable migration-friendly interface for upstream agents.
3) Store visual snapshot observations as overlay-only signals.
"""

from __future__ import annotations

import json
import os
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = ROOT_DIR / "artifacts" / "quant" / "quant_structured.db"
IFIND_REGISTRY_PATH = ROOT_DIR / "config" / "ifind_registry_v1.json"
FINVIZ_PROFILE_PATH = ROOT_DIR / "config" / "finviz_visual_profiles_v1.json"


def utc_now_iso() -> str:
    return datetime.now(tz=timezone.utc).isoformat()


@dataclass(frozen=True)
class MigrationContract:
    """
    Stable return contract for future backend migration.

    backend:
      - sqlite_local (phase-1 default)
      - postgres_structured (future)
      - unified_retrieval_bridge (future)
    """

    backend: str
    adapter_version: str


class QuantDataAdapter:
    def __init__(self, db_path: Optional[str] = None) -> None:
        env_db = os.getenv("QUANT_STRUCTURED_DB_PATH", "").strip()
        final_path = db_path or env_db or str(DEFAULT_DB_PATH)
        self.db_path = Path(final_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def ensure_schema(self) -> None:
        ddl = [
            """
            CREATE TABLE IF NOT EXISTS visual_snapshot_bundle (
                snapshot_bundle_id TEXT PRIMARY KEY,
                captured_at TEXT NOT NULL,
                expected_profile_count INTEGER NOT NULL,
                actual_profile_count INTEGER NOT NULL,
                bundle_status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS ifind_raw_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_name TEXT NOT NULL,
                source_file TEXT NOT NULL,
                sheet_name TEXT NOT NULL,
                export_date TEXT NOT NULL,
                row_index INTEGER NOT NULL,
                row_json TEXT NOT NULL,
                ingested_at TEXT NOT NULL
            );
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_ifind_raw_dataset_date
            ON ifind_raw_snapshots(dataset_name, export_date);
            """,
            """
            CREATE TABLE IF NOT EXISTS visual_snapshot_registry (
                snapshot_id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_bundle_id TEXT NOT NULL,
                profile_id TEXT NOT NULL,
                captured_at TEXT NOT NULL,
                image_path TEXT NOT NULL,
                parse_status TEXT NOT NULL,
                parse_version TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_visual_snapshot_bundle
            ON visual_snapshot_registry(snapshot_bundle_id);
            """,
            """
            CREATE TABLE IF NOT EXISTS visual_signal_summary (
                signal_id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_bundle_id TEXT NOT NULL,
                profile_id TEXT NOT NULL,
                signal_key TEXT NOT NULL,
                signal_value REAL,
                signal_label TEXT,
                details_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_visual_signal_bundle
            ON visual_signal_summary(snapshot_bundle_id, profile_id);
            """,
            """
            CREATE TABLE IF NOT EXISTS security_master (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                name TEXT,
                close_usd REAL,
                market_cap_bil_usd REAL,
                exchange_name TEXT,
                english_name TEXT,
                sic_industry TEXT,
                ifind_industry TEXT,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS company_valuation_snapshot (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                security_name TEXT,
                market_cap_usd REAL,
                pe_ttm REAL,
                pb_mrq REAL,
                ps_ttm REAL,
                ev_multiple REAL,
                sector_name TEXT,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS market_trade_daily (
                trade_date TEXT NOT NULL,
                source_variant TEXT NOT NULL,
                total_volume REAL,
                total_amount REAL,
                nasdaq_volume REAL,
                nasdaq_amount REAL,
                nyse_volume REAL,
                nyse_amount REAL,
                amex_volume REAL,
                amex_amount REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (trade_date, source_variant)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS market_valuation_daily (
                trade_date TEXT PRIMARY KEY,
                spx_pe_ttm REAL,
                spx_pb_mrq REAL,
                spx_dividend_yield REAL,
                ndx_pe_ttm REAL,
                ndx_pb_mrq REAL,
                ndx_dividend_yield REAL,
                djia_pe_ttm REAL,
                djia_pb_mrq REAL,
                djia_dividend_yield REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS industry_valuation_l1 (
                snapshot_date TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                listed_company_count REAL,
                listed_stock_count REAL,
                market_cap_bil_usd REAL,
                pe_ttm REAL,
                pb REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_name)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS industry_valuation_l4 (
                snapshot_date TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                listed_company_count REAL,
                listed_stock_count REAL,
                market_cap_bil_usd REAL,
                pe_ttm REAL,
                pb REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_name)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS industry_trade_l4_daily (
                snapshot_date TEXT NOT NULL,
                industry_code TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                volume_100m_shares REAL,
                volume_pct REAL,
                amount_100m_usd REAL,
                amount_pct REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_code)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS etf_snapshot_daily (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                etf_name TEXT,
                close_usd REAL,
                volume_shares REAL,
                change_5d_pct REAL,
                change_10d_pct REAL,
                avg_return_pct REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS solvency_factor_periodic (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                security_name TEXT,
                current_ratio REAL,
                quick_ratio REAL,
                equity_ratio REAL,
                opcf_to_debt REAL,
                source_dataset TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS market_regime_factor_daily (
                trade_date TEXT PRIMARY KEY,
                regime_score REAL,
                valuation_pressure REAL,
                liquidity_pressure REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS industry_heat_factor_daily (
                snapshot_date TEXT NOT NULL,
                industry_code TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                heat_score REAL,
                amount_pct REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_code)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS industry_relative_valuation_factor (
                snapshot_date TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                level_tag TEXT NOT NULL,
                pe_ttm REAL,
                pb REAL,
                pe_zscore REAL,
                pb_zscore REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_name, level_tag)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS company_relative_valuation_factor (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                sector_name TEXT,
                pe_ttm REAL,
                pb_mrq REAL,
                pe_sector_median REAL,
                pe_relative REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS etf_momentum_factor_daily (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                momentum_score REAL,
                liquidity_score REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
            """
            CREATE TABLE IF NOT EXISTS quality_factor_periodic (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                quality_score REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );
            """,
        ]
        with self.connect() as conn:
            cur = conn.cursor()
            for statement in ddl:
                cur.execute(statement)
            conn.commit()

    def migration_contract(self) -> MigrationContract:
        return MigrationContract(backend="sqlite_local", adapter_version="quant-v1")

    def load_ifind_registry(self) -> Dict[str, Any]:
        with IFIND_REGISTRY_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)

    def load_finviz_profiles(self) -> Dict[str, Any]:
        with FINVIZ_PROFILE_PATH.open("r", encoding="utf-8") as f:
            return json.load(f)

    def active_ifind_datasets(self) -> List[Dict[str, Any]]:
        registry = self.load_ifind_registry()
        datasets = registry.get("datasets", [])
        return [d for d in datasets if d.get("enabled", False)]

    def upsert_visual_snapshot(
        self,
        *,
        snapshot_bundle_id: str,
        profile_id: str,
        captured_at: str,
        image_path: str,
        parse_status: str,
        parse_version: str = "v1",
        signals: Optional[Iterable[Dict[str, Any]]] = None,
    ) -> None:
        signal_rows = list(signals or [])
        now = utc_now_iso()
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO visual_snapshot_registry (
                    snapshot_bundle_id, profile_id, captured_at, image_path,
                    parse_status, parse_version, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    snapshot_bundle_id,
                    profile_id,
                    captured_at,
                    image_path,
                    parse_status,
                    parse_version,
                    now,
                ),
            )
            for row in signal_rows:
                cur.execute(
                    """
                    INSERT INTO visual_signal_summary (
                        snapshot_bundle_id, profile_id, signal_key, signal_value,
                        signal_label, details_json, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        snapshot_bundle_id,
                        profile_id,
                        str(row.get("signal_key", "")).strip(),
                        row.get("signal_value"),
                        row.get("signal_label"),
                        json.dumps(row.get("details", {}), ensure_ascii=False),
                        now,
                    ),
                )
            conn.commit()

    def upsert_snapshot_bundle_status(
        self,
        *,
        snapshot_bundle_id: str,
        captured_at: str,
        expected_profile_count: int,
        actual_profile_count: int,
        bundle_status: str,
    ) -> None:
        now = utc_now_iso()
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO visual_snapshot_bundle (
                    snapshot_bundle_id, captured_at, expected_profile_count,
                    actual_profile_count, bundle_status, created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(snapshot_bundle_id) DO UPDATE SET
                    captured_at = excluded.captured_at,
                    expected_profile_count = excluded.expected_profile_count,
                    actual_profile_count = excluded.actual_profile_count,
                    bundle_status = excluded.bundle_status,
                    updated_at = excluded.updated_at
                """,
                (
                    snapshot_bundle_id,
                    captured_at,
                    expected_profile_count,
                    actual_profile_count,
                    bundle_status,
                    now,
                    now,
                ),
            )
            conn.commit()
