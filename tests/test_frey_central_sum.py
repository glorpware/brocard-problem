"""Checks of the two finite central-value computations at B = 4096."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/geometry/frey_central_sum.py"
CENTRAL = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_entire_prefix_range() -> None:
    """Check the bad primes, powers, endpoints and deliberately wrong inputs."""
    direct = CENTRAL["recurrence"](12_800)
    alternate = CENTRAL["expansion"](12_800)
    verify = CENTRAL["verify"]
    assert verify(direct, alternate) == (4096, 33509)
    assert all(a == 0 for a in direct[2::2])
    assert all(direct[p] == 1 for p in (3, 5, 7, 13, 17, 241, 9, 25, 49, 81))
    for p in (11, 19, 23, 29, 31):
        assert direct[p * p] == direct[p] ** 2 - p
        assert direct[p * 3] == direct[p]
    with pytest.raises(ValueError, match="endpoints"):
        verify(direct[:-1], alternate[:-1])
    alternate[1] = 0
    with pytest.raises(ValueError, match="initial"):
        verify(direct, alternate)
    alternate[1] = 1
    alternate[241] = -1
    with pytest.raises(ArithmeticError, match="coefficient mismatch at 241"):
        verify(direct, alternate)
    alternate[241] = 1
    alternate[-1] = 1
    with pytest.raises(ArithmeticError, match="coefficient mismatch at 12800"):
        verify(direct, alternate)
    direct[3] = alternate[3] = -1
    with pytest.raises(ArithmeticError, match="prefix too small at 3"):
        verify(direct, alternate)


################################################################
@pytest.mark.parametrize("function", ["recurrence", "expansion"])
def test_small_cutoffs(function: str) -> None:
    """Compare with direct tiny counts and reject a missing first term."""
    with pytest.raises(ValueError, match="positive cutoff"):
        CENTRAL[function](0)
    values = CENTRAL[function](31)
    for p in (11, 19, 23, 29, 31):
        affine = sum(
            (y * y - z * (z - 1) * (z - 4096**2)) % p == 0
            for z in range(p)
            for y in range(p)
        )
        assert values[p] == p - affine
