"""Regressions for ordering, prescribed lifts and the local fourth powers."""

# --- Imports --- #
from dataclasses import replace
from fractions import Fraction
from math import factorial, gcd, prod
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
APP = run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/modular/placement_comparison.py")
)


# --- Exact paper controls --- #
################################################################
def test_prefix_constants() -> None:
    """Check both sides of the short split-prime certificate using integers."""
    primes = tuple(p for p in APP["sieve"](256) if p % 8 in (1, 7))
    powers = [
        179,
        261,
        289,
        317,
        342,
        355,
        393,
        396,
        403,
        414,
        422,
        427,
        436,
        447,
        454,
        463,
        472,
        484,
        485,
        488,
        499,
        503,
        505,
        506,
    ]
    assert powers == [(p**64).bit_length() - 1 for p in primes]
    assert sum(2 * Fraction(6931 * j, 64 * 10000 * 256) for j in powers) > Fraction(
        84, 100
    )
    for n, z, limit, start in [
        (17, 22, 101, 174),
        (23, 30, 130, 206),
        (31, 70, 188, 238),
        (71, 136, 268, 323),
        (137, 255, 323, 390),
    ]:
        total = sum(
            2 * Fraction(6932 * (j + 1), 64 * 10000 * (p - 1))
            for j, p in zip(powers, primes, strict=True)
            if p <= z
        )
        assert total < Fraction(limit, 100)
        assert Fraction(6931 * powers[primes.index(n)], 64 * 10000) - 1 - Fraction(
            2 * 6932, 10000 * n
        ) > Fraction(start, 100)
    c = (
        Fraction(323, 100)
        + (Fraction(16, 100) + Fraction(8, 16)) * Fraction(256, 255)
        + Fraction(13, 255)
        - Fraction(554, 100)
    )
    assert c == Fraction(-40709, 25500)
    assert c + 1 + Fraction(1, 2) + Fraction(2 * 6932, 10000 * 256) < 0
    for n in range(4, 17):
        k = factorial(n)
        y = 7 ** (n // 7)
        assert k**4 >= (4 * y**2) ** 4 * 6**n
        assert (k**4 == (4 * y**2) ** 4 * 6**n) == (n == 4)
        if n not in (4, 7):
            assert k**2 > (4 * y**2) ** 2 * 3**n
    assert sum(Fraction(13**j, factorial(j)) for j in range(21)) > 10**8 // 256


################################################################
def test_ordered_lift_at_nineteen() -> None:
    """The order and the existence of the character do not imply a fourth power."""
    r = APP["collect"](19)[-1]
    assert r.words[1][-1] == frozenset({(1, 1)})
    a = 3**8 * 13 * 17 * 19
    b = 2**14 * 5**3 * 7**2 * 11
    assert b > a
    assert 4 * a * b == factorial(19)
    assert (b - a) % 13 == 10
    assert 10 not in {i**4 % 13 for i in range(13)}
    for method in ("affine", "direct"):
        v = APP[method](r, 55, 1, 1)
        assert (v.selected, v.full) == ((), ())
        assert v.details == ((b, True, (13,)),)


################################################################
def test_free_prime_changes_the_failed_rows() -> None:
    """Both placements of 31 at 65 are rejected, but at disjoint prime sets."""
    r = APP["collect"](65)[-1]
    v = APP["direct"](r, 241754041, 0, 1)
    assert v == APP["affine"](r, 241754041, 0, 1)
    assert v.free == (31,)
    assert [w[-1] for w in v.details] == [(37,), (13, 17, 53, 61)]


################################################################
def test_quadratic_cross_term() -> None:
    """All three allocations are ordered in the nonlinear control of §4."""
    odd = (113, 449, 881, 977)
    table = [[pow(q, p // 4, p) for q in odd] for p in odd]
    assert table == [
        [0, 98, 98, 15],
        [67, 0, 382, 67],
        [387, 494, 0, 387],
        [252, 725, 725, 0],
    ]
    block = {2: 6, 113: 1, 449: 5, 881: 5, 977: 5}
    x, y = {881, 977}, {449, 977}
    for words in (x, y, x ^ y):
        b = prod(p ** block[p] for p in words)
        a = prod(p**e for p, e in block.items() if p not in words)
        assert b > a
        assert (b - a) % 16 == 1
        for p in odd:
            assert APP["signs"](block, words, p, ()) == int(words == x ^ y)
            assert ((b - a) % p in {z**4 % p for z in range(p)}) == (words != x ^ y)


################################################################
def test_cross_term_after_lift() -> None:
    """The nonlinear term persists with a common trivial correcting word."""
    odd = (401, 449, 881, 929)
    assert all(p % j for p in odd for j in range(2, 32))
    assert all(p % 16 == 1 for p in odd)
    table = [[pow(q, p // 4, p) for q in odd] for p in odd]
    assert table == [
        [0, 20, 381, 381],
        [67, 0, 382, 382],
        [494, 494, 0, 387],
        [324, 324, 605, 0],
    ]
    blocks = {2: 6, 401: 1, 449: 5, 881: 5, 929: 5}
    d = prod(odd)
    total = prod(p**e for p, e in blocks.items())
    points = [
        (449 * 881, 96025, 6792, 6593, (97, 76, 107, 333)),
        (449 * 929, 315759, 4840, 4481, (184, 191, 19, 269)),
        (881 * 929, 27489, 3464, 1625, (107, 10, 313, 174)),
    ]
    for index, (upper, x, y, z, roots) in enumerate(points):
        assert x**2 + (d // upper) * y**2 == upper * z**2
        assert gcd(x, 2 * d) == gcd(x, y, z) == 1
        assert y % 8 == 0
        assert x % 8 in (1, 7)
        b = upper**5
        a = total // b
        assert a * b == total
        assert b > a
        assert (b - a) % 16 == 1
        words = {p for p in odd if upper % p == 0}
        for p, root in zip(odd, roots, strict=True):
            assert (root**2 - x) % p == 0
            assert APP["signs"](blocks, words, p, ()) == int(index == 2)
            assert ((b - a) % p in {t**4 % p for t in range(p)}) == (index != 2)


# --- Cross-method agreement --- #
################################################################
def test_prefix(capsys: pytest.CaptureFixture[str]) -> None:
    """Exercise all nontrivial lifts and the disappearing classes."""
    APP["run"](APP["collect"](123))
    out = capsys.readouterr().out
    assert "nonsquare total, ordered 10 3" in out
    assert "19 55 1 1 13\n" in out
    assert "123 40466778626910769 47 0 13 37 73 97 113" in out


################################################################
def test_perturbation_and_bad_input() -> None:
    """A wrong local allocation and an invalid boundary must fail closed."""
    r = APP["collect"](19)[-1]
    damaged = replace(APP["direct"](r, 1, 0, 1), maximum=0)
    run = APP["run"]
    with (
        patch.dict(run.__globals__, direct=lambda *_: damaged),
        pytest.raises(ArithmeticError, match="different allocations"),
    ):
        run([r])
    with pytest.raises(ArithmeticError, match="invalid boundary"):
        APP["affine"](r, 55, 1, 19)


################################################################
def test_undersized_factorial() -> None:
    """Reject the invalid input before attempting to divide any zero product."""
    r = APP["collect"](8)[0]
    for n in range(1, 8):
        for method in ("affine", "direct"):
            with pytest.raises(ArithmeticError, match="invalid index"):
                APP[method](replace(r, n=n), 1, 0, 1)


################################################################
def test_entry_point(capsys: pytest.CaptureFixture[str]) -> None:
    """Command formatting and the usual inclusive endpoint on a tiny prefix."""
    placements = APP["collect"].__module__
    with patch(placements + ".LAST", 19):
        run_path(APP["__file__"], run_name="__main__")
    assert "nonsquare total, ordered 2 1" in capsys.readouterr().out
