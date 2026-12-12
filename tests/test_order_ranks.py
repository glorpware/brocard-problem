"""Independently enumerate subsets for the two order matrices."""

# --- Imports --- #
import runpy
from math import factorial, isqrt, prod
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/order_ranks.py"
REGISTRY = runpy.run_path(str(SCRIPT))


# --- Helpers --- #


################################################################
def residues(p: int) -> set[int]:
    """Enumerate all nonzero squares."""
    return {i**2 % p for i in range(1, p)}


################################################################
def direct(n: int) -> tuple[set[int], list[set[int]]]:
    """Check all subsets by literal symbol conditions and prime-power stripping."""
    d = factorial(n)
    for k in range(2, n + 1):
        while d % (k * k) == 0:
            d //= k * k
    primes = [i for i in range(3, n + 1) if all(i % j for j in range(2, i))]
    support = [p for p in primes if d % p == 0]
    outside = [p for p in primes if d % p]
    limit = d if d % 4 != 3 else 2 * d
    choices = {
        k for a in range(1, isqrt(limit) + 1) if limit % a == 0 for k in (a, limit // a)
    }
    for p in support:
        choices = {
            k
            for k in choices
            if (k if k % p else -(d // p) * (k // p)) % p in residues(p)
        }
    extra: list[set[int]] = []
    for power in (4, 8, 16):
        orders = {p: p - 1 if d % p in residues(p) else p + 1 for p in outside}
        cond = [p for p in outside if orders[p] % power == 0]
        extra.append({k for k in choices if all(k % p in residues(p) for p in cond)})
    return choices, extra


# --- Tests --- #


################################################################
@pytest.mark.parametrize("n", range(4, 18))
def test_exhaustive(n: int) -> None:
    """Compare both elimination methods with uncompressed direct enumeration."""
    primes = REGISTRY["sieve"](n)
    left = REGISTRY["by_rows"](n, primes, REGISTRY["square_rows"](primes))
    powers: dict[int, int] = {}
    for i in range(2, n + 1):
        REGISTRY["update"](powers, i, primes)
    right = REGISTRY["by_columns"](
        primes, REGISTRY["euler_columns"](primes), powers, factorial(n)
    )
    ramified, extra = direct(n)
    assert left == right
    assert left.base == ramified
    assert list(left.selected) == extra


################################################################
def test_extra_column() -> None:
    """At n=7 the true trace uses the additional ramified prime."""
    _, selected = direct(7)
    assert 14 in selected[1]
    assert 14 not in selected[0]


################################################################
def test_missing_record_rejected() -> None:
    """Unequal profiles must be rejected before reporting any conclusion."""
    primes = REGISTRY["sieve"](5)
    table = REGISTRY["square_rows"](primes)
    rows = REGISTRY["by_rows"]
    a = rows(4, primes[:2], table)
    b = rows(5, primes, table)
    with pytest.raises(ArithmeticError, match="disagreement"):
        REGISTRY["verify"](4, a, b)


################################################################
def test_conductor_inclusion() -> None:
    """The products are nested even though the corresponding kernels grow."""
    primes = REGISTRY["trial_primes"](474)
    profile = REGISTRY["by_rows"](474, primes, REGISTRY["square_rows"](primes))
    f2, f3, f4 = profile.conductors
    assert f2 % f3 == f3 % f4 == 0
    assert len(profile.selected[0]) > 1
    assert prod(primes) % f2 == 0
