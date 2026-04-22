"""
Initialize independent quant structured store (phase-1 bootstrap).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.quant_data_adapter import QuantDataAdapter


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize quant structured store schema.")
    parser.add_argument(
        "--db-path",
        default=None,
        help="Override sqlite path (default: QUANT_STRUCTURED_DB_PATH or artifacts/quant/quant_structured.db)",
    )
    args = parser.parse_args()

    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    contract = adapter.migration_contract()

    print("✅ Quant structured store initialized")
    print(f"   db_path: {adapter.db_path}")
    print(f"   backend: {contract.backend}")
    print(f"   adapter_version: {contract.adapter_version}")


if __name__ == "__main__":
    main()

