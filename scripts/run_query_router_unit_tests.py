#!/usr/bin/env python3
"""
Run Query Router unit tests without pytest.
"""
from __future__ import annotations

import inspect
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import tests.test_query_router as test_module


def main() -> int:
    test_functions = [
        fn for name, fn in inspect.getmembers(test_module, inspect.isfunction) if name.startswith("test_")
    ]
    test_functions.sort(key=lambda x: x.__name__)
    failed = []

    for test_fn in test_functions:
        try:
            test_fn()
            print(f"PASS {test_fn.__name__}")
        except Exception as exc:
            failed.append((test_fn.__name__, str(exc)))
            print(f"FAIL {test_fn.__name__}: {exc}")

    print(f"Total: {len(test_functions)}, Failed: {len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
