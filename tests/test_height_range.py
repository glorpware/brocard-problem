"""Compare both interval searches for H with literal small factorizations."""

# --- Imports --- #
import runpy
import subprocess
import sys
from collections import Counter
from math import isqrt, prod
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/geometry/height_range.py"
RANGE = runpy.run_path(str(SCRIPT))


# --- Independent comparisons --- #
################################################################
def literal(n: int) -> int:
    """Factor an integer completely, then discard all but two copies of each prime."""
    p = 2
    factors: list[int] = []
    while p * p <= n:
        if n % p == 0:
            n //= p
            factors.append(p)
        else:
            p += 1
    if n > 1:
        factors.append(n)
    return prod(p ** min(2, e) for p, e in Counter(factors).items())


################################################################
def test_both_rejection_rules() -> None:
    """Check equality at square budgets and leftover repeated primes."""
    primes = RANGE["sieve"](40)
    squares = RANGE["primorial_squares"](1600)
    for budget in (1, 3, 4, 5, 8, 9, 24, 25, 36, 49, 147, 148, 1599, 1600):
        square = squares[(budget.bit_length() + 1) // 2]
        for n in [*range(1, 1700), 2**90, 3**70, 5 * 7**30, 2**12 * 3**8 * 5**7]:
            expected = literal(n) <= budget
            assert RANGE["trial_fits"](n, budget, primes) == expected
            assert RANGE["gcd_fits"](n, budget, square) == expected
    assert RANGE["trial_fits"](8, 4, [2])
    assert not RANGE["gcd_fits"](49, 48, squares[3])


################################################################
def test_enumerations() -> None:
    """Detect missing endpoints, duplicates, cube factors and square tie errors."""
    limit = 144
    cap = limit**2
    bounds = RANGE["Band"](3, 6000, cap)
    expected = []
    for d in range(1, bounds.upper + 3):
        f = literal(d)
        if f <= limit:
            expected.append((d, f))
    first = sorted(RANGE["small_neighbors"](bounds, RANGE["sieve"](limit)))
    second: list[tuple[int, int]] = []
    for f in range(1, limit + 1):
        second.extend((d, f) for d in RANGE["fixed_charge"](f, bounds.upper + 2))
    assert expected == first == sorted(second)
    assert list(RANGE["fixed_charge"](4, 16)) == [4, 8, 16]
    assert not list(RANGE["fixed_charge"](8, 1000))
    assert not list(RANGE["fixed_charge"](4, 3))


################################################################
def test_hit_and_orientation_controls() -> None:
    """Compare both complete searches to checking every trace, including survivors."""
    for lower, upper, budget in (
        (3, 3, 1),
        (3, 3, 5),
        (4, 4, 12),
        (3, 1025, 2000),
        (5, 37, 8),
    ):
        bounds = RANGE["Band"](lower, upper, budget)
        charges: list[int] = []
        traces: list[int] = []
        hits: list[int] = []
        for k in range(lower, upper + 1):
            a, b = literal(k - 2), literal(k + 2)
            for f in (a, b):
                if f <= isqrt(budget):
                    charges.append(f)
                    traces.append(k)
                    if a * b <= budget:
                        hits.append(k)
        expected = RANGE["Count"](
            len(charges), sum(traces), sum(charges), len(hits), min(hits, default=None)
        )
        assert RANGE["trial_search"](bounds) == expected
        assert RANGE["gcd_search"](bounds) == expected
    assert RANGE["gcd_search"](RANGE["Band"](4, 4, 12)).first == 4


################################################################
def test_integer_cutoffs() -> None:
    """Check the entire dyadic partition and both directions of each rounding."""
    last = 2**53
    for bits in range(54, 101):
        b = RANGE["band"](bits)
        assert b.lower == last + 1
        assert b.upper == last * 2
        assert b.budget**7 * 3**21 * 2**129 <= b.upper**4
        assert (b.budget + 1) ** 7 * 3**21 * 2**129 > b.upper**4
        last = b.upper
    assert last == 2**100


################################################################
def test_first_bands_in_optimized_mode() -> None:
    """Run without assertions and verify the first three case counts."""
    res = subprocess.run(
        [sys.executable, "-I", "-B", "-O", str(SCRIPT), "--through", "56"],
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )
    assert "Orientations tested per method 18" in res.stdout
    assert "Survivors 0" in res.stdout


################################################################
def test_deliberate_faults(monkeypatch: pytest.MonkeyPatch) -> None:
    """The replay must reject disagreements and even matching positive results."""
    check = RANGE["check"]
    assert check(54).cases == 6
    fake = RANGE["Count"](6, 0, 0, 1, 2**54)
    monkeypatch.setitem(check.__globals__, "trial_search", lambda _: fake)
    with pytest.raises(ArithmeticError, match="disagreement"):
        check(54)
    monkeypatch.setitem(check.__globals__, "gcd_search", lambda _: fake)
    with pytest.raises(ArithmeticError, match="inspect trace"):
        check(54)


################################################################
def test_changed_scale(monkeypatch: pytest.MonkeyPatch) -> None:
    """Changing the loss in (16) must fail the alternative rounding check."""
    band = RANGE["band"]
    monkeypatch.setitem(band.__globals__, "SCALE", 2**128 * 3**21)
    with pytest.raises(ArithmeticError, match="integer root"):
        band(54)


################################################################
@pytest.mark.parametrize("through", [53, 101])
def test_outside_replay(through: int, monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject empty and out-of-scope intervals before reporting any result."""
    monkeypatch.setattr(sys, "argv", [str(SCRIPT), "--through", str(through)])
    with pytest.raises(SystemExit) as exc:
        RANGE["main"]()
    assert exc.value.code == 2
