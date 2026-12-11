"""Regression tests for the two-way CRT and terminal character code."""

# --- Imports --- #
from __future__ import annotations

import runpy
from pathlib import Path

# --- Configuration --- #
HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "side" / "character_core_crt.py"
if not SCRIPT.is_file():
    SCRIPT = HERE / "character_core_crt.py"  # stand-alone reproduction
M = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_both_small_sides() -> None:
    """Recover both complementary divisors from the two CRT orientations."""
    # A single CRT residue for U would miss U=3. Both U and V/U
    # can be 1 modulo 2; here m*m > V but m <= V.
    A, B, V, s, m = 2, 5, 3, 1, 2
    residues = M["residues_a"](A, B, V, s, m)
    assert residues == M["residues_b"](A, B, V, s, [m]) == (1, 1)
    assert M["candidates"](V, residues) == M["direct"](A, B, V, s, m, [3]) == {1, 3}


################################################################
def test_threshold_cannot_be_dropped() -> None:
    """Exhibit the lost divisors when the CRT size threshold fails."""
    # If m*m <= V, both U and V/U can exceed m. Then folding the
    # CRT residues to their least representatives is incomplete.
    A, B, V, s, m = 2, 7, 15, 1, 2
    assert m * m < V
    residues = M["residues_a"](A, B, V, s, m)
    assert M["candidates"](V, residues) == {1, 15}
    assert M["direct"](A, B, V, s, m, [3, 5]) == {1, 3, 5, 15}


################################################################
def test_synthetic() -> None:
    """Check the totals for the exhaustive synthetic CRT cases."""
    assert M["synthetic"]() == (1866, 1210, 13)


################################################################
def test_terminal_code() -> None:
    """Detect the nonzero kernel of the terminal map at n=10."""
    # n=10: the actual terminal rows are p=7, and prefix columns
    # 3,5. The nonzero kernel of this two-column map is visible.
    ps = [3, 5, 7]
    masks = [
        sum(1 << j for j, q in enumerate(ps) if i != j and M["jacobi"](q, p) == -1)
        for i, p in enumerate(ps)
    ]
    assert M["terminal_distance"](10, ps, masks, masks) == (2, 0, 1)


################################################################
def test_small_complete_scan(tmp_path: Path) -> None:
    """Check each reported index and every solution through n=50."""
    import csv

    output = tmp_path / "check.csv"
    M["run"](50, 50, output)
    with output.open() as f:
        rows = list(csv.DictReader(f))
    assert [int(r["n"]) for r in rows] == list(range(4, 51))
    assert [int(r["n"]) for r in rows if int(r["solutions"])] == [4, 5, 7]
    assert all(r["unitary_candidates"] == "1" for r in rows if int(r["n"]) >= 8)
