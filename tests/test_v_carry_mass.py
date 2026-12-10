"""Independent checks of the interval scans for V1.6."""

import runpy
from pathlib import Path

scan = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/v_carry_mass.py")
)


def test_against_gcd_saturation() -> None:
    """Compare both event sweeps with the defining full factorial product."""
    expected = [scan["direct"](n) for n in range(1, 301)]
    assert list(scan["stream"](300)) == expected
    assert list(scan["bands"](300)) == expected
    assert [scan["exact_product"](n) for n in range(1, 301)] == expected


def test_boundary_and_regression() -> None:
    """Include n=1, the first nontrivial carry, and all three known indices."""
    assert scan["failures"](1) == [1]
    assert scan["failures"](5000) == [1, 2]
