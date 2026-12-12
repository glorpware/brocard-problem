"""Exercise the rational power bounds and the two digit controls."""

# --- Imports --- #
import runpy
from collections import Counter
from fractions import Fraction
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/tilted_digits.py"
TILT = runpy.run_path(str(SCRIPT))


# --- Enclosures --- #


################################################################
@pytest.mark.parametrize("method", ["log_series", "log_ratio"])
def test_log_at_one(method: str) -> None:
    """Check that the two series have a zero tail at one."""
    assert TILT[method](Fraction(1)) == (0, 0)
    with pytest.raises(ValueError, match=r"at least one|x>=1"):
        TILT[method](Fraction(7, 8))


################################################################
def test_bracket_and_tangent() -> None:
    """Check both independent rational certificates."""
    TILT["check_power"]()


################################################################
def test_wrong_bracket(monkeypatch: pytest.MonkeyPatch) -> None:
    """Changing the last retained digit must spoil the derivative bracket."""
    test = TILT["stationary_bound"]
    monkeypatch.setitem(test.__globals__, "ROOT_FLOOR", TILT["ROOT_FLOOR"] + 1)
    with pytest.raises(ArithmeticError, match="derivative"):
        test()


################################################################
def test_wrong_constant(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject a claimed exponent interval that misses the true value."""
    check = TILT["check_power"]
    monkeypatch.setitem(check.__globals__, "POWER_FLOOR", TILT["POWER_FLOOR"] - 1)
    with pytest.raises(ArithmeticError, match="bracket"):
        check()


# --- Binary and ternary checks --- #


################################################################
def test_discard_overflow() -> None:
    """At the all-one word the last carry disappears in the modular sum."""
    law = TILT["carry_law"]
    assert law(5, 0) == {0: 32}
    assert law(5, 1) == Counter({1: 16, 0: 8, -1: 4, -2: 2, -3: 1, -5: 1})
    for bits, shift in ((3, 8), (2, -1), (0, 0)):
        with pytest.raises(ValueError, match="bit range"):
            law(bits, shift)


################################################################
def test_incorrect_carry(monkeypatch: pytest.MonkeyPatch) -> None:
    """The direct popcount enumeration should reject a missing shift."""
    check = TILT["check_carries"]
    monkeypatch.setitem(
        check.__globals__, "carry_law", lambda bits, shift: Counter({0: 1 << bits})
    )
    with pytest.raises(ArithmeticError, match="carry 1 1"):
        check()


################################################################
def test_ternary() -> None:
    """Include power boundaries and the exceptional example at twenty."""
    digit_sum = TILT["ternary"]
    assert digit_sum(0) == 0
    assert digit_sum(20) - int.bit_count(20) == 2
    for exponent in range(1, 21):
        assert digit_sum(3**exponent - 1) == 2 * exponent
        assert digit_sum(3**exponent) == 1
    with pytest.raises(ValueError, match="nonnegative"):
        digit_sum(-1)


################################################################
def test_small_boxes(monkeypatch: pytest.MonkeyPatch) -> None:
    """Replay the first three dyadic intervals without any larger inputs."""
    check = TILT["check_boxes"]
    monkeypatch.setitem(check.__globals__, "BOX_COUNTS", (3, 6, 12))
    assert check() == (3, 6, 12)
