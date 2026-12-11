#!/usr/bin/env python3
"""Independent exact replay of D1--D3, R4, and P1--P4.

Run with Python's standard library only:
    python3 scripts/analysis/brown_polynomial_replay.py

No author verification code is imported.  Determinants are computed by
fraction-free elimination, independently of their Vandermonde formula.
All decisions are integer comparisons; no logarithms or floats are used.
"""

# --- Imports --- #
import json
from collections import Counter
from collections.abc import Sequence
from functools import reduce
from itertools import combinations, permutations
from math import gcd
from random import Random
from typing import TypedDict

# --- Types --- #

Polynomial = tuple[int, ...]
Factor = tuple[Polynomial, int]


################################################################
class Family(TypedDict):
    """Polynomial data and the exceptional primes for its root tests."""

    name: str
    content: int
    factors: Sequence[Factor]
    coefficients_low_to_high: Polynomial
    degree: int
    leading_coefficient: int
    squarefree_coefficients_low_to_high: Polynomial
    squarefree_discriminant: int
    pair_resultants: list[int]
    leading_bad_primes: list[int]
    resultant_bad_primes: list[int]
    squarefree_degree: int


# --- Helpers --- #


################################################################
def trim(coefficients: Sequence[int]) -> Polynomial:
    """Remove trailing zeros while retaining a constant coefficient."""
    coefficients = list(coefficients)
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients)


################################################################
def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    """Multiply integer polynomials in ascending degree order."""
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


################################################################
def evaluate(polynomial: Polynomial, x: int) -> int:
    """Evaluate the polynomial by Horner's rule."""
    answer = 0
    for coefficient in reversed(polynomial):
        answer = answer * x + coefficient
    return answer


################################################################
def derivative(polynomial: Polynomial) -> Polynomial:
    """Form the formal derivative in ascending degree order."""
    return trim([i * polynomial[i] for i in range(1, len(polynomial))] or [0])


################################################################
def bareiss(matrix: list[list[int]]) -> int:
    """Integer determinant, with exact-division assertions and row pivoting."""
    size = len(matrix)
    assert all(len(row) == size for row in matrix)
    if size == 0:
        return 1
    work = [list(row) for row in matrix]
    sign, previous = 1, 1
    for column in range(size - 1):
        pivot_row = next(
            (row for row in range(column, size) if work[row][column] != 0), None
        )
        if pivot_row is None:
            return 0
        if pivot_row != column:
            work[pivot_row], work[column] = work[column], work[pivot_row]
            sign = -sign
        pivot = work[column][column]
        for row in range(column + 1, size):
            for target in range(column + 1, size):
                numerator = (
                    pivot * work[row][target] - work[row][column] * work[column][target]
                )
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                work[row][target] = quotient
            work[row][column] = 0
        previous = pivot
    return sign * work[-1][-1]


################################################################
def leibniz(matrix: list[list[int]]) -> int:
    """Sum signed permutation products for a small determinant."""
    size = len(matrix)
    answer = 0
    for permutation in permutations(range(size)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(size)
            for j in range(i + 1, size)
        )
        term = -1 if inversions % 2 else 1
        for row, column in enumerate(permutation):
            term *= matrix[row][column]
        answer += term
    return answer


################################################################
def resultant(left: Sequence[int], right: Sequence[int]) -> int:
    """Compute the resultant from the Sylvester determinant."""
    m, n = len(left) - 1, len(right) - 1
    if m == 0:
        constant_power: int = left[0] ** n
        return constant_power
    if n == 0:
        constant_power = right[0] ** m
        return constant_power
    left, right = list(reversed(left)), list(reversed(right))
    matrix = []
    for shift in range(n):
        matrix.append([0] * shift + left + [0] * (n - shift - 1))
    for shift in range(m):
        matrix.append([0] * shift + right + [0] * (m - shift - 1))
    return bareiss(matrix)


