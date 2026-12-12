"""Test factorial units, the two local branches and strict recovery cutoffs."""

# --- Imports --- #
import runpy
from itertools import product
from math import factorial, prod
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/jet_controls.py"
JETS = runpy.run_path(str(SCRIPT))


# --- Valuations and characters --- #


################################################################
def test_valuation_domain() -> None:
    """Zero has no unit and division by one would never strip a factor."""
    with pytest.raises(ValueError, match="positive integer"):
        JETS["valuation"](0, 3)
    with pytest.raises(ValueError, match="divisor"):
        JETS["valuation_floor"](12, 1)
    assert JETS["valuation"](5**4 * 13, 5) == (4, 13)
    assert JETS["valuation_floor"](25, 5) == 6


################################################################
def test_binary_carries() -> None:
    """Check all four characters on both sides of long binary carries."""
    for n in (1, 3, 6, 15, 16, 255, 256, 257, 1023, 1024):
        value = factorial(n)
        unit = (value // (value & -value)) % 8
        for u, v in product((0, 1), repeat=2):
            # Character values follow from the expression 3^i 7^j of the unit.
            expected = 1
            if u and unit in (3, 5):
                expected *= -1
            if v and unit in (5, 7):
                expected *= -1
            assert JETS["binary_character"](n, u, v) == expected


################################################################
def test_bad_character(monkeypatch: pytest.MonkeyPatch) -> None:
    """A constant sign loses the first nontrivial unit, 3!/2 = 3."""
    check = JETS["check_characters"]
    monkeypatch.setitem(check.__globals__, "binary_character", lambda *_: 1)
    with pytest.raises(ArithmeticError, match="binary character n=3"):
        check()


# --- Doubled branch --- #


################################################################
@pytest.mark.parametrize(("n", "p"), [(5, 3), (6, 2), (7, 2), (7, 3), (8, 3)])
def test_original_congruence(n: int, p: int) -> None:
    """Enumerate divisible roots of the original equation before stripping p^e."""
    value = factorial(n) // 4
    block = JETS["valuation"](value, p)
    modulus = p ** (block.exponent + 4)
    actual = any(
        (t * t * (t * t - 1) - value) % modulus == 0 for t in range(0, modulus, p)
    )
    assert JETS["eligible"](p, block) == actual


################################################################
def test_doubled_solution() -> None:
    """At seven, 6²=36 and 6²-1=35. The first sufficient block is 5."""
    blocks = {p: JETS["valuation"](1260, p) for p in (7, 5, 3, 2)}
    assert JETS["check_profile"](7, 1260, blocks) == (36, 35, 36, 5, 5)


################################################################
def test_exhausted_prefix() -> None:
    """At ten even the largest right side 7³+7 is below E=2⁶·3⁴·5²."""
    value = factorial(10) // 4
    blocks = {p: JETS["valuation"](value, p) for p in (2, 3, 5, 7)}
    result = JETS["check_profile"](10, value, blocks)
    assert (result.even, result.odd) == (129_600, 7)
    assert result.cutoff is None
    assert result.prefix == 7


################################################################
def test_late_cutoff(monkeypatch: pytest.MonkeyPatch) -> None:
    """At twelve the even power 2⁸ leaves the prefix unchanged from y=1."""
    value = factorial(12) // 4
    blocks = {p: JETS["valuation"](value, p) for p in (2, 3, 5, 7, 11)}
    check = JETS["check_profile"]
    monkeypatch.setitem(check.__globals__, "recovery", lambda *_: (2, 1))
    with pytest.raises(ArithmeticError, match="minimal cutoff n=12"):
        check(12, value, blocks)


################################################################
def test_all_cutoffs() -> None:
    """Search all integer cutoffs without assuming they occur at prime jumps."""
    for n in range(4, 301):
        value = factorial(n) // 4
        blocks = {p: JETS["valuation"](value, p) for p in JETS["primes"](n)}
        odd = {}
        for p in blocks:
            powers = range(1, n.bit_length() + 1)
            exponent = sum(n // p**k for k in powers) - 2 * (p == 2)
            if exponent % 2:
                odd[p] = p**exponent
        a = prod(odd.values())
        e = value // a
        expected: tuple[int | None, int] = (None, a)
        for y in range(1, n + 1):
            g = prod(v for p, v in odd.items() if p <= y)
            if e < a * g * g + g:
                expected = (y, g)
                break
        assert JETS["recovery"](e, a, blocks) == expected


################################################################
def test_wrong_local_test(monkeypatch: pytest.MonkeyPatch) -> None:
    """Unconditionally allowing even powers fails the dyadic control at six."""
    check = JETS["check_profile"]
    blocks = {p: JETS["valuation"](180, p) for p in (2, 3, 5)}
    monkeypatch.setitem(check.__globals__, "eligible", lambda _, b: b.exponent % 2 == 0)
    with pytest.raises(ArithmeticError, match="divisible branch n=6, p=2"):
        check(6, 180, blocks)
