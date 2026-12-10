"""Regression tests for the exponent-layer certificate and its cross-check."""

import ast
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts" / "arithmetic"
DATA = ROOT / "docs" / "data"
ORIGINAL = SCRIPTS / "exponent_capacity.py"
SECOND = SCRIPTS / "exponent_capacity_crosscheck.py"
REFERENCE = DATA / "h-exponent-capacity.json"
CROSSCHECK = DATA / "h-exponent-capacity-crosscheck.json"


def test_original_certificate_reproduces() -> None:
    """The primary certificate still matches the committed data byte for byte."""
    result = subprocess.run(
        [sys.executable, str(ORIGINAL)], capture_output=True, check=True
    )
    assert result.stdout == REFERENCE.read_bytes()


def test_independent_certificate_reproduces() -> None:
    """The independent integer arithmetic reproduces all recorded bounds."""
    result = subprocess.run(
        [sys.executable, str(SECOND), str(REFERENCE)], capture_output=True, check=True
    )
    assert result.stdout == CROSSCHECK.read_bytes()


def test_tampered_count_rejected(tmp_path: Path) -> None:
    """A forged minimum count must fail, even under optimized Python."""
    data = json.loads(REFERENCE.read_bytes())
    data["rows"][0]["odd_min"] += 1
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(data), encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-O", str(SECOND), str(bad)], capture_output=True, check=False
    )
    assert result.returncode != 0
    assert b"count mismatch" in result.stderr


def test_production_checks_not_asserts() -> None:
    """Verification cannot be removed by Python's optimization switch."""
    for path in (ORIGINAL, SECOND):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))
