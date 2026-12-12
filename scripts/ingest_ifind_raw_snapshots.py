"""
Ingest iFind excel files into independent structured store as raw snapshot rows.

Phase-1 rules implemented:
1) Only enabled datasets from config/ifind_registry_v1.json.
2) FDA + industry L2/L3 remain excluded by registry flag.
3) Keep raw rows (json) for auditability and future migration.
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from openpyxl import load_workbook

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag.quant_data_adapter import QuantDataAdapter, utc_now_iso


def parse_export_date(source_file: str, fallback_date: str) -> str:
    # Try YYYY-MM-DD first.
    m1 = re.search(r"(20\d{2})[-_]?(\d{2})[-_]?(\d{2})", source_file)
    if m1:
        year, month, day = m1.groups()
        return f"{year}-{month}-{day}"
    # Try YYMMDD in names like 260319.
    m2 = re.search(r"(?<!\d)(\d{2})(\d{2})(\d{2})(?!\d)", source_file)
    if m2:
        yy, mm, dd = m2.groups()
        return f"20{yy}-{mm}-{dd}"
    return fallback_date


def _norm_cell(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, str):
        return value.strip()
    return value


def extract_rows_as_json(file_path: Path) -> List[Dict[str, Any]]:
    wb = load_workbook(file_path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return []
    raw_header = [str(x).strip() if x is not None else f"col_{i+1}" for i, x in enumerate(rows[0])]
    header: List[str] = []
    key_count: Dict[str, int] = {}
    for i, key in enumerate(raw_header):
        base = key if key else f"col_{i+1}"
        count = key_count.get(base, 0) + 1
        key_count[base] = count
        final_key = base if count == 1 else f"{base}_{count}"
        header.append(final_key)
    data_rows: List[Dict[str, Any]] = []
    for ridx, row in enumerate(rows[1:], start=2):
        row_obj: Dict[str, Any] = {}
        non_empty = 0
        for i, val in enumerate(row):
            key = header[i] if i < len(header) else f"col_{i+1}"
            cell = _norm_cell(val)
            row_obj[key] = cell
            if cell not in (None, "", "--"):
                non_empty += 1
        if non_empty == 0:
            continue
        data_rows.append({"row_index": ridx, "row": row_obj, "sheet_name": ws.title})
    return data_rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest iFind raw snapshots into quant structured sqlite store.")
    parser.add_argument(
        "--source-dir",
        default="/Users/phoebewong/Downloads/ifind数据",
        help="Directory containing iFind xlsx files.",
    )
    parser.add_argument(
        "--fallback-export-date",
        default=datetime.utcnow().strftime("%Y-%m-%d"),
        help="Used only when filename does not contain a parseable date.",
    )
    parser.add_argument(
        "--db-path",
        default=None,
        help="Override sqlite path.",
    )
    parser.add_argument(
        "--truncate",
        action="store_true",
        help="Delete existing rows for each dataset before ingest.",
    )
    args = parser.parse_args()

    source_dir = Path(args.source_dir)
    if not source_dir.exists():
        raise SystemExit(f"Source dir does not exist: {source_dir}")

    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    datasets = adapter.active_ifind_datasets()
    now = utc_now_iso()

    inserted_count = 0
    scanned_count = 0

    with adapter.connect() as conn:
        cur = conn.cursor()
        for ds in datasets:
            dataset_name = ds["dataset_name"]
            source_file = ds["source_file"]
            file_path = source_dir / source_file
            scanned_count += 1
            if not file_path.exists():
                print(f"⚠️ missing file, skip: {source_file}")
                continue

            if args.truncate:
                cur.execute("DELETE FROM ifind_raw_snapshots WHERE dataset_name = ?", (dataset_name,))

            export_date = parse_export_date(source_file, args.fallback_export_date)
            rows = extract_rows_as_json(file_path)
            for payload in rows:
                cur.execute(
                    """
                    INSERT INTO ifind_raw_snapshots (
                        dataset_name, source_file, sheet_name, export_date,
                        row_index, row_json, ingested_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        dataset_name,
                        source_file,
                        payload["sheet_name"],
                        export_date,
                        payload["row_index"],
                        json.dumps(payload["row"], ensure_ascii=False),
                        now,
                    ),
                )
            inserted_count += len(rows)
            print(f"✅ {dataset_name}: rows={len(rows)} export_date={export_date}")
        conn.commit()

    print("\n=== ingest summary ===")
    print(f"datasets_scanned={scanned_count}")
    print(f"rows_inserted={inserted_count}")
    print(f"db_path={adapter.db_path}")


if __name__ == "__main__":
    main()
