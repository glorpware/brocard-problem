#!/usr/bin/env python3
"""Exact audit of rational roots of the third division polynomial of E_A.

    E_A: y^2 = x(x-A)(x+1)
    psi_3(A,x) = 3*x^4 + 4*(1-A)*x^3 - 6*A*x^2 - A^2

Uses only the Python standard library.  No floating point, Sage, SymPy, Lean,
database mutation, or network access is used.  The default finite scan covers
all 511 nonsingular integral parameters -256 <= A <= 256.  For each such A,
the rational-root theorem gives an exhaustive finite candidate set, rather
than a bounded search over numerators of possible roots.

The symbolic identities and arithmetic certificate support the accompanying
mathematical argument; executing this program is not a Lean verification.

Run:
    python3 scripts/geometry/frey_odd_isogeny_check.py
    python3 scripts/geometry/frey_odd_isogeny_check.py --bound 256
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import gcd, isqrt, lcm

# Sparse Z[A,x] polynomials; exponent keys are (A exponent, x exponent).
# --- Configuration --- #
Poly = dict[tuple[int, int], int]


# --- Arithmetic checks --- #
################################################################
def add(*polys: Poly) -> Poly:
    """Sum polynomials and discard zero coefficients."""
    result: Poly = {}
    for poly in polys:
        for exponent, coefficient in poly.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {exponent: value for exponent, value in result.items() if value}


################################################################
def scale(poly: Poly, coefficient: int) -> Poly:
    """Multiply a polynomial by a scalar."""
    return {
        exponent: coefficient * value
        for exponent, value in poly.items()
        if coefficient * value
    }


################################################################
def multiply(left: Poly, right: Poly) -> Poly:
    """Convolve polynomial coefficient maps."""
    result: Poly = {}
    for (a, x), left_value in left.items():
        for (b, y), right_value in right.items():
            exponent = (a + b, x + y)
            result[exponent] = result.get(exponent, 0) + left_value * right_value
    return {exponent: value for exponent, value in result.items() if value}


################################################################
def power(poly: Poly, exponent: int) -> Poly:
    """Raise a polynomial to a natural power."""
    result = {(0, 0): 1}
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


################################################################
def exact_polynomial_identities() -> dict[str, bool]:
    """Compare full coefficient dictionaries; this is not sample evaluation."""
    one = {(0, 0): 1}
    a = {(1, 0): 1}
    x = {(0, 1): 1}
    f = multiply(multiply(x, add(x, scale(a, -1))), add(x, one))
    derivative = add(
        scale(power(x, 2), 3),
        scale(multiply(add(one, scale(a, -1)), x), 2),
        scale(a, -1),
    )
    psi = add(
        scale(power(x, 4), 3),
        scale(multiply(add(one, scale(a, -1)), power(x, 3)), 4),
        scale(multiply(a, power(x, 2)), -6),
        scale(power(a, 2), -1),
    )

    # Duplication: x(2P)=x(P) iff f'(x)^2=4*f(x)*(3*x+1-A).
    from_duplication = add(
        scale(multiply(f, add(scale(x, 3), one, scale(a, -1))), 4),
        scale(power(derivative, 2), -1),
    )
    assert from_duplication == psi

    completed_square_base = add(
        a, multiply(power(x, 2), add(scale(x, 2), scale(one, 3)))
    )
    from_square = add(
        scale(power(multiply(x, add(x, one)), 3), 4),
        scale(power(completed_square_base, 2), -1),
    )
    assert from_square == psi

    # The discriminant in A of -psi is 16*x^3*(x+1)^3.
    linear_in_a = add(scale(power(x, 3), 4), scale(power(x, 2), 6))
    constant_in_a = add(scale(power(x, 4), -3), scale(power(x, 3), -4))
    discriminant = add(power(linear_in_a, 2), scale(constant_in_a, -4))
    assert discriminant == scale(power(multiply(x, add(x, one)), 3), 16)

    return {
        "duplication_identity_in_Z[A,x]": True,
        "completed_square_identity_in_Z[A,x]": True,
        "discriminant_in_A_identity_in_Z[x]": True,
    }


################################################################
def psi3(a: Fraction | int, x: Fraction | int) -> Fraction:
    """Evaluate the third division polynomial."""
    a, x = Fraction(a), Fraction(x)
    return 3 * x**4 + 4 * (1 - a) * x**3 - 6 * a * x**2 - a**2


################################################################
def curve_rhs(a: Fraction | int, x: Fraction | int) -> Fraction:
    """Evaluate the cubic defining the curve."""
    a, x = Fraction(a), Fraction(x)
    return x * (x - a) * (x + 1)


################################################################
def rational_sqrt(value: Fraction | int) -> Fraction | None:
    """Return the nonnegative rational square root if it exists."""
    value = Fraction(value)
    if value < 0:
        return None
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator**2 == value.numerator and denominator**2 == value.denominator:
        return Fraction(numerator, denominator)
    return None


################################################################
def positive_divisors(value: int) -> list[int]:
    """List positive divisors in increasing order."""
    assert value > 0
    result = set()
    for divisor in range(1, isqrt(value) + 1):
        if value % divisor == 0:
            result.add(divisor)
            result.add(value // divisor)
    return sorted(result)


################################################################
def primitive_psi_coefficients(a: Fraction | int) -> list[int]:
    """Return primitive integral coefficients in ascending degree order."""
    a = Fraction(a)
    coefficients = [-a * a, Fraction(0), -6 * a, 4 * (1 - a), Fraction(3)]
    denominator = lcm(*(entry.denominator for entry in coefficients))
    integral = [int(entry * denominator) for entry in coefficients]
    content = gcd(*integral)
    return [coefficient // content for coefficient in integral]


################################################################
def exhaustive_rational_roots(a: Fraction | int) -> tuple[list[Fraction], int]:
    """Use the rational-root theorem, including the singular A=0 case."""
    coefficients = primitive_psi_coefficients(a)
    roots = set()
    while coefficients[0] == 0:
        roots.add(Fraction(0))
        coefficients.pop(0)
    numerator_divisors = positive_divisors(abs(coefficients[0]))
    denominator_divisors = positive_divisors(abs(coefficients[-1]))
    candidates = {
        Fraction(sign * numerator, denominator)
        for numerator in numerator_divisors
        for denominator in denominator_divisors
        for sign in (-1, 1)
        if gcd(numerator, denominator) == 1
    }
    degree = len(coefficients) - 1
    for candidate in candidates:
        p, q = candidate.numerator, candidate.denominator
        cleared_value = sum(
            coefficient * p**exponent * q ** (degree - exponent)
            for exponent, coefficient in enumerate(coefficients)
        )
        if cleared_value == 0:
            roots.add(candidate)
    for root in roots:
        assert psi3(a, root) == 0
    return sorted(roots), len(candidates)


################################################################
def square_product_numerators(denominator: int) -> list[int]:
    """Solve u(u+q)=k^2 for q=1 or 3 using all factor pairs of q^2.

    (2*u+q-2*k)*(2*u+q+2*k)=q^2.  Enumerate both signs of all
    divisors, and retain exactly integral u,k with gcd(u,q)=1.
    This finite enumeration does not impose any bound on u or k.
    """
    assert denominator in (1, 3)
    result = set()
    for divisor in positive_divisors(denominator**2):
        for sign in (-1, 1):
            left = sign * divisor
            right = denominator**2 // left
            if (left + right - 2 * denominator) % 4 or (right - left) % 4:
                continue
            numerator = (left + right - 2 * denominator) // 4
            square_root = (right - left) // 4
            if gcd(numerator, denominator) != 1:
                continue
            assert numerator * (numerator + denominator) == square_root**2
            result.add(numerator)
    return sorted(result)


################################################################
def parameters_at_root(x: Fraction) -> list[Fraction]:
    """Find parameters admitting a given division root."""
    square_root = rational_sqrt(x * (x + 1))
    assert square_root is not None
    center = -x * x * (2 * x + 3)
    parameters = sorted({center - 2 * square_root**3, center + 2 * square_root**3})
    for parameter in parameters:
        assert psi3(parameter, x) == 0
    return parameters


################################################################
def universal_arithmetic_certificate() -> dict[str, object]:
    """Check the parameter obstruction with exact arithmetic."""
    numerators = {q: square_product_numerators(q) for q in (1, 3)}
    assert numerators == {1: [-1, 0], 3: [-4, 1]}
    roots = sorted(Fraction(p, q) for q, values in numerators.items() for p in values)
    classification = {str(x): [str(a) for a in parameters_at_root(x)] for x in roots}
    assert classification == {
        "-4/3": ["-32/27", "0"],
        "-1": ["-1"],
        "0": ["0"],
        "1/3": ["-1", "5/27"],
    }
    integral_parameters = sorted(
        {a for x in roots for a in parameters_at_root(x) if a.denominator == 1}
    )
    assert integral_parameters == [-1, 0]
    return {
        "reduced_numerators_when_q_is_1": numerators[1],
        "reduced_numerators_when_q_is_3": numerators[3],
        "all_A_values_at_the_four_possible_x_values": classification,
        "integral_parameters_with_rational_root": [str(a) for a in integral_parameters],
    }


################################################################
def integral_scan(bound: int) -> dict[str, object]:
    """Enumerate rational roots for bounded integral parameters."""
    assert bound >= 1
    parameters = [a for a in range(-bound, bound + 1) if a not in (-1, 0)]
    counterexamples = {}
    candidate_count = 0
    maximum_candidates = 0
    for a in parameters:
        roots, candidates = exhaustive_rational_roots(a)
        candidate_count += candidates
        maximum_candidates = max(maximum_candidates, candidates)
        if roots:
            counterexamples[str(a)] = [str(root) for root in roots]
    assert not counterexamples
    return {
        "range": [-bound, bound],
        "excluded_singular_parameters": [-1, 0],
        "parameters_checked": len(parameters),
        "positive_parameters": sum(a > 0 for a in parameters),
        "negative_parameters": sum(a < 0 for a in parameters),
        "rational_root_candidates_evaluated": candidate_count,
        "maximum_candidates_for_one_parameter": maximum_candidates,
        "counterexamples": counterexamples,
        "scope": "All rational roots for each parameter, by rational-root theorem.",
    }


################################################################
def positive_controls() -> list[dict[str, object]]:
    # A rational root can define a rational kernel without rational y.
    """Exercise rational kernels with and without a generator."""
    controls = [
        (Fraction(5, 27), Fraction(1, 3), None),
        (Fraction(-32, 27), Fraction(-4, 3), None),
        (Fraction(-128, 3), Fraction(16, 9), Fraction(400, 27)),
        (Fraction(351, 1024), Fraction(9, 16), Fraction(225, 512)),
    ]
    reports: list[dict[str, object]] = []
    for a, x, supplied_y in controls:
        assert a.denominator != 1
        assert a not in (0, -1)
        assert psi3(a, x) == 0
        roots, candidates = exhaustive_rational_roots(a)
        assert x in roots
        rhs = curve_rhs(a, x)
        assert rhs != 0
        y = rational_sqrt(rhs)
        report: dict[str, object] = {
            "A": str(a),
            "x": str(x),
            "y_squared": str(rhs),
            "rational_y": str(y) if y is not None else None,
            "all_rational_roots": [str(root) for root in roots],
            "rational_root_candidates_evaluated": candidates,
        }
        if supplied_y is None:
            assert y is None
            report["purpose"] = "Rational cyclic 3 kernel without rational generator."
        else:
            assert y == supplied_y
            assert y * y == rhs
            assert y != 0
            slope = (3 * x * x + 2 * (1 - a) * x - a) / (2 * y)
            doubled_x = slope * slope - (1 - a) - 2 * x
            doubled_y = -y + slope * (x - doubled_x)
            assert (doubled_x, doubled_y) == (x, -y)
            report["twice_P_equals_minus_P"] = True
            report["purpose"] = "Nonsingular rational point of exact order 3."
        reports.append(report)
    return reports


################################################################
def rational_parameter_controls() -> dict[str, object]:
    """Independent finite rational family; it is not used as a proof."""
    parameters = {
        Fraction(p, q) for q in range(1, 9) for p in range(-16, 17) if gcd(p, q) == 1
    }
    tested = 0
    negative_a = 0
    positive_a = 0
    for t in sorted(parameters):
        if t in (-1, 1):
            continue
        x = 1 / (t * t - 1)
        a = (2 * t + 1) / ((t - 1) * (t + 1) ** 3)
        assert psi3(a, x) == 0
        if a in (-1, 0):
            continue
        assert a.denominator != 1
        assert curve_rhs(a, x) != 0
        tested += 1
        negative_a += a < 0
        positive_a += a > 0
    return {
        "t_formula": "x=1/(t^2-1), A=(2t+1)/((t-1)(t+1)^3)",
        "reduced_parameter_numerator_range": [-16, 16],
        "parameter_denominator_range": [1, 8],
        "nonsingular_cases_checked": tested,
        "positive_A_cases": positive_a,
        "negative_A_cases": negative_a,
        "integral_nonsingular_A_cases": 0,
        "scope": "Finite positive controls only; not an exhaustive rational-A scan.",
    }


################################################################
def run(bound: int) -> dict[str, object]:
    """Combine symbolic checks and finite controls."""
    singular = {}
    for a, expected in (
        (0, [Fraction(-4, 3), Fraction(0)]),
        (-1, [Fraction(-1), Fraction(1, 3)]),
    ):
        roots, _ = exhaustive_rational_roots(a)
        assert roots == expected
        singular[str(a)] = [str(root) for root in roots]
    return {
        "status": "passed",
        "arithmetic": "Exact integers and fractions; Python standard library only.",
        "formal_verification": "No Lean source was compiled or claimed verified.",
        "symbolic_identities": exact_polynomial_identities(),
        "universal_arithmetic_certificate": universal_arithmetic_certificate(),
        "finite_integral_scan": integral_scan(bound),
        "singular_parameter_controls": singular,
        "nonsingular_nonintegral_positive_controls": positive_controls(),
        "rational_parameter_controls": rational_parameter_controls(),
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Print the evidence for the requested bound."""
    if not __debug__:
        raise RuntimeError("Run without -O; this exact verifier uses assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bound",
        type=int,
        default=256,
        help="scan every nonsingular integer A with |A| <= bound (default: 256)",
    )
    args = parser.parse_args()
    if args.bound < 1:
        parser.error("--bound must be at least 1")
    print(json.dumps(run(args.bound), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
