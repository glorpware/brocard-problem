"""Check both offset certificates and exact arithmetic in the field supplement."""

# --- Imports --- #
import ast
import sys
from fractions import Fraction
from itertools import product
from math import factorial, isqrt
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import powers_two as powers
finally:
    sys.path.pop(0)

# --- Configuration --- #
ROWS_SHA256 = "ac46441df21e7748df9a0e2b70a486241195f8d6c1c83053fa9375fdf86f0d4d"

# --- Input and agreement --- #


################################################################
@pytest.fixture(scope="module")
def manuscript(pytestconfig: pytest.Config) -> str:
    """Load the original document as text only."""
    return (pytestconfig.rootpath / powers.MANUSCRIPT).read_text(encoding="utf-8")


################################################################
def test_complete_report(
    pytestconfig: pytest.Config, capsys: pytest.CaptureFixture[str]
) -> None:
    """Exercise all 126 certificates with both prime proofs and both residue tests."""
    with patch.object(
        sys, "argv", ["powers_two.py", "--root", str(pytestconfig.rootpath)]
    ):
        powers.main()
    assert capsys.readouterr().out.splitlines() == [
        "a=3..128 nonresidues=126",
        "max_offset=3538 offset_sum=54638",
        f"rows_sha256={ROWS_SHA256}",
    ]


################################################################
def test_no_optimized_away_checks() -> None:
    """Ensure every check in the certificate survives optimized Python."""
    source = Path(powers.__file__).read_text(encoding="utf-8")
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(source)))


################################################################
def test_exact_sequence(manuscript: str) -> None:
    """Bind all positions while allowing line wrapping in the table."""
    offsets = powers.parse_offsets(manuscript)
    assert offsets[:3] == (2, 2, 8)
    assert offsets[-3:] == (2874, 3034, 3300)
    table = "offsets = [\n" + ",\n".join(map(str, offsets)) + ",\n]\n"
    assert powers.parse_offsets(table) == offsets
    for damaged in ("", table * 2):
        with pytest.raises(ValueError, match="exactly one"):
            powers.parse_offsets(damaged)
    with pytest.raises(ValueError, match="SHA-256"):
        powers.parse_offsets(table.replace("8,\n", "10,\n", 1))


################################################################
@pytest.mark.parametrize(
    ("replacement", "message"),
    [
        ("", "number of offsets"),
        ("0,", "positive and even"),
        ("5,", "positive and even"),
        ("2**3,", "decimal offsets"),
        ("True,", "decimal offsets"),
        ("-8,", "decimal offsets"),
    ],
)
def test_malformed_offsets(manuscript: str, replacement: str, message: str) -> None:
    """Reject missing entries, wrong parity and expressions before arithmetic."""
    start, body = manuscript.split("offsets = [")
    changed = body.replace("2,", replacement, 1)
    with pytest.raises(ValueError, match=message):
        powers.audit(start + "offsets = [" + changed)


################################################################
def test_disagreement(manuscript: str) -> None:
    """Change one residue while preserving the prime and character."""
    wrong = powers.Witness(3, 2, 11, 2, -1)
    with (
        patch.object(powers, "by_divisor_bound", return_value=wrong),
        pytest.raises(ArithmeticError, match="methods disagree at a=3"),
    ):
        powers.audit(manuscript)


################################################################
@pytest.mark.parametrize(("residue", "sign"), [(1, 1), (0, 0), (0, -1)])
def test_shared_failure(manuscript: str, residue: int, sign: int) -> None:
    """Agreement alone must never pass a zero or a square."""
    wrong = powers.Witness(3, 2, 11, residue, sign)
    with (
        patch.object(powers, "by_full_order", return_value=wrong),
        patch.object(powers, "by_divisor_bound", return_value=wrong),
        pytest.raises(ArithmeticError, match="no nonresidue at a=3"),
    ):
        powers.audit(manuscript)


# --- Independent small oracles and failure checks --- #


################################################################
def test_literal_factorials() -> None:
    """Compare with the factorial itself and enumerate every square at small primes."""
    signs = set()
    for a in range(2, 8):
        n = 2**a
        target = factorial(n) + 1
        for r in range(2, 55, 2):
            p = n + r + 1
            if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
                continue
            squares = {j * j % p for j in range(1, p)}
            residue = target % p
            sign = 0 if residue == 0 else (1 if residue in squares else -1)
            signs.add(sign)
            expected = powers.Witness(a, r, p, residue, sign)
            assert powers.by_full_order(a, r) == expected
            assert powers.by_divisor_bound(n, r) == expected
    assert signs == {-1, 0, 1}


