"""Exact checks for the multinomial thresholds and the two searches."""

import runpy
from fractions import Fraction
from pathlib import Path

_scripts = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/v_combinatorics.py")
)


def test_squares() -> None:
    """Check both algorithms, including the first non-factorial square."""
    hits = [
        (2, 1, -1, 1),
        (3, 3, 1, 41),
        (4, 1, 1, 5),
        (5, 1, 1, 11),
        (7, 1, 1, 71),
    ]
    for limit in (1, 2, 7, 8, 9, 120):
        count = sum(limit // r - 1 for r in range(1, limit // 2 + 1))
        expected = count, [h for h in hits if h[0] * h[1] <= limit]
        assert _scripts["direct"](limit) == _scripts["recurrence"](limit) == expected


def test_radical_thresholds() -> None:
    """Verify the rational inequalities of V3.3 without floating-point logs."""
    intervals = [(774, 785), (658, 663), (585, 588), (535, 537), (498, 500)]
    for q, (lo, hi) in enumerate(intervals, start=3):
        z = Fraction(q - 1, q + 1)
        log_low = sum(2 * z**i / i for i in range(1, 65, 2))
        log_high = log_low + 2 * z**65 / (65 * (1 - z**2))
        upper = 1 - sum(Fraction(1, q * j * (q * j + 1)) for j in range(1, 11))
        lower = upper - Fraction(1, 10 * q * q)
        assert Fraction(lo, 1000) < lower / log_high
        assert upper / log_low < Fraction(hi, 1000)
