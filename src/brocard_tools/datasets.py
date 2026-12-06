"""Write an experiment's output as one SQLite database carrying a format version."""

# --- Imports --- #
import sqlite3
from collections.abc import Iterable, Sequence
from pathlib import Path

# --- Writing --- #


################################################################
def write_dataset(
    path: Path,
    columns: Sequence[tuple[str, str]],
    rows: Iterable[Sequence[object]],
    meta: dict[str, str],
    format_version: int = 1,
) -> None:
    """Create `path` with a `results` table and a `meta` table; never overwrite.

    `columns` lists (name, SQLite type) pairs. Integers that can exceed 64 bits belong
    in TEXT columns.
    """
    if path.exists():
        raise FileExistsError(f"{path} already exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    declaration = ", ".join(f"{name} {kind}" for name, kind in columns)
    placeholders = ", ".join("?" for _ in columns)
    connection = sqlite3.connect(path)
    try:
        with connection:
            connection.execute(
                "CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
            )
            connection.execute(f"CREATE TABLE results ({declaration})")
            entries = {"format_version": str(format_version), **meta}
            connection.executemany("INSERT INTO meta VALUES (?, ?)", entries.items())
            connection.executemany(f"INSERT INTO results VALUES ({placeholders})", rows)
    finally:
        connection.close()
