"""Boundary and fault tests for the middle continued fraction certificate."""

# --- Imports --- #
import runpy
from math import isqrt
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/middle_convergent.py"
CF = runpy.run_path(str(SCRIPT))


# --- Endpoints and certificates --- #


################################################################
def test_ties_and_last_columns() -> None:
    """Cover both ones, an exact square cutoff and early termination."""
    middle = CF["middle"]
    assert middle(1, 2) == (0, 1, 1, 1, 2)
    assert CF["certify"](1, 2, middle(1, 2)) == (2, 1)
    assert middle(1, 4) == (1, 0, 0, 1, 2)
    assert not CF["denominator_hit"](4, middle(1, 4))
    assert middle(2, 8) is None
    with pytest.raises(ValueError, match="expected"):
        middle(27, 2)
    with pytest.raises(ValueError, match="expected"):
        middle(0, 2)
    with pytest.raises(ValueError, match="limit"):
        CF["verify"](1)


################################################################
def test_certified_seventh_factorial() -> None:
    """The same product admits several choices of the denominator factor."""
    window = CF["middle"](20, 63)
    assert window == (1, 2, 4, 7, 2)
    assert CF["certify"](20, 63, window) == (36, 35)
    assert CF["certify"](30, 42, CF["middle"](30, 42)) == (35, 36)
    with pytest.raises(ValueError, match="interval"):
        CF["certify"](21, 63, window)
    with pytest.raises(ValueError, match="determinant"):
        CF["certify"](20, 63, window._replace(a=2))
    with pytest.raises(ValueError, match="denominator sum"):
        CF["certify"](20, 63, window._replace(digit=4))
    with pytest.raises(ValueError, match="denominators"):
        CF["certify"](20, 63, window._replace(d=8))


################################################################
def test_independent_squares() -> None:
    """Check the enumerator and the fraction identity against direct squaring."""
    assert CF["verify"](100) == (4950, 259, 83)
    pairs = CF["neighbor_pairs"](100)
    for v in range(2, 101):
        for u in range(1, v):
            target = 4 * u * v + 1
            square = isqrt(target) ** 2 == target
            assert ((u, v) in pairs) == square
            window = CF["middle"](u, v)
            if window is None:
                assert not square
                continue
            a, z = window.a, window.z
            assert z * z < v <= (window.digit * z + window.d) ** 2
            assert (a > 0 and abs(v * a**2 - u * z**2) == a * z) == square


################################################################
def test_corrupted_hit_sets(monkeypatch: pytest.MonkeyPatch) -> None:
    """The independent enumeration must catch extra and missing hits."""
    verify = CF["verify"]
    monkeypatch.setitem(verify.__globals__, "denominator_hit", lambda *_: False)
    with pytest.raises(ArithmeticError, match="missed hit"):
        verify(5)
    monkeypatch.setitem(verify.__globals__, "denominator_hit", lambda *_: True)
    with pytest.raises(ArithmeticError, match="unexpected hit"):
        verify(5)
