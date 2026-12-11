"""Regression cases for standalone certificate verifiers and their file outputs."""

# --- Imports --- #
import json
import subprocess
import sys
from pathlib import Path

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
RADIUS = ROOT / "scripts/modular/u2_radius_verify.py"
ROOT_WITNESS = ROOT / "scripts/models/root_lifetime_verify.py"
ARCHIVE = ROOT / "scripts/modular/u_archive.py"


# --- Helpers --- #


################################################################
def run_script(
    script: Path, optimized: bool, *arguments: str | Path
) -> subprocess.CompletedProcess[str]:
    """Run the actual verifier using the test interpreter."""
    return subprocess.run(
        [sys.executable, *(["-O"] if optimized else []), script, *arguments],
        capture_output=True,
        text=True,
        check=False,
    )


# --- Tests --- #


################################################################
@pytest.mark.parametrize("optimized", [False, True])
def test_root_witness_rejects_wrong_digest(tmp_path: Path, optimized: bool) -> None:
    """An edited checksum invalidates the eight-step witness in both modes."""
    original = ROOT / "docs/evidence/r3-eight-step-witness.json"
    good = run_script(ROOT_WITNESS, optimized, original, "--last-window", "35")
    assert good.returncode == 0, good.stderr
    record = json.loads(original.read_text())
    record["root_sha256"] = "0" * 64
    damaged = tmp_path / "witness.json"
    damaged.write_text(json.dumps(record))
    bad = run_script(ROOT_WITNESS, optimized, damaged, "--last-window", "35")
    assert bad.returncode != 0
    assert "Verified root" not in bad.stdout


################################################################
@pytest.mark.parametrize("optimized", [False, True])
@pytest.mark.parametrize(
    "damage", ["empty", "missing", "extra", "unused", "mismatch", "duplicate_key"]
)
def test_radius_certificate_scope(tmp_path: Path, optimized: bool, damage: str) -> None:
    """Verify all five radii using exactly their required prime certificates."""
    record = json.loads((ROOT / "docs/data/u2-radius-cert.json").read_text())
    if damage == "empty":
        record = {"radii": {}, "pratt": {}}
    elif damage == "missing":
        del record["radii"]["30"]
    elif damage == "extra":
        record["radii"]["030"] = record["radii"]["30"]
    elif damage == "unused":
        # A valid independent Pratt witness outside the radius proof tree.
        record["pratt"]["73"] = [5, [2, 2, 2, 3, 3]]
    elif damage == "mismatch":
        record["radii"]["30"] = record["radii"]["32"]
    damaged = tmp_path / "radius.json"
    encoded = json.dumps(record)
    if damage == "duplicate_key":
        encoded = '{"radii": {},' + encoded[1:]
    damaged.write_text(encoded)
    result = run_script(RADIUS, optimized, damaged)
    assert result.returncode != 0
    assert "verified radii" not in result.stderr


################################################################
@pytest.mark.parametrize("optimized", [False, True])
@pytest.mark.parametrize(
    "damage",
    [
        "missing",
        "duplicate",
        "escape",
        "late_hash",
        "format",
        "duplicate_key",
        "symlink",
    ],
)
def test_archive_rejects_damage_before_writing(
    tmp_path: Path, optimized: bool, damage: str
) -> None:
    """A malformed manifest must leave earlier and out-of-directory files intact."""
    docs = tmp_path / "docs/data"
    docs.mkdir(parents=True)
    record = json.loads((ROOT / "docs/data/u-final-archives.json").read_text())
    for spec in record["archives"].values():
        directory = Path(spec["directory"])
        (tmp_path / directory).symlink_to(ROOT / directory, target_is_directory=True)
    if damage == "missing":
        del record["archives"]["triangle"]
    elif damage == "duplicate":
        record["small_control"]["csv"] = record["archives"]["triangle"]["csv"]
    elif damage == "escape":
        record["archives"]["triangle"]["csv"] = "../outside.csv"
    elif damage == "late_hash":
        record["archives"]["signblind"]["csv_sha256"] = "0" * 64
    elif damage == "format":
        record["format"] = "unknown"
    encoded = json.dumps(record)
    if damage == "duplicate_key":
        encoded = '{"archives": {},' + encoded[1:]
    (docs / "u-final-archives.json").write_text(encoded)
    out = tmp_path / "out"
    out.mkdir()
    existing = out / "certificates.csv"
    if damage == "symlink":
        existing.symlink_to(tmp_path / "outside.csv")
    else:
        existing.write_bytes(b"existing CSV")
    result = run_script(ARCHIVE, optimized, "--root", tmp_path, "--out", out)
    assert result.returncode != 0
    assert list(out.iterdir()) == [existing]
    if damage == "symlink":
        assert existing.is_symlink()
    else:
        assert existing.read_bytes() == b"existing CSV"
    assert not (tmp_path / "outside.csv").exists()


################################################################
def test_optimized_import_guards_elliptic_verifier() -> None:
    """A direct caller cannot obtain verified statistics with an unchecked bound."""
    source = (
        "import sys; sys.path.insert(0, sys.argv[1]); "
        "import elliptic_torsion_layers as verifier; "
        "print(verifier.run(bound=5, prime_bound=7, limit=1))"
    )
    result = subprocess.run(
        [sys.executable, "-O", "-c", source, ROOT / "scripts/geometry"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "Verification requires assertions" in result.stderr
    assert not result.stdout


################################################################
def test_optimized_documentation_replay_refuses_unchecked_results() -> None:
    """The executable A9 evidence replay enforces its assertions at entry."""
    script = ROOT / "docs/evidence/A9-mixed-powers/mixed_power_checks.py"
    result = run_script(script, True)
    assert result.returncode != 0
    assert "Verification requires assertions" in result.stderr
    assert not result.stdout


################################################################
@pytest.mark.parametrize("optimized", [False, True])
def test_complete_radius_proof(optimized: bool) -> None:
    """The recorded five-radius proof remains accepted in both interpreter modes."""
    result = run_script(RADIUS, optimized, ROOT / "docs/data/u2-radius-cert.json")
    assert result.returncode == 0, result.stderr
    assert "prime certificates 204" in result.stderr
