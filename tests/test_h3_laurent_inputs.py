"""Both H3 certificate commands require exact JSON integers and polynomial lists."""

# --- Imports --- #
import json
import subprocess
import sys
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts" / "variants"


# --- Tests --- #


################################################################
@pytest.mark.parametrize(
    "command", ["h3_laurent_certificates.py", "h3_laurent_replay.py"]
)
@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("k", 6.5),
        ("A", True),
        ("q", [False, 1]),
        ("q", [1.25]),
        ("q", ["1"]),
        ("q", "1"),
        ("q", []),
        ("q", [[1]]),
        ("q", [3, 0]),
        ("k", None),
    ],
)
def test_invalid_input_rejected_before_scanning(
    tmp_path: Path, command: str, field: str, value: object
) -> None:
    """Reject malformed input before scanning or opening the remaining batches."""
    row: dict[str, object] = {"k": 6, "A": 1000, "q": [1]}
    row[field] = value
    batch = tmp_path / "h3-laurent-input-01.json"
    batch.write_text(json.dumps([row]), encoding="utf-8")
    engine = tmp_path / "absent-engine"
    output = tmp_path / "report.json"
    args: list[str | Path]
    if command == "h3_laurent_replay.py":
        args = ["--data", tmp_path, "--words", engine, "--bytes", engine]
    else:
        args = [batch, "--method", "A", "--engine", engine, "--output", output]
    run = subprocess.run(
        [sys.executable, SCRIPTS / command, *args], text=True, capture_output=True
    )
    assert run.returncode != 0
    assert f"invalid certificate field {field}" in run.stderr
    assert not output.exists()
