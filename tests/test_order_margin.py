"""Check witness lists, late first failures and the untreated endpoint."""

# --- Imports --- #
from pathlib import Path
from runpy import run_path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/order_margin.py"
REGISTRY = run_path(str(SCRIPT))
ORDER = REGISTRY["ORDER"]


# --- Tests --- #


################################################################
@pytest.mark.parametrize(
    ("n", "checks", "first", "place", "distance"),
    [
        (7, 0, 0, 0, 0),
        (17, 1, 7, 1, 1),
        (747, 5, 167, 3, 1),
        (876, 9, 337, 6, 1),
        (1543, 18, 367, 6, 2),
        (4194, 37, 857, 8, 9),
        (6508, 66, 601, 14, 23),
    ],
)
def test_extremes(n: int, checks: int, first: int, place: int, distance: int) -> None:
    """Compare both reconstructions with controls on the worst word."""
    primes = ORDER["sieve"](n)
    factors: dict[int, int] = {}
    for value in range(2, n + 1):
        ORDER["update"](factors, value, primes)
    left = REGISTRY["by_parity"](n, primes, ORDER["square_rows"](primes))
    right = REGISTRY["by_euler"](factors, ORDER["euler_columns"](primes))
    row = REGISTRY["compare"](n, left, right)
    assert (row.checks, row.first, row.place, row.distance) == (
        checks,
        first,
        place,
        distance,
    )


################################################################
def test_last_zero() -> None:
    """An empty witness list matters even when other words fail many times."""
    primes = ORDER["sieve"](736)
    record = REGISTRY["by_parity"](736, primes, ORDER["square_rows"](primes))
    assert sorted(map(len, record.failed.values())) == [0, 2, 2, 5, 5, 7, 7]
    assert REGISTRY["compare"](736, record, record).distance == 0


################################################################
def test_wrong_prime() -> None:
    """A changed prime with an unchanged number of failures must be rejected."""
    left = REGISTRY["Result"]((7, 17), {26: (7,)})
    right = REGISTRY["Result"]((7, 17), {26: (17,)})
    with pytest.raises(ArithmeticError, match="disagreement"):
        REGISTRY["compare"](17, left, right)
