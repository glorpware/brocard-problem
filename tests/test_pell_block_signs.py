"""Check the block witnesses, their limits, and CRT heights in R4.10 to R4.13."""

# --- Imports --- #
import sys
from math import factorial, gcd
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import pell_block_signs as signs
    import prefix_root_cutoffs as roots
finally:
    sys.path.pop(0)


################################################################
def test_off_target_and_coefficient_boundary() -> None:
    """Omit the solution at seven and include the first useful witness at twelve."""
    for scan in (signs.scan_coefficients, signs.scan_unit_powers):
        assert scan(7, 6) == []
        assert scan(6, 36) == [signs.Witness(9, 2, 4, 5, False)]
        assert scan(12, 379) == []
        assert scan(12, 380) == [signs.Witness(11551, 380, 18711, 256, True)]


################################################################
def test_same_order_different_capacity() -> None:
    """The same signed blocks exclude eight and pass at the nonsolution nine."""
    for scan in (signs.scan_coefficients, signs.scan_unit_powers):
        assert scan(8, 15) == [signs.Witness(251, 15, 5, 224, True)]
        assert scan(9, 15) == [signs.Witness(251, 15, 5, 224, False)]


################################################################
def test_square_dilation_at_a_factorial_nonsolution() -> None:
    """The pair at ten preserves every factorial valuation with multiplier 4301."""
    target = factorial(10) // 4
    r = 3**4 * 5**2 * 7 * 17**2
    t = 11 * 17 * 23
    assert r + 1 == 2**6 * 11**2 * 23**2
    assert r * (r + 1) == target * t**2
    assert gcd(t, target) == 1
    assert 1904**2 < factorial(10) + 1 < 1905**2


################################################################
@pytest.mark.parametrize(
    ("n", "least", "quotient"), [(7, 35, 1), (8, 224, 5), (12, 7775999, 504935)]
)
def test_height_by_crt_and_direct_search(n: int, least: int, quotient: int) -> None:
    """Check the worked heights by enumerating blocks and by scanning integers."""
    modulus = factorial(n) // 4
    blocks = [b for _, b in roots.factorial_blocks(n, roots.primes_through(n))]
    assert roots.least_lift(blocks) == least
    assert next(r for r in range(1, least + 1) if r * (r + 1) % modulus == 0) == least
    assert least * (least + 1) == quotient * modulus
