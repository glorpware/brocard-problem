"""Check the Pell block witnesses, partial orders and CRT heights."""

# --- Imports --- #
import sys
from math import factorial, gcd
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import pell_block_signs as signs
    import pell_partial_families as families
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
def test_partial_certificate_in_first_square_pair() -> None:
    """Cube a base-order unit and check all three blocks, the norm and both bounds."""
    x1, y1, kernel = 13311, 352, 1430
    x = 4 * x1**3 - 3 * x1
    y = (4 * x1**2 - 1) * y1
    mass = 2**13 * 7**2 * 13
    target = factorial(16) // 4
    assert x * x - kernel * y * y == 1
    assert kernel * y * y != factorial(16)
    assert all(x % modulus == modulus - 1 for modulus in (4, 7, 13))
    assert mass * (mass - 1) > target
    assert mass**4 <= target**3
    expected = families.Certificate(14, x, y // 14, 1, mass)
    for search in (families.partial_certificates, families.certificates_by_base_powers):
        assert dict(search(16))[(2, 7, 13)] == expected
        assert dict(search(15)) == {}


################################################################
def test_partial_mass_and_solution_controls() -> None:
    """The mass cap can lose a nonsolution, and a genuine solution always survives."""
    for n in (4, 5, 7, 12):
        assert dict(families.partial_certificates(n)) == {}
    with pytest.raises(ValueError, match="n >= 4"):
        next(families.partial_certificates(3))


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
