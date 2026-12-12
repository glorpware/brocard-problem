"""Controls for the arithmetic constraints on three full assignments."""

# --- Imports --- #
from fractions import Fraction
from pathlib import Path
from runpy import run_path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/triple_search.py"
REGISTRY = run_path(str(SCRIPT))


# --- Tests --- #


################################################################
@pytest.mark.parametrize(
    ("loss", "gain", "common", "reason", "checks"),
    [
        (3, 23, 5, "interval", 4),
        (3, 26, 23, "negative", 4),
        (7, 171, 164, "irrational", 20),
        (16, 453, 23, "irrational", 8),
    ],
)
def test_triple_obstruction(
    loss: int, gain: int, common: int, reason: str, checks: int
) -> None:
    """Test all exclusion types and both enumerations on actual extreme pairs."""
    pairs = REGISTRY["by_quotient"](loss)
    assert pairs == REGISTRY["by_remainder"](loss)
    assert (gain, common) in pairs
    assert REGISTRY["obstruction"](loss, gain, common) == reason
    assert REGISTRY["direct"](loss, gain, common) == (checks, 0)


################################################################
def test_predecessor() -> None:
    """Compare accelerated runs with an exhaustive search, including exact ties."""
    for limit in range(1, 21):
        for den in range(2, 19):
            for num in range(1, den):
                a, b = REGISTRY["predecessor"](num, den, limit)
                expected = max(
                    Fraction((q * num - 1) // den, q) for q in range(1, limit + 1)
                )
                assert (a, b) == (expected.numerator, expected.denominator)


################################################################
def test_nested_control() -> None:
    """A nested collision at N=6 must not enter the nonnested triple search."""
    assert REGISTRY["matches"](1, 6, 1)
    assert REGISTRY["matches"](1, 6, 3)
    assert not REGISTRY["matches"](1, 6, 2)
    with pytest.raises(ValueError, match="invalid bracket"):
        REGISTRY["predecessor"](0, 1, 0)


################################################################
def test_invalid_extreme_data() -> None:
    """A failed cross congruence must stop the direct enumeration."""
    with pytest.raises(ArithmeticError, match="invalid extreme pair"):
        REGISTRY["direct"](2, 3, 1)


################################################################
def test_extremes_by_plain_quotients() -> None:
    """Check the acceleration against unrestricted quotient loops at small loss."""
    for loss in range(2, 65):
        raw: set[tuple[int, int]] = set()
        for d in range(2, loss**2):
            h, r = divmod(loss**2, d)
            if not r or (loss * d - 1) % r:
                continue
            common = (loss * d - 1) // r
            gain = loss + h * common
            if (
                common > loss
                and 4 * loss < gain < loss**3
                and (1 + common * gain**2) % loss == 0
            ):
                raw.add((gain, common))
        assert raw == REGISTRY["by_quotient"](loss)
        assert raw == REGISTRY["by_remainder"](loss)
