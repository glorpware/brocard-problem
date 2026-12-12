"""Check the signed and positive test functions in the low-zero alternative."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
REGISTRY = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/analytic/weil_weights.py")
)
POSITIVE = (2, 4, 6, 8, 10, 11, 12, 12, 11, 10, 8, 6, 4, 2)


# --- Tests --- #


################################################################
def test_short_band() -> None:
    """Check energy, boundary triangles and the two exact hand counts."""
    assert sum(x * x for x in POSITIVE) == 970
    inside = outside = 0
    for i, x in enumerate(POSITIVE):
        for j, y in enumerate(POSITIVE):
            d = abs(i + j - 13)
            inside += x * y * ((d <= 8) + (d < 8))
            outside += x * y * ((d >= 8) + (d > 8))
    assert (inside, outside) == (20912, 1560)


################################################################
def test_sign_sensitive_weights() -> None:
    """Permit only the certified odd cells to improve positive terms."""
    weight = REGISTRY["floor_weight"]
    assert weight(17, 7, 11, True) == 119
    assert weight(17, 7, 11, False) == -187
    for odd in (False, True):
        assert weight(-17, 7, 11, odd) == -187
        assert weight(0, 7, 11, odd) == 0


################################################################
def test_taylor_endpoints() -> None:
    """The origin and a pair of reciprocal extrema must lie in the enclosure."""
    bounds, scale = REGISTRY["exp_bounds"], REGISTRY["SCALE"]
    lo, hi = bounds(0, 1)
    assert lo < scale < hi
    neg_lo, neg_hi = bounds(-3, 1)
    pos_lo, pos_hi = bounds(3, 1)
    assert 0 < neg_lo < neg_hi < scale < pos_lo < pos_hi
    assert neg_lo * pos_lo < scale**2 < neg_hi * pos_hi
    with pytest.raises(ArithmeticError, match="Taylor range"):
        bounds(301, 100)


################################################################
def test_signed_certificate() -> None:
    """Replay both rational enclosures on every cell."""
    g = REGISTRY["COEFFICIENTS"]
    assert len(g) == 170
    assert REGISTRY["convolution"](g) == [
        REGISTRY["direct_node"](i, g) for i in range(341)
    ]
    for method, lower in (("forward", 3902423), ("taylor", 3903078)):
        num, den = REGISTRY[method](REGISTRY["STEPS"], g)
        assert 10**7 * num // den == lower
        assert 100 * num > 39 * den > 0