################################################################
@pytest.mark.parametrize("p", [4, 341, 561, 1105, 1729, 2047, 6601])
def test_composites(p: int) -> None:
    """Include prime powers, base-two pseudoprimes and Carmichael numbers."""
    with pytest.raises(ArithmeticError):
        powers.prove_full_order(p)
    with pytest.raises(ArithmeticError):
        powers.prove_divisor_bound(p)


################################################################
def test_boundary_inputs() -> None:
    """Include the base case and malformed factors, indices and denominators."""
    powers.prove_full_order(2)
    powers.prove_divisor_bound(2)
    assert powers.factor_candidates(1) == ()
    assert list(powers.partial_factors(1)) == []
    with pytest.raises(ValueError, match="prime candidate"):
        powers.prove_full_order(1)
    with pytest.raises(ValueError, match="prime candidate"):
        powers.prove_divisor_bound(1)
    with pytest.raises(ValueError, match="positive integer"):
        powers.factor_candidates(0)
    with pytest.raises(ValueError, match="positive integer"):
        list(powers.partial_factors(0))
    with pytest.raises(ValueError, match="power of two"):
        powers.by_divisor_bound(12, 4)
    with pytest.raises(ValueError, match="positive and odd"):
        powers.jacobi(3, 4)
    assert powers.jacobi(-1, 15) == -1
    assert powers.jacobi(3, 15) == 0


################################################################
def test_wrong_multiplicities() -> None:
    """A missing or extra prime power can invalidate an otherwise good witness."""
    with (
        patch.object(powers, "factor_candidates", return_value=(2, 3)),
        pytest.raises(ArithmeticError, match="incorrect full"),
    ):
        powers.prove_full_order(13)
    # 1008 has just four factors of two. A fifth would cross the stop threshold.
    with (
        patch.object(powers, "partial_factors", return_value=iter([2] * 5)),
        pytest.raises(ArithmeticError, match="incorrect partial"),
    ):
        powers.prove_divisor_bound(1009)
    with (
        patch.object(powers, "partial_factors", return_value=iter([2] * 4)),
        pytest.raises(ArithmeticError, match="insufficient partial"),
    ):
        powers.prove_divisor_bound(1009)


################################################################
def test_inconclusive_splits() -> None:
    """Neither method may accept a number when its splitting budget runs out."""
    with (
        patch.object(powers, "CYCLE_STEPS", 0),
        pytest.raises(ArithmeticError, match="cycle split failed"),
    ):
        powers.factor_candidates(101 * 103)
    with (
        patch.object(powers, "BLOCK_LIMIT", 0),
        pytest.raises(ArithmeticError, match="block split failed"),
    ):
        list(powers.partial_factors(1009 * 1013))


# --- Dyadic residue calculations --- #
type Polynomial = tuple[int, ...]
CUBIC = (-1, 5, 6, 1)
RECIPROCAL = (-1, -6, -5, 1)
QUADRATIC = (1, 1, 1)


