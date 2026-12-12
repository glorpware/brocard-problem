"""Check the first two power levels against independent sharp examples."""

# --- Imports --- #
import runpy
from math import prod
from pathlib import Path

import pytest

# --- Configuration --- #
API = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/modular/order_descent.py")
)


# --- Tests --- #


################################################################
@pytest.mark.parametrize(
    "congruences",
    [
        [],
        [(0, 3)],
        [(0, 9), (1, 25), (-1, 7)],
        [(1, 3), (0, 5), (1, 7)],
        [(-1, 3), (-1, 11), (0, 13)],
    ],
)
def test_all_residues(congruences: list[tuple[int, int]]) -> None:
    """Compare both solutions with a literal enumeration of an entire period."""
    period = prod(m for _, m in congruences)
    hits = [
        k
        for k in range(period)
        if all((k - target) % m == 0 for target, m in congruences)
    ]
    assert len(hits) == 1
    for name in ("combine", "project"):
        assert API[name](congruences) == (hits[0], period)


################################################################
def test_equality_threshold() -> None:
    """The fourth power control cannot be rejected at equality."""
    f = 97**2 - 1
    first, second = API["level_blocks"](3, {2: 6, 3: 1, 7: 2})
    assert first == {3: 3}
    assert not second
    w = prod(first.values())
    assert f == 16 * w * (w + 1) * (2 * w + 1) ** 2
    data = API["by_units"](f, (), (), {3: {1}, 7: {1, 2, 4}})
    assert not data.no_high


################################################################
def test_examples_and_false_positive() -> None:
    """Check all small exact hits and the positive candidate ruled out at two."""
    data = API["replay"](19)
    assert not data[7].primitive
    assert data[7].mass == 35
    assert data[7].tests[0].period == 105
    hits = [(n, t.value) for n, x in data.items() for t in x.tests if t.hit]
    assert hits == [(4, 2), (5, 5), (7, 6)]
    assert data[6].tests[0].value == 9
    assert not data[6].tests[0].fits
    candidate = data[19].tests[0]
    assert candidate.value == 94796624
    assert candidate.sufficient
    assert candidate.fits
    assert not candidate.dyadic
    assert candidate.value % 32 == 16


################################################################
def test_nonsymbol_rejected() -> None:
    """Catch the accidental use of the unramified formula at a ramified prime."""
    with pytest.raises(ArithmeticError, match="nonunit"):
        API["legendre"](35, 7)
