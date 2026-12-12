-- [index] idx_ifind_raw_dataset_date on ifind_raw_snapshots
CREATE INDEX idx_ifind_raw_dataset_date
            ON ifind_raw_snapshots(dataset_name, export_date);

-- [index] idx_visual_signal_bundle on visual_signal_summary
CREATE INDEX idx_visual_signal_bundle
            ON visual_signal_summary(snapshot_bundle_id, profile_id);

-- [index] idx_visual_snapshot_bundle on visual_snapshot_registry
CREATE INDEX idx_visual_snapshot_bundle
            ON visual_snapshot_registry(snapshot_bundle_id);

-- [table] company_relative_valuation_factor on company_relative_valuation_factor
CREATE TABLE company_relative_valuation_factor (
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

-- [table] company_valuation_snapshot on company_valuation_snapshot
CREATE TABLE company_valuation_snapshot (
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

-- [table] etf_momentum_factor_daily on etf_momentum_factor_daily
CREATE TABLE etf_momentum_factor_daily (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                momentum_score REAL,
                liquidity_score REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );

-- [table] etf_snapshot_daily on etf_snapshot_daily
CREATE TABLE etf_snapshot_daily (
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

-- [table] ifind_raw_snapshots on ifind_raw_snapshots
CREATE TABLE ifind_raw_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_name TEXT NOT NULL,
                source_file TEXT NOT NULL,
                sheet_name TEXT NOT NULL,
                export_date TEXT NOT NULL,
                row_index INTEGER NOT NULL,
                row_json TEXT NOT NULL,
                ingested_at TEXT NOT NULL
            );

-- [table] industry_heat_factor_daily on industry_heat_factor_daily
CREATE TABLE industry_heat_factor_daily (
                snapshot_date TEXT NOT NULL,
                industry_code TEXT NOT NULL,
                industry_name TEXT NOT NULL,
                heat_score REAL,
                amount_pct REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, industry_code)
            );

-- [table] industry_relative_valuation_factor on industry_relative_valuation_factor
CREATE TABLE industry_relative_valuation_factor (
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

-- [table] industry_trade_l4_daily on industry_trade_l4_daily
CREATE TABLE industry_trade_l4_daily (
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

-- [table] industry_valuation_l1 on industry_valuation_l1
CREATE TABLE industry_valuation_l1 (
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

-- [table] industry_valuation_l4 on industry_valuation_l4
CREATE TABLE industry_valuation_l4 (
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

-- [table] market_regime_factor_daily on market_regime_factor_daily
CREATE TABLE market_regime_factor_daily (
                trade_date TEXT PRIMARY KEY,
                regime_score REAL,
                valuation_pressure REAL,
                liquidity_pressure REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

-- [table] market_trade_daily on market_trade_daily
CREATE TABLE market_trade_daily (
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

-- [table] market_valuation_daily on market_valuation_daily
CREATE TABLE market_valuation_daily (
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

-- [table] quality_factor_periodic on quality_factor_periodic
CREATE TABLE quality_factor_periodic (
                snapshot_date TEXT NOT NULL,
                ticker TEXT NOT NULL,
                quality_score REAL,
                source_tag TEXT NOT NULL,
                created_at TEXT NOT NULL,
                PRIMARY KEY (snapshot_date, ticker)
            );

-- [table] security_master on security_master
CREATE TABLE security_master (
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

-- [table] solvency_factor_periodic on solvency_factor_periodic
CREATE TABLE solvency_factor_periodic (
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

-- [table] sqlite_sequence on sqlite_sequence
CREATE TABLE sqlite_sequence(name,seq);

-- [table] visual_signal_summary on visual_signal_summary
CREATE TABLE visual_signal_summary (
                signal_id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_bundle_id TEXT NOT NULL,
                profile_id TEXT NOT NULL,
                signal_key TEXT NOT NULL,
                signal_value REAL,
                signal_label TEXT,
                details_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

-- [table] visual_snapshot_bundle on visual_snapshot_bundle
CREATE TABLE visual_snapshot_bundle (
                snapshot_bundle_id TEXT PRIMARY KEY,
                captured_at TEXT NOT NULL,
                expected_profile_count INTEGER NOT NULL,
                actual_profile_count INTEGER NOT NULL,
                bundle_status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

-- [table] visual_snapshot_registry on visual_snapshot_registry
CREATE TABLE visual_snapshot_registry (
                snapshot_id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_bundle_id TEXT NOT NULL,
                profile_id TEXT NOT NULL,
                captured_at TEXT NOT NULL,
                image_path TEXT NOT NULL,
                parse_status TEXT NOT NULL,
                parse_version TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
