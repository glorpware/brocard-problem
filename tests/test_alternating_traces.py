"""Protect the cycle-space construction and the rational trace certificate."""

# --- Imports --- #
import runpy
from fractions import Fraction
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
GRAPH = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/models/disjoint_traces.py")
)


# --- Tests --- #


################################################################
@pytest.mark.parametrize(
    ("n", "r", "degree", "traces"),
    [
        (4, 1, 5, {-1: 8, 1: 3}),
        (5, 2, 11, {-1: 35, 1: 24}),
        (6, 2, 61, {-5: 40, -1: 90, 1: 229}),
        (7, 3, 71, {-1: 1295, 1: 1224}),
    ],
)
def test_graph_traces(n: int, r: int, degree: int, traces: dict[int, int]) -> None:
    """Check the three graph degrees and the first nonsolution's obstruction."""
    assert len(GRAPH["cycle_basis"](n, r).basis) == degree
    assert GRAPH["compare"](n, r) == traces


################################################################
def test_corrupt_character_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    """A defective fixed-edge count must not yield a successful replay."""
    check = GRAPH["compare"]
    monkeypatch.setitem(check.__globals__, "fixed_counts", lambda _p, _r: (0, 0))
    with pytest.raises(ArithmeticError, match="inconsistent character"):
        check(4, 1)


################################################################
def test_degree_sixty_bounds() -> None:
    """Use rational enclosures for the circle maximum and exponential comparison."""
    certificate = 7740 * 10**18
    for a in (62288, 92044):
        low, high = Fraction(a, 100000), Fraction(a + 1, 100000)
        endpoints = [300 * y**2 - 463 * y + 172 for y in (low, high)]
        assert endpoints[0] * endpoints[1] < 0
        last = max(abs(1 - 5 * y / 4) for y in (low, high))
        bound = (high / 4) ** 43 * (1 - low) ** 9 * last**8
        assert certificate**2 * bound < 1

    t = Fraction(7, 10)
    exp_upper = sum(t**j / factorial(j) for j in range(11)) + 2 * t**11 / factorial(11)
    assert exp_upper**72 < certificate
