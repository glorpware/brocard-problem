"""Create claims.sqlite3 from claims.sql, the committed source of truth.

Run it once in a fresh checkout: python3 scripts/restore_db.py
"""

import sqlite3
import sys
from pathlib import Path

DUMP_NAME = "claims.sql"
DATABASE_NAME = "claims.sqlite3"


def main() -> int:
    """Build the working database from the dump, never overwriting an existing one."""
    root = Path(__file__).resolve().parents[1]
    dump = root / DUMP_NAME
    target = root / DATABASE_NAME
    if not dump.is_file():
        print(f"{dump} is missing", file=sys.stderr)
        return 1
    if target.exists():
        print(f"{target} already exists; move it away to rebuild it", file=sys.stderr)
        return 1
    connection = sqlite3.connect(target)
    try:
        connection.executescript(dump.read_text(encoding="utf-8"))
    finally:
        connection.close()
    print(f"created {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
