"""Protect the squareclass calculations and their independent checks."""

# --- Imports --- #
import runpy
from fractions import Fraction
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
PROBES = runpy.run_path(str(SCRIPTS / "arithmetic/probe_relations.py"))
RUNGE = runpy.run_path(str(SCRIPTS / "approximation/runge.py"))
FORMS = runpy.run_path(str(SCRIPTS / "approximation/binomial.py"))
SYMBOLS = runpy.run_path(str(SCRIPTS / "approximation/short_conductors.py"))


# --- Tests --- #


################################################################
@pytest.mark.parametrize("n", range(4, 9))
def test_roots(n: int) -> None:
    """Compare both CRT constructions with exhaustive modular arithmetic."""
    modulus = factorial(n)
    expected = {m for m in range(2, modulus + 1) if m * m % modulus == 1}
    assert sorted(PROBES["modular_roots"](n)) == sorted(expected)
    assert sorted(RUNGE["factorial_roots"](n)) == sorted(expected)


################################################################
def test_probes(monkeypatch: pytest.MonkeyPatch) -> None:
    """Spot check sign restrictions and reject a broken relation extractor."""
    check = PROBES["check_index"]
    assert check(4) == (7, 3, 1, 37, 1)
    assert check(7) == (31, 17, 3, 976, 1)
    monkeypatch.setitem(check.__globals__, "elimination", lambda _: {0})
    with pytest.raises(ArithmeticError, match="relation spaces disagree"):
        check(4)


################################################################
def test_internal_prime_control() -> None:
    """Keep the internal-prime uniqueness claim away from a small failure."""
    n = 8
    m = 4031
    assert (m * m - 1) % factorial(n) == 0
    for a in (4, 7):
        assert PROBES["factor"](a * a + 2 * a * m + 1)[3] == 3


################################################################
def test_marked_component(monkeypatch: pytest.MonkeyPatch) -> None:
    """A mark propagates along the whole component, even at distance two."""
    RUNGE["check_boundaries"]()
    check = RUNGE["check_neutral"]
    check((2, 8))
    monkeypatch.setitem(check.__globals__, "top_by_catalan", lambda *_: [0])
    with pytest.raises(ArithmeticError, match="top_by_catalan"):
        check((2, 8))


################################################################
def test_radical_comparisons() -> None:
    """Include exact ties with both signs of the last square root."""
    check = FORMS["three_terms"]
    for x in (-5, -4, 0, 3, 5):
        for y in (-1, 0, 1):
            for z in (-1, 0, 1):
                value = check(Fraction(x), y, z, Fraction(4), Fraction(9))
                assert value == (x + 2 * y + 3 * z >= 0)
    assert FORMS["check_collisions"]() == (669, 87)


################################################################
def test_mixed_character_grid(monkeypatch: pytest.MonkeyPatch) -> None:
    """The larger grid must detect marking every shift as a collision."""
    check = SYMBOLS["check_grid"]
    grid = ((11, 13), (3,), 149, 450)
    assert grid in SYMBOLS["GRIDS"]
    assert check(*grid) == (149, 23)
    monkeypatch.setitem(check.__globals__, "signed_relations", lambda *_: {143: 149})
    with pytest.raises(ArithmeticError, match="signed collisions"):
        check(*grid)


################################################################
def test_family() -> None:
    """Keep the overlap corrections exercised."""
    assert SYMBOLS["check_family"]() == (42, 113, 16)
