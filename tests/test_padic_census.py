"""Verify that the Pell replay checks its input before invoking numerical backends."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("n", 17),
        ("D", 10),
        ("delta", 5),
        ("v", 0),
        ("K", 0),
        ("c", 1),
        ("residues", []),
        ("residues", [[2, 1]]),
        ("residues", [[1, 0]]),
        ("residues", [[1, 1], [2, 1]]),
        ("ell", 100),
        ("loss", 100),
        ("B", 9997),
        ("excluded", False),
    ],
)
def test_corrupt_census_fails_before_backend(
    tmp_path: Path, field: str, value: object
) -> None:
    """Reject missing precision levels, wrong scope and invented exclusion evidence."""
    rows = json.loads((ROOT / "docs/data/A6-padic-scan55.json").read_bytes())
    assert rows[14][field] != value
    rows[14][field] = value
    source = tmp_path / "census.json"
    source.write_text(json.dumps(rows))

    verifier = ROOT / "scripts/arithmetic/pell_padic/final_scan.py"
    result = subprocess.run(
        [
            sys.executable,
            "-B",
            verifier,
            tmp_path / "moments",
            tmp_path / "measure",
            source,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "ValueError:" in result.stderr
