"""Exercise the mark and witness distinction, window boundaries and expansions."""

# --- Imports --- #
import runpy
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/wilson_pairs.py"
PAIRS = runpy.run_path(str(SCRIPT))


# --- Reflection tests --- #


################################################################
def test_reflection_examples() -> None:
    """The pair 11 and 19 at p=31 is marked, with the witness at 11."""
    PAIRS["check_examples"]()
    rows = PAIRS["direct_rows"](31)
    assert rows[11] == (22, -1, -1)
    assert rows[19] == (24, -1, 1)
    assert PAIRS["direct_rows"](11)[5] == (10, -1, 0)
    assert PAIRS["legendre"](0, 31) == 0
    with pytest.raises(ValueError, match="odd arguments"):
        PAIRS["twist"](2, 1)


################################################################
@pytest.mark.parametrize("p", [17, 29, 31, 43, 101])
def test_direct_mark_counts(p: int) -> None:
    """Recover the totals at maximum width by enumerating the actual indices."""
    h, limit = p // 2, p // 4
    squares = {i**2 % p for i in range(p)}
    marks = [factorial(n) % p not in squares for n in range(p)]
    witnesses = 0
    for n in range(h - limit, h + limit + 1):
        if n % 2 and marks[n] and (factorial(n) + 1) % p not in squares:
            witnesses += 1
    singular = sum((factorial(n) + 1) % p == 0 for n in range(h, h + limit + 1))
    changes = 0
    for n in range(h, h + limit):
        if n % 2 and 2 * (n - h) + 1 <= limit:
            changes += int(marks[n] != marks[n + 2])
    expected = (limit - 2, witnesses, singular, changes)
    assert PAIRS["check_reflection"](p, PAIRS["direct_rows"](p)) == expected


################################################################
def test_corrupt_mark() -> None:
    """The Euler calculation detects a changed sign in the enumerated rows."""
    rows = PAIRS["direct_rows"](31)
    rows[11] = rows[11]._replace(mark=1)
    with pytest.raises(ArithmeticError, match="mark p=31 s=4"):
        PAIRS["check_reflection"](31, rows)


# --- Window and expansion tests --- #


################################################################
def test_closed_window(monkeypatch: pytest.MonkeyPatch) -> None:
    """For n=13 the prime 29 is exactly the right endpoint at width one."""
    primes = [11, 13, 17, 19, 23, 29, 31, 37]
    assert PAIRS["gap_indices"](primes, 8, 0) == {13}
    assert PAIRS["gap_indices"](primes, 8, 1) == set()
    rows = {p: PAIRS["direct_rows"](p) for p in primes}
    check = PAIRS["check_windows"]
    monkeypatch.setitem(check.__globals__, "BOXES", (8,))
    monkeypatch.setitem(check.__globals__, "WINDOW_BOUND", 2)
    # Only width two at n=13 gives both signs negative (22 and 23 modulo 31).
    # At width two the lists for 11 and 15 each have two primes also present
    # at the preceding odd index. These are the only four product comparisons.
    assert check(rows) == (12, 1, 1, 4)
    with pytest.raises(ArithmeticError, match="right prime coverage"):
        check({p: rows[p] for p in primes[:-1]})


################################################################
def test_recurrence_and_expansions(monkeypatch: pytest.MonkeyPatch) -> None:
    """Include the lower-bound threshold 18 and all three twists at prime 23."""
    recurrence = PAIRS["check_recurrence"]
    expand = PAIRS["check_expansions"]
    monkeypatch.setitem(recurrence.__globals__, "RECURRENCE_SIZES", (2, 3, 18))
    monkeypatch.setitem(expand.__globals__, "EXPANSION_RANGE", (23,))
    assert recurrence() == 3 + 8 + 19 * 17
    assert expand() == 3 * 4
    # The character at 7 must be the product of those at 3 and 5.
    monkeypatch.setitem(expand.__globals__, "TWISTS", ((1, 1, 1, -1),))
    with pytest.raises(ArithmeticError, match="weighted power"):
        expand()