################################################################
def multiply_mod_eight(a: Polynomial, b: Polynomial, modulus: Polynomial) -> Polynomial:
    """Multiply ascending coefficient vectors modulo eight and a monic polynomial."""
    degree = len(modulus) - 1
    terms = [0] * (2 * degree - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            terms[i + j] += x * y
    for i in range(len(terms) - 1, degree - 1, -1):
        for j, coefficient in enumerate(modulus[:-1]):
            terms[i - degree + j] -= terms[i] * coefficient
    return tuple(value % 8 for value in terms[:degree])


################################################################
def falling_product(x: Polynomial, n: int, modulus: Polynomial) -> Polynomial:
    """Evaluate the original product at x without the period or block formulas."""
    result: Polynomial = (1, *([0] * (len(x) - 1)))
    for j in range(1, n + 1):
        result = multiply_mod_eight(result, (x[0] - j, *x[1:]), modulus)
    return result


################################################################
def test_cubic_period() -> None:
    """The shift by 56 alone changes the simple root modulo eight."""
    x = (0, 1, 0)
    power: Polynomial = (1, 0, 0)
    for _ in range(7):
        power = multiply_mod_eight(power, x, CUBIC)
    assert power == (1, 0, 0)
    assert falling_product(x, 42, CUBIC) == (3, 4, 0)
    assert falling_product(x, 56, CUBIC) == (1, 4, 4)
    assert falling_product(x, 98, CUBIC) == (3, 0, 4)
    assert falling_product(x, 112, CUBIC) == (1, 0, 0)
    assert falling_product((4, 1, 0), 98, CUBIC) != (7, 0, 0)


################################################################
def test_odd_exceptions() -> None:
    """Verify the eight-factor polynomial congruence and the reciprocal cubic."""
    # Modulo X^9 no coefficient of either degree-eight polynomial is lost.
    modulus = (0,) * 9 + (1,)
    x = (0, 1) + (0,) * 7
    block = falling_product(x, 4, modulus)
    assert falling_product(x, 8, modulus) == multiply_mod_eight(block, block, modulus)
    eta = (0, 1, 0)
    power: Polynomial = (1, 0, 0)
    for _ in range(7):
        power = multiply_mod_eight(power, eta, RECIPROCAL)
    assert power == (1, 0, 0)
    assert falling_product(eta, 53, RECIPROCAL) == (1, 4, 4)
    assert falling_product(eta, 56, RECIPROCAL) == (1, 4, 4)


################################################################
@pytest.mark.parametrize(
    ("modulus", "root", "first", "period", "square"),
    [
        (QUADRATIC, (0, 1), 6, 8, True),
        (CUBIC, (4, 1, 0), 42, 112, False),
        (CUBIC, (4, 5, 0), 98, 112, True),
        (RECIPROCAL, (4, 5, 4), 53, 112, True),
        (RECIPROCAL, (0, 1, 0), 109, 112, True),
    ],
)
def test_unramified_roots(
    modulus: Polynomial, root: Polynomial, first: int, period: int, square: bool
) -> None:
    """Check the lifted roots and enumerate every square of the residue ring."""
    degree = len(modulus) - 1
    squares = set()
    for element in product(range(8), repeat=degree):
        squares.add(multiply_mod_eight(element, element, modulus))
    assert (root in squares) == square
    expected = (1 if first % 2 else 7, *([0] * (degree - 1)))
    for n in (first, first + period):
        assert falling_product(root, n, modulus) == expected


################################################################
def test_reflection_coefficients() -> None:
    """Pair j with n+1-j to check the centered polynomial by a different product."""
    for s in (*range(3, 60, 2), 63, 65, 127, 129, 255, 257, 511, 513, 1023, 1025):
        h = (s - 1) // 2
        n = 4 * s
        delta = s**2 - 1
        power = delta & -delta
        modulus = 32 * power
        shift = 16 * h**2 + 20 * h + 5
        constant, linear, quadratic = 1, 0, 0
        for j in range(1, n // 2 + 1):
            value = j * (n + 1 - j) - shift
            quadratic = (value * quadratic + linear) % modulus
            linear = (value * linear + constant) % modulus
            constant = value * constant % modulus
        assert (3 * (constant + 1) - 20 * s * delta) % modulus == 0
        assert linear % (8 * power) == 0
        assert (quadratic - s) % 16 == 0


################################################################
def quadratic_remainder(
    coefficients: list[int], b: int, c: int, modulus: int
) -> tuple[int, int]:
    """Reduce a polynomial by T²+bT+c via Horner's rule."""
    constant = linear = 0
    for value in reversed(coefficients):
        constant, linear = (
            (value - c * linear) % modulus,
            (constant - b * linear) % modulus,
        )
    return constant, linear


################################################################
def test_quadratic_discriminant() -> None:
    """Lift the whole quadratic factor, including examples in all four cases."""
    for s in (3, 5, 7, 9, 15, 17, 23, 25, 31, 33, 63, 65, 127, 129):
        h = (s - 1) // 2
        n = 4 * s
        delta = s**2 - 1
        power = delta & -delta
        precision = 128 * power
        shift = 16 * h**2 + 20 * h + 5
        # Pair j with n+1-j and retain every coefficient, without using (10).
        coefficients = [1]
        for j in range(1, n // 2 + 1):
            factor = j * (n + 1 - j) - shift
            coefficients.append(0)
            for i in range(j, 0, -1):
                coefficients[i] = (
                    factor * coefficients[i] + coefficients[i - 1]
                ) % precision
            coefficients[0] = factor * coefficients[0] % precision
        coefficients[0] += 1
        b = c = 0
        step = 2
        while step < precision:
            choices = []
            for left, right in product((b, b + step), (c, c + step)):
                remainder = quadratic_remainder(coefficients, left, right, 2 * step)
                if remainder == (0, 0):
                    choices.append((left, right))
            ((b, c),) = choices
            step *= 2
        assert (b * b - 4 * c - 16 * delta) % precision == 0


# --- Exact inequalities for the factorial estimate --- #


################################################################
def log_interval(value: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose a logarithm on [1,2] using the positive odd-power expansion."""
    assert 1 <= value <= 2
    t = (value - 1) / (value + 1)
    lower = sum((2 * t**j / j for j in range(1, 13, 2)), Fraction(0))
    return lower, lower + 2 * t**13 / (13 * (1 - t**2))


################################################################
def log_bound(n: int, endpoint: int = 0) -> Fraction:
    """Select the lower or upper endpoint after removing an exact power of two."""
    exponent = n.bit_length() - 1
    normalized = Fraction(n, 2**exponent)
    return (
        log_interval(normalized)[endpoint]
        + exponent * log_interval(Fraction(2))[endpoint]
    )


################################################################
def test_elementary_logarithms() -> None:
    """Check all numerical inputs to the lcm, order and sign bounds."""
    assert log_bound(2) > Fraction(693, 1000)
    assert log_bound(2, 1) < Fraction(694, 1000)
    assert log_bound(3, 1) < Fraction(1099, 1000)
    assert 2 * log_bound(2, 1) / 3 + log_bound(3, 1) / 2 < Fraction(1012, 1000)
    assert log_bound(400) > Fraction(599, 100)
    assert log_bound(11) - log_bound(4, 1) > 1
    assert log_bound(21) - log_bound(20, 1) > Fraction(48, 1000)
    assert log_bound(12) > Fraction(248, 100)
    assert log_bound(27) - log_bound(25, 1) > Fraction(76, 1000)
    assert log_bound(11) - log_bound(10, 1) > Fraction(95, 1000)
    assert (3 * 240 * 20) ** 2 > (44 * 21) ** 2 * 241
    assert (3 * 252 * 25) ** 2 > (44 * 27) ** 2 * 253
    assert (3 * 264 * 10) ** 2 > (44 * 11) ** 2 * 265
    assert (3 * 32_000) ** 2 > (44 * 12) ** 2 * 32_001
    assert 1000 * (log_bound(241, 1) + 2 * log_bound(16, 1)) < 48 * 240
    assert 1000 * (log_bound(253, 1) + 2 * log_bound(256, 1)) < 76 * 252
    assert 1000 * (log_bound(265, 1) + 2 * log_bound(8 * 264 + 32, 1)) < 95 * 264
    assert 3500 * log_bound(32_001, 1) < 20 * 32_000


################################################################
def test_floor_weight_constants() -> None:
    """Enclose the six prime-power terms and the five initial signed pairs."""
    powers_used = ((3, 2), (3, 4), (7, 2), (11, 2), (19, 2), (23, 2))
    slope = sum(2 * log_bound(p) / p**j for p, j in powers_used)
    rounding = sum(2 * log_bound(p, 1) for p, _ in powers_used)
    assert slope > Fraction(418, 1000)
    assert rounding < 26
    starts = range(3, 20, 4)
    signed = sum(log_bound(a + 2, 1) / (a + 2) - log_bound(a) / a for a in starts)
    assert signed < -Fraction(122, 1000)
    assert sum(log_bound(a, 1) for a in starts) < 12


################################################################
def test_reciprocal_beta() -> None:
    """Enclose four over pi with the sum of two arctangents."""
    partial = Fraction(0)
    for i in range(9):
        j = 2 * i + 1
        partial += (-1) ** i * (Fraction(1, 2**j) + Fraction(1, 3**j)) / j
        if i == 7:
            assert 1 / partial < Fraction(1274, 1000)
    assert 1 / partial > Fraction(1273, 1000)


################################################################
def test_step_function() -> None:
    """Calculate all 52 floor sums and integrate the exact step majorant."""
    intervals = (
        (1, 2, 274, 280),
        (2, 5, 548, 550),
        (5, 10, 1370, 1370),
        (10, 20, 1466, 1470),
        (20, 24, 1658, 1660),
        (24, 53, 2359, 2380),
    )
    previous = 0
    integral = Fraction(0)
    for start, stop, maximum, bound in intervals:
        errors = []
        for k in range(start, stop):
            positive = sum(k // a for a in range(1, k + 1, 4))
            negative = sum(k // a for a in range(3, k + 1, 4))
            total = positive - negative
            errors.append(max(1000 * k - 1273 * total, 1274 * total - 1000 * k))
        assert max(errors) == maximum <= bound
        integral += Fraction(bound - previous, 1000 * start)
        previous = bound
    assert 728**2 < 53 * 100**2
    integral += Fraction(182, 728) - Fraction(2, 53)
    assert Fraction(122, 100) * integral < Fraction(1026, 1000)
