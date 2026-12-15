"""Exercise the exact short-window certificates and both residue enumerations."""

# --- Imports --- #
import runpy
from itertools import combinations
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = (
    Path(__file__).resolve().parents[1] / "scripts/side/factorial_successor_windows.py"
)
WINDOWS = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_complete_small_rows() -> None:
    """Compare both lists with all triples through 23, including four hits at 1."""
    expected = []
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        for i, j, k in combinations(range(p), 3):
            r = factorial(i) % p
            if k - i <= 8 and r == factorial(j) % p == factorial(k) % p:
                expected.append((p, i, j, k, r))
    assert (23, 14, 18, 22, 22) in expected
    assert (23, 0, 1, 8, 1) in expected
    assert WINDOWS["from_rows"](23) == expected
    assert [t for t in WINDOWS["from_blocks"]() if t.p <= 23] == expected


################################################################
def test_sharp_endpoint() -> None:
    """Check all three factorials at the short span witness for the prime bound."""
    witness = (54767, 25406, 25409, 25413, 34844)
    assert all(factorial(i) % 54767 == 34844 for i in witness[1:4])
    assert witness in WINDOWS["from_blocks"]()


################################################################
def test_bad_identity(monkeypatch: pytest.MonkeyPatch) -> None:
    """A missing linear term still matches at zero and must fail at one."""
    monkeypatch.setitem(WINDOWS["CERTIFICATES"], (2, 2), (2, (-9,), (1, 2)))
    with pytest.raises(ArithmeticError, match=r"bad certificate.*at 1"):
        WINDOWS["from_blocks"]()


################################################################
def test_degree_limit(monkeypatch: pytest.MonkeyPatch) -> None:
    """A multiple of x(x-1)(x-2)(x-3) vanishes at all four sample points."""
    altered = (2, (-9, -8, 11, -6, 1), (1, 2))
    monkeypatch.setitem(WINDOWS["CERTIFICATES"], (2, 2), altered)
    with pytest.raises(ArithmeticError, match="excessive degree"):
        WINDOWS["from_blocks"]()


################################################################
def test_domain_and_bound(monkeypatch: pytest.MonkeyPatch) -> None:
    """Guard trial division of zero and an understated sieve range."""
    with pytest.raises(ValueError, match="positive"):
        WINDOWS["divisors"](0)
    assert WINDOWS["divisors"](1) == set()
    assert WINDOWS["divisors"](2**7 * 3**2 * 23) == {2, 3, 23}
    check = WINDOWS["from_blocks"]
    monkeypatch.setitem(check.__globals__, "BOUND", 54766)
    with pytest.raises(ArithmeticError, match="54767 exceeds"):
        check()


################################################################
def test_omitted_triple(monkeypatch: pytest.MonkeyPatch) -> None:
    """A corrupted scan without the first-gap-one triple must fail comparison."""
    main = WINDOWS["main"]
    incomplete = [t for t in WINDOWS["from_blocks"]() if t.p != 5]
    monkeypatch.setitem(main.__globals__, "from_rows", lambda _: incomplete)
    with pytest.raises(ArithmeticError, match="lists differ"):
        main()