################################################################
def discriminant(polynomial: Polynomial) -> int:
    """Recover the discriminant from the derivative resultant."""
    degree = len(polynomial) - 1
    numerator: int = (-1) ** (degree * (degree - 1) // 2)
    numerator *= resultant(polynomial, derivative(polynomial))
    answer, remainder = divmod(numerator, polynomial[-1])
    assert remainder == 0
    return answer


################################################################
def prime_divisors(number: int) -> list[int]:
    """List the distinct prime divisors of a nonzero integer."""
    number = abs(number)
    assert number != 0
    answer = []
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            answer.append(divisor)
            while number % divisor == 0:
                number //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if number > 1:
        answer.append(number)
    return answer


################################################################
def valuation(number: int, prime: int) -> int:
    """Count factors of the specified prime in a nonzero integer."""
    assert number != 0
    number = abs(number)
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


################################################################
def make_family(name: str, content: int, factors: Sequence[Factor]) -> Family:
    """Expand factors and record the primes affecting root separation."""
    polynomial: Polynomial
    squarefree: Polynomial
    polynomial, squarefree = (content,), (1,)
    for factor, multiplicity in factors:
        factor = tuple(factor)
        squarefree = multiply(squarefree, factor)
        for _ in range(multiplicity):
            polynomial = multiply(polynomial, factor)
    resultants = [
        resultant(left[0], right[0]) for left, right in combinations(factors, 2)
    ]
    assert all(value != 0 for value in resultants)
    disc = discriminant(squarefree)
    assert disc != 0
    return {
        "name": name,
        "content": content,
        "factors": factors,
        "coefficients_low_to_high": polynomial,
        "degree": len(polynomial) - 1,
        "leading_coefficient": polynomial[-1],
        "squarefree_coefficients_low_to_high": squarefree,
        "squarefree_discriminant": disc,
        "pair_resultants": resultants,
        "leading_bad_primes": prime_divisors(polynomial[-1]),
        "resultant_bad_primes": sorted(
            {p for value in resultants for p in prime_divisors(value)}
        ),
        "squarefree_degree": len(squarefree) - 1,
    }


# --- Configuration --- #

FAMILIES = [
    make_family("quadratic_two_roots", 1, [((-1, 1), 1), ((1, 1), 1)]),
    make_family("cubic_repeated_root", 1, [((-1, 1), 2), ((2, 1), 1)]),
    make_family("quintic_repeated_quadratic", 1, [((1, 0, 1), 2), ((-2, 1), 1)]),
    make_family("negative_nonmonic_content", -6, [((1, 2), 2), ((-1, 3), 1)]),
    make_family(
        "quartic_content", 12, [((-1, 1), 1), ((1, 1), 1), ((-2, 1), 1), ((2, 1), 1)]
    ),
    make_family("nonmonic_quintic", 10, [((-2, 3), 3), ((1, 0, 1), 1)]),
    make_family(
        "degree_six_repeated_roots", -5, [((-1, 1), 2), ((1, 1), 2), ((-3, 1), 2)]
    ),
    make_family("pure_linear_power_degenerate", -12, [((-1, 2), 5)]),
    make_family("degree_seven_mixed_multiplicities", 1, [((1, 1, 1), 2), ((1, 2), 3)]),
    make_family(
        "degree_eight_repeated_quadratics", 14, [((-2, 0, 1), 2), ((1, 0, 1), 2)]
    ),
    make_family("primitive_nonmonic_quadratic", 1, [((2, 1, 2), 1)]),
    make_family("quartic_single_squarefree_factor", 1, [((1, 1, 0, 0, 1), 1)]),
]

MODULI = (
    1,
    2,
    3,
    4,
    5,
    6,
    8,
    9,
    10,
    12,
    16,
    18,
    24,
    25,
    27,
    30,
    36,
    40,
    45,
    49,
    60,
    72,
    81,
    100,
    120,
    125,
    144,
    210,
    225,
    343,
    360,
    420,
    840,
    1024,
)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)
EXPONENTS = (0, 1, 2, 3, 4, 7)
COFACTORS = (1, 4, 6, 12, 25, 36, 60, 100, 120, 210, 420)


