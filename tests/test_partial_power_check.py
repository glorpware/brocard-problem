"""Exact and adversarial checks for partial powers and binary lifts."""

# --- Imports --- #
import runpy
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/partial_power_check.py"
LIFT = runpy.run_path(str(SCRIPT))
POWERS = ((1, 2, 4, 8, 16), (1, 3, 9), (1, 5))


# --- Optimization --- #


################################################################
def test_thresholds_and_endpoints() -> None:
    """Include an interior power, a flat maximum, and the empty selection."""
    choose = LIFT["optimize"]
    assert choose(POWERS, 1) == (Fraction(40, 9), (8, 9, 5))
    assert choose(POWERS, 0).ratio == 720
    assert choose(POWERS, 3).ratio == 1
    assert choose((), 0) == (1, ())
    for budget in range(4):
        LIFT["check_choices"](POWERS, budget)
    with pytest.raises(ValueError, match="budget"):
        choose(POWERS, 4)
    for family in ((), (2, 4), (1, -2)):
        with pytest.raises(ValueError, match="power list"):
            choose((family,), 0)


################################################################
def test_bad_optimum(monkeypatch: pytest.MonkeyPatch) -> None:
    """An attainable but suboptimal choice must fail the exhaustive check."""
    verify = LIFT["check_choices"]
    inferior = LIFT["Optimum"](Fraction(1), (1, 1, 1))
    monkeypatch.setitem(verify.__globals__, "optimize", lambda *_: inferior)
    with pytest.raises(ArithmeticError, match="wrong optimum"):
        verify(POWERS, 1)


# --- Lifts and signed reconstruction --- #


################################################################
def test_two_and_shared_primes() -> None:
    """The unreduced pair retains an exact valuation even at a shared two."""
    pair = LIFT["power_pair"]
    assert pair(6, 2, 2, reduced=False) == (-6, 13)
    assert pair(6, 2, 2, reduced=True) == (2, 1)
    assert LIFT["valuation"](2 * 13 + 6, 2) == 5
    assert LIFT["valuation"](2 - 66, 2) == 6
    assert LIFT["residue"](6, 2, 2) == 2
    for args in ((0, 2, 1), (1, 1, 1), (1, 2, 0)):
        with pytest.raises(ValueError, match="expected"):
            pair(*args, reduced=False)
    with pytest.raises(ValueError, match="nonzero"):
        LIFT["valuation"](0, 2)


################################################################
def test_rounding() -> None:
    """Rounding down the numerator limit can change the permitted denominator."""
    recover = LIFT["recover"]
    assert recover(2, 6, 4, rounded=False) is None
    assert recover(2, 6, 4) == (-1, 2)
    assert recover(10, 21, 3) == (-2, 3)
    assert LIFT["check_neighbors"](15) == (1016, 294, 74, 297, 75)


################################################################
def test_small_splits() -> None:
    """Use direct odd squares, including products with no adjacent split."""
    for u in range(1, 31):
        for v in range(2, 41):
            disc = 4 * u * v + 1
            root = isqrt(disc)
            expected = None
            if root**2 == disc:
                h = root // 2
                for d in (h, h + 1):
                    z = gcd(d, v)
                    height = (h + 1) * z // v
                    if v**2 > 2 * height * z**5:
                        expected = (root - 2 * d) * ((root - d) * z // v), z
            assert LIFT["recover"](u, v, 2) == expected


################################################################
def test_bad_lifts(monkeypatch: pytest.MonkeyPatch) -> None:
    """Break the residue and the reconstruction in separate cross-checks."""
    verify = LIFT["check_split"]
    monkeypatch.setitem(verify.__globals__, "recover", lambda *_args, **_kw: None)
    with pytest.raises(ArithmeticError, match="rounded recovery"):
        verify(3, 6, 4)
    monkeypatch.setitem(verify.__globals__, "residue", lambda *_: 0)
    with pytest.raises(ArithmeticError, match="differs"):
        verify(3, 6, 4)
