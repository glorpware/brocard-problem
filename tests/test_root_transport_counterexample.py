"""Exact checks for the independent meet-in-the-middle boundary search."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "models"))
try:
    import root_transport_counterexample as counterexample
finally:
    sys.path.pop(0)


def test_modular_two_sum_minimum_against_brute_force() -> None:
    """Exclude zero while retaining both non-wrapping and wrapping minima."""
    for index in range(4, 10):
        modulus = math.factorial(index) // 4
        expected = next(x for x in range(1, modulus) if x * (x + 1) % modulus == 0)
        assert counterexample.least_root(index)["least_root"] == expected


def test_boundary_windows_and_independent_quotient_check() -> None:
    """Find the first long-lived candidate in the independently scanned boundary."""
    record = counterexample.scan(135, 138, 4, 1 << 20)
    rows = record["targets"]
    assert isinstance(rows, list)
    assert [row["has_survivor"] for row in rows] == [False, False, False, True]
    witness = rows[-1]["witness"]
    assert witness["anchor"] == 80
    assert witness["death_index"] == 85
    assert witness["death_delay"] == 5
    assert witness["steps"] == [
        {"index": 81, "remainder": 0},
        {"index": 82, "remainder": 0},
        {"index": 83, "remainder": 0},
        {"index": 84, "remainder": 0},
        {"index": 85, "remainder": 34},
    ]