################################################################
def determinant_data(
    polynomial: Polynomial, points: list[int]
) -> tuple[int, int, int, list[int]]:
    """Check the evaluation determinant against the Vandermonde product."""
    k, degree = len(points), len(polynomial) - 1
    assert len(set(points)) == k
    values = [evaluate(polynomial, x) for x in points]
    matrix = [
        [x ** (column % degree) * value ** (column // degree) for column in range(k)]
        for x, value in zip(points, values, strict=False)
    ]
    determinant = bareiss(matrix)
    vandermonde = 1
    for i, j in combinations(range(k), 2):
        vandermonde *= points[j] - points[i]
    floor_sum = sum(column // degree for column in range(k))
    assert determinant == polynomial[-1] ** floor_sum * vandermonde
    assert determinant != 0
    return determinant, vandermonde, floor_sum, values


################################################################
def check_modulus(
    polynomial: Polynomial, points: list[int], modulus: int
) -> tuple[int, int, int]:
    """Check root congruences and divide out the prescribed modulus power."""
    determinant, vandermonde, floor_sum, values = determinant_data(polynomial, points)
    assert modulus >= 1
    assert all(value % modulus == 0 for value in values)
    quotient, remainder = divmod(determinant, modulus**floor_sum)
    assert remainder == 0
    assert quotient != 0
    return quotient, vandermonde, floor_sum


################################################################
def test_determinant_engine(rng: Random) -> int:
    """Compare elimination to the signed permutation sum on small matrices."""
    cases = 0
    for size in range(6):
        for _ in range(12):
            matrix = [[rng.randint(-3, 3) for _ in range(size)] for _ in range(size)]
            assert bareiss(matrix) == leibniz(matrix)
            cases += 1
    for matrix in (
        [[0, 1], [1, 0]],
        [[0, 1, 2], [0, 2, 4], [1, 0, 1]],
        [[0, 0], [0, 0]],
    ):
        assert bareiss(matrix) == leibniz(matrix)
        cases += 1
    return cases


################################################################
def test_general_determinants(rng: Random) -> dict[str, int]:
    """Test the determinant identity on arbitrary point sets."""
    counts: Counter[str] = Counter()
    for family in FAMILIES:
        polynomial, degree = family["coefficients_low_to_high"], family["degree"]
        for k in range(2 * degree + 4):
            samples = [
                list(range(k)),
                [-k + 2 * i for i in range(k)],
                list(reversed(range(k))),
                rng.sample(range(-40, 41), k),
            ]
            for points in samples:
                determinant, _, floor_sum, values = determinant_data(polynomial, points)
                counts["evaluation_identities"] += 1
                counts["negative_determinants"] += determinant < 0
                counts["identities_with_zero_P_value"] += 0 in values
                common = reduce(gcd, map(abs, values), 0)
                moduli = (
                    {1, 6, 60}
                    if common == 0
                    else {1, common, gcd(common, 60), gcd(common, 840)}
                )
                for modulus in moduli:
                    assert determinant % (modulus**floor_sum) == 0
                    counts["gcd_modulus_divisibilities"] += 1
    return dict(counts)


################################################################
def test_congruence_determinants() -> dict[str, object]:
    """Check root samples including bad leading and resultant primes."""
    counts: Counter[str] = Counter()
    coverage = {}
    for family in FAMILIES:
        polynomial, degree = family["coefficients_low_to_high"], family["degree"]
        seen_leading, seen_resultant = set(), set()
        for modulus in MODULI:
            roots = [
                x for x in range(modulus) if evaluate(polynomial, x) % modulus == 0
            ]
            counts["polynomial_modulus_pairs"] += 1
            counts["residues_enumerated"] += modulus
            if not roots:
                counts["rootless_moduli"] += 1
                continue
            for k in (2, degree + 1, 2 * degree + 2):
                samples = [
                    [
                        roots[i % len(roots)] + modulus * (i // len(roots) - 2)
                        for i in range(k)
                    ],
                    [roots[0] + modulus * (i - k // 2) for i in range(k)],
                ]
                for points in samples:
                    _, _, floor_sum = check_modulus(polynomial, points, modulus)
                    counts["determinant_and_divisibility_checks"] += 1
                    if floor_sum > 0:
                        leading = {
                            p for p in family["leading_bad_primes"] if modulus % p == 0
                        }
                        resultants = {
                            p
                            for p in family["resultant_bad_primes"]
                            if modulus % p == 0
                        }
                        seen_leading.update(leading)
                        seen_resultant.update(resultants)
                        counts["positive_J_with_leading_bad_prime_in_M"] += bool(
                            leading
                        )
                        counts["positive_J_with_resultant_bad_prime_in_M"] += bool(
                            resultants
                        )
        coverage[family["name"]] = {
            "leading_bad_primes_retained": sorted(seen_leading),
            "resultant_bad_primes_retained": sorted(seen_resultant),
        }
    assert counts["positive_J_with_leading_bad_prime_in_M"] > 0
    assert counts["positive_J_with_resultant_bad_prime_in_M"] > 0
    return {"counts": dict(counts), "bad_prime_coverage": coverage}


################################################################
def lift_root(factor: Polynomial, root: int, prime: int, precision: int) -> int:
    """Lift a simple root one base-prime digit at a time."""
    residue, modulus = root, prime
    for _ in range(1, precision):
        candidates = [
            residue + t * modulus
            for t in range(prime)
            if evaluate(factor, residue + t * modulus) % (modulus * prime) == 0
        ]
        assert len(candidates) == 1
        residue, modulus = candidates[0], modulus * prime
    return residue


################################################################
def root_class(family: Family, prime: int, root: int) -> Factor:
    """Identify the unique factor owning a root and its multiplicity."""
    owners = [
        (factor, e)
        for factor, e in family["factors"]
        if evaluate(factor, root) % prime == 0
    ]
    assert len(owners) == 1
    factor, multiplicity = owners[0]
    assert evaluate(derivative(factor), root) % prime != 0
    return factor, multiplicity


################################################################
def packing_integer_comparisons(
    degree: int,
    leading: int,
    k: int,
    e: int,
    exponent: int,
    prime: int,
    modulus: int,
    bound: int,
    j: int,
) -> None:
    """P1 raised to e*T; P2 raised to r*e*(k-1)."""
    t = k * (k - 1) // 2
    assert t - e * j >= 0
    p1_left = bound ** (e * t) * abs(leading) ** (e * j)
    p1_right = modulus ** (e * j) * prime ** ((t - e * j) * exponent)
    assert p1_left >= p1_right
    m_exponent = e * (k - degree)
    p2_left = prime ** ((degree - e) * (k - 1) * exponent)
    p2_left *= modulus ** max(m_exponent, 0)
    p2_right = bound ** (degree * e * (k - 1))
    p2_right *= abs(leading) ** (e * (k - 1))
    p2_right *= modulus ** max(-m_exponent, 0)
    assert p2_left <= p2_right


################################################################
def test_good_prime_quotients() -> dict[str, dict[str, int]]:
    """Verify the extra valuation and packing bounds at good primes."""
    counts: Counter[str] = Counter()
    by_family: Counter[str] = Counter()
    for family in FAMILIES:
        polynomial, degree = family["coefficients_low_to_high"], family["degree"]
        for prime in PRIMES:
            if (
                family["leading_coefficient"] * family["squarefree_discriminant"]
            ) % prime == 0:
                counts["bad_extra_prime_pairs_skipped"] += 1
                continue
            roots = [
                x
                for x in range(prime)
                if evaluate(family["squarefree_coefficients_low_to_high"], x) % prime
                == 0
            ]
            counts["good_polynomial_prime_pairs"] += 1
            if not roots:
                assert all(evaluate(polynomial, x) % prime for x in range(prime))
                counts["good_rootless_prime_pairs"] += 1
                continue
            choices = []
            for cofactor in COFACTORS:
                if cofactor % prime == 0:
                    continue
                first = next(
                    (
                        x
                        for x in range(cofactor)
                        if evaluate(polynomial, x) % cofactor == 0
                    ),
                    None,
                )
                if first is not None:
                    choices.append((cofactor, first))
            cofactor, other_root = max(choices)
            for root in roots:
                factor, e = root_class(family, prime, root)
                counts["good_root_classes"] += 1
                for exponent in EXPONENTS:
                    precision = max(1, (exponent + e - 1) // e)
                    residue = lift_root(factor, root, prime, precision)
                    local_modulus = prime**precision
                    if cofactor > 1:
                        residue += local_modulus * (
                            ((other_root - residue) * pow(local_modulus, -1, cofactor))
                            % cofactor
                        )
                    stride = local_modulus * cofactor
                    modulus = prime**exponent * cofactor
                    assert valuation(modulus, prime) == exponent
                    for k in (2, degree + 1, 2 * degree + 1):
                        points = [residue + stride * (i - k // 2) for i in range(k)]
                        assert all(x % prime == root for x in points)
                        quotient, vandermonde, j = check_modulus(
                            polynomial, points, modulus
                        )
                        t = k * (k - 1) // 2
                        extra = t * ((exponent + e - 1) // e) - j * exponent
                        assert extra >= 0
                        assert valuation(quotient, prime) >= extra
                        assert (
                            valuation(quotient, prime)
                            == valuation(vandermonde, prime) - j * exponent
                        )
                        if exponent:
                            assert all(
                                (x - y) % (prime ** ((exponent + e - 1) // e)) == 0
                                for x, y in combinations(points, 2)
                            )
                        bound = max(points) - min(points)
                        packing_integer_comparisons(
                            degree,
                            polynomial[-1],
                            k,
                            e,
                            exponent,
                            prime,
                            modulus,
                            bound,
                            j,
                        )
                        counts["P3_P4_and_integer_P1_P2_checks"] += 1
                        counts["E_zero_checks"] += exponent == 0
                        counts["repeated_root_checks"] += e > 1
                        counts["degenerate_e_equals_degree_checks"] += e == degree
                        counts["positive_extra_exponent_checks"] += extra > 0
                        counts["exact_extra_exponent_equalities"] += (
                            valuation(quotient, prime) == extra
                        )
                        by_family[family["name"]] += 1
    return {"counts": dict(counts), "checks_by_family": dict(by_family)}


################################################################
def test_exhaustive_root_classes() -> dict[str, int]:
    """Enumerate roots modulo small prime powers and compare lifts."""
    counts: Counter[str] = Counter()
    for family in FAMILIES:
        polynomial = family["coefficients_low_to_high"]
        for prime in (2, 3, 5, 7):
            if (
                family["leading_coefficient"]
                * family["squarefree_discriminant"]
                % prime
                == 0
            ):
                continue
            for exponent in range(1, 5):
                modulus = prime**exponent
                classes: dict[int, list[int]] = {}
                for x in range(modulus):
                    counts["residues_enumerated"] += 1
                    if evaluate(polynomial, x) % modulus == 0:
                        classes.setdefault(x % prime, []).append(x)
                        counts["polynomial_roots_enumerated"] += 1
                counts["polynomial_prime_exponent_cases"] += 1
                for root, points in classes.items():
                    _, e = root_class(family, prime, root)
                    required = prime ** ((exponent + e - 1) // e)
                    assert all((x - points[0]) % required == 0 for x in points)
                    counts["root_classes_checked"] += 1
                    counts["pair_congruences_certified_by_common_representative"] += (
                        len(points) * (len(points) - 1) // 2
                    )
    return dict(counts)


################################################################
def test_floor_identities() -> dict[str, int]:
    """Check the two floor-sum formulas and error bounds on the grid."""
    counts: Counter[str] = Counter()
    for degree in range(1, 129):
        j = 0
        for k in range(4097):
            q, u = divmod(k, degree)
            assert j == degree * q * (q - 1) // 2 + q * u
            assert 2 * degree * j == k * (k - degree) + u * (degree - u)
            counts["D2_checks"] += 1
            if k >= 2:
                t = k * (k - 1) // 2
                assert 0 <= degree * j <= t
                assert (t - degree * j) * (k - 1) <= (degree - 1) * t
                counts["D3_checks"] += 1
                if 2 <= degree <= 20 and k <= 1000:
                    counts["author_recorded_floor_subrange_checks"] += 1
            j += k // degree
    return {
        "degree_min": 1,
        "degree_max": 128,
        "k_min": 0,
        "k_max": 4096,
        **dict(counts),
    }


################################################################
def test_recorded_fifty_six_cases() -> dict[str, object]:
    """Replay the stated finite inputs by a literal ascending integer scan."""
    specifications = (
        (
            "recorded_quadratic",
            1,
            [((-1, 1), 1), ((1, 1), 1)],
            10800,
            5,
            ((1, 1), (4, 1)),
        ),
        (
            "recorded_repeated_cubic",
            6,
            [((-1, 1), 2), ((2, 1), 1)],
            5400,
            5,
            ((1, 2), (3, 1)),
        ),
        (
            "recorded_negative_quintic",
            -10,
            [((1, 2), 3), ((-3, 1), 2)],
            34848,
            11,
            ((5, 3), (3, 2)),
        ),
        (
            "recorded_nonmonic_cubic",
            1,
            [((2, 3), 2), ((-7, 5), 1)],
            28224,
            7,
            ((4, 2), (0, 1)),
        ),
    )
    classes, checks = [], 0
    for name, content, factors, modulus, prime, roots in specifications:
        family = make_family(name, content, factors)
        polynomial, degree = family["coefficients_low_to_high"], family["degree"]
        assert family["leading_coefficient"] * family["squarefree_discriminant"] % prime
        exponent = valuation(modulus, prime)
        for root, e in roots:
            assert root_class(family, prime, root)[1] == e
            points, scanned = [], 0
            for x in range(-modulus, 2 * modulus + 1):
                scanned += 1
                if x % prime == root and evaluate(polynomial, x) % modulus == 0:
                    points.append(x)
                    if len(points) == 8:
                        break
            assert len(points) == 8
            actual_exponents, required_exponents = [], []
            for k in range(2, 9):
                prefix = points[:k]
                quotient, _, j = check_modulus(polynomial, prefix, modulus)
                t = k * (k - 1) // 2
                required = t * ((exponent + e - 1) // e) - j * exponent
                actual = valuation(quotient, prime)
                assert required >= 0
                assert actual >= required
                assert all(
                    (x - y) % (prime ** ((exponent + e - 1) // e)) == 0
                    for x, y in combinations(prefix, 2)
                )
                packing_integer_comparisons(
                    degree,
                    polynomial[-1],
                    k,
                    e,
                    exponent,
                    prime,
                    modulus,
                    max(prefix) - min(prefix),
                    j,
                )
                actual_exponents.append(actual)
                required_exponents.append(required)
                checks += 1
            classes.append(
                {
                    "family": name,
                    "P_low_to_high": polynomial,
                    "M": modulus,
                    "p": prime,
                    "E": exponent,
                    "root_class": root,
                    "e": e,
                    "first_eight_roots": points,
                    "integer_scan_start": -modulus,
                    "integers_scanned": scanned,
                    "prefix_k": list(range(2, 9)),
                    "actual_quotient_p_valuations": actual_exponents,
                    "required_extra_p_exponents": required_exponents,
                }
            )
    assert checks == 56
    return {"status": "passed", "checks": checks, "classes": classes}


################################################################
def invalid_controls() -> dict[str, object]:
    """Confirm counterexamples to weakened hypotheses and altered bounds."""
    report: dict[str, object] = {}
    polynomial: Polynomial
    polynomial, points, modulus = (0, -2, 2), [0, 1, 2], 4
    quotient, vandermonde, j = check_modulus(polynomial, points, modulus)
    assert vandermonde % (modulus**j) != 0
    report["dropping_a_power_fails"] = {
        "P_low_to_high": polynomial,
        "x": points,
        "M": modulus,
        "a": 2,
        "J": j,
        "D": vandermonde,
        "U": quotient,
        "false_claim": "M^J divides D",
        "status": "counterexample confirmed",
    }

    for label, polynomial, points, modulus, prime, e in (
        ("bad_discriminant_prime", (0, -2, 1), [4, 6], 8, 2, 1),
        ("bad_leading_content_prime", (0, -2, 2), [2, 4], 4, 2, 1),
        ("ignoring_repeated_root_multiplicity", (2, -3, 0, 1), [26, 51], 125, 5, 1),
    ):
        quotient, vandermonde, j = check_modulus(polynomial, points, modulus)
        exponent, t = valuation(modulus, prime), len(points) * (len(points) - 1) // 2
        claimed = t * ((exponent + e - 1) // e) - j * exponent
        actual = valuation(quotient, prime)
        assert actual < claimed
        report[label] = {
            "P_low_to_high": polynomial,
            "x": points,
            "M": modulus,
            "p": prime,
            "E": exponent,
            "wrong_e": e,
            "D": vandermonde,
            "U": quotient,
            "false_extra_exponent": claimed,
            "actual_extra_exponent": actual,
            "status": "counterexample confirmed",
        }

    polynomial, points, modulus, prime = (0, -1, 1), [0, 3, 6], 6, 3
    quotient, vandermonde, j = check_modulus(polynomial, points, modulus)
    actual = valuation(quotient, prime)
    assert actual == 2 < 3
    report["double_counting_p_power_fails"] = {
        "P_low_to_high": polynomial,
        "x": points,
        "M": modulus,
        "p": prime,
        "E": 1,
        "e": 1,
        "T": 3,
        "J": j,
        "D": vandermonde,
        "U": quotient,
        "correct_extra_exponent": 2,
        "false_full_local_exponent": 3,
        "actual_extra_exponent": actual,
        "status": "counterexample confirmed",
    }

    polynomial, points, modulus, prime = (0, -25, 25), [0, 3, 6], 150, 3
    quotient, vandermonde, j = check_modulus(polynomial, points, modulus)
    packing_integer_comparisons(2, 25, 3, 1, 1, prime, modulus, 6, j)
    assert 3**2 * 150 == 1350 > 6**4 == 1296
    assert 6**3 < 150 * 3**2
    report["missing_leading_coefficient_log_terms"] = {
        "P_low_to_high": polynomial,
        "x": points,
        "M": modulus,
        "a": 25,
        "p": prime,
        "squarefree_discriminant": 1,
        "E": 1,
        "e": 1,
        "k": 3,
        "T": 3,
        "J": j,
        "D": vandermonde,
        "U": quotient,
        "B": 6,
        "false_P1_without_negative_J_over_T_log_a": "216 >= 1350",
        "false_P2_without_positive_log_a_over_r": "1350 <= 1296",
        "corrected_P1_and_P2": "passed as integer inequalities",
        "status": "counterexample confirmed",
    }
    return report


# --- Entry point --- #


################################################################
def main() -> None:
    """Print deterministic replay results and negative controls as JSON."""
    rng = Random(20261210)
    report = {
        "status": "passed",
        "scope": "Independent finite arithmetic replay; no asymptotic proof verdict",
        "arithmetic": (
            "stdlib integers only; no floating point, logarithms, "
            "or author test imports"
        ),
        "inputs": {
            "random_seed": 20261210,
            "families": FAMILIES,
            "moduli": MODULI,
            "extra_primes": PRIMES,
            "extra_exponents": EXPONENTS,
            "cofactor_candidates": COFACTORS,
            "congruence_k_rule": "2, r+1, 2r+2",
            "extra_prime_k_rule": "2, r+1, 2r+1",
        },
        "bareiss_vs_leibniz_checks": test_determinant_engine(rng),
        "general_determinants": test_general_determinants(rng),
        "congruence_determinants": test_congruence_determinants(),
        "good_prime_quotients": test_good_prime_quotients(),
        "exhaustive_R4": test_exhaustive_root_classes(),
        "floor_identities": test_floor_identities(),
        "recorded_fifty_six_cases": test_recorded_fifty_six_cases(),
        "invalid_controls": invalid_controls(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
