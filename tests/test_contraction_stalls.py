"""Check that the R3 diagnostic covers the published census."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_repeated_stall_cannot_replace_missing_cases(tmp_path: Path) -> None:
    """Ten copies of one valid row cannot certify ten distinct intervals."""
    census = json.loads(
        (ROOT / "docs/data/r3-contraction-validation.json").read_bytes()
    )
    rows = census["scan"]["stalled_cases"]
    census["scan"]["stalled_cases"] = [rows[0]] * 10 + [
        next(row for row in rows if row["first"] == 45)
    ]
    source = tmp_path / "stalls.json"
    source.write_text(json.dumps(census))
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            ROOT / "scripts/arithmetic/check_contraction_stalls.py",
            source,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "distinct archived stalls" in result.stderr
