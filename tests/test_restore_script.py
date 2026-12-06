"""Test for scripts/restore_db.py, which rebuilds claims.sqlite3 from claims.sql."""

# --- Imports --- #
import shutil
import subprocess
import sys
from pathlib import Path

from brocard_tools.database import connect, create_database, list_claims

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "restore_db.py"


################################################################
def test_restore_rebuilds_the_working_copy(tmp_path: Path) -> None:
    """The dump alone is enough to get the same claims back; nothing is overwritten."""
    create_database(tmp_path)
    (tmp_path / "scripts").mkdir()
    shutil.copy(SCRIPT, tmp_path / "scripts" / "restore_db.py")
    (tmp_path / "claims.sqlite3").unlink()
    first = subprocess.run(
        [sys.executable, "-I", str(tmp_path / "scripts" / "restore_db.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert first.returncode == 0, first.stderr
    connection = connect(tmp_path)
    assert list_claims(connection) == []
    connection.close()
    second = subprocess.run(
        [sys.executable, "-I", str(tmp_path / "scripts" / "restore_db.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert second.returncode == 1
    assert "already exists" in second.stderr
