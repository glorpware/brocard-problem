#!/usr/bin/env python3
"""Independent exact arithmetic checks for the 2026-12-10 hostile review.

Finite checks support the review; they do not prove the asymptotic statements.
Only Python's standard library is used.
"""

# --- Imports --- #
import itertools
import json
import math
import random
from fractions import Fraction

# --- Helpers --- #


################################################################
def evaluate(coefficients: list[int], x: int) -> int:
    """Evaluate a polynomial stored in increasing degree order."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * x + coefficient
    return result


################################################################
def multiply(left: list[int], right: list[int]) -> list[int]:
    """Convolve integer coefficient lists."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


################################################################
def polynomial(content: int, factors: list[tuple[list[int], int]]) -> list[int]:
    """Expand the given factors with their content and multiplicities."""
    result = [content]
    for factor, exponent in factors:
        for _ in range(exponent):
            result = multiply(result, factor)
    return result


################################################################
def valuation(n: int, p: int) -> int:
    """Count factors of p in the absolute value of n."""
    assert n != 0
    n = abs(n)
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


################################################################
def prime_powers(n: int) -> list[tuple[int, int]]:
    """Pair each prime divisor with its full power dividing n."""
    result = []
    p = 2
    while p * p <= n:
        power = 1
        while n % p == 0:
            n //= p
            power *= p
        if power > 1:
            result.append((p, power))
        p += 1
    if n > 1:
        result.append((n, n))
    return result


################################################################
def bareiss(matrix: list[list[int]]) -> int:
    """Compute the determinant by fraction-free elimination."""
    matrix = [row[:] for row in matrix]
    dimension = len(matrix)
    denominator, sign = 1, 1
    for j in range(dimension - 1):
        pivot = next((i for i in range(j, dimension) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[pivot], matrix[j] = matrix[j], matrix[pivot]
            sign = -sign
        value = matrix[j][j]
        for i in range(j + 1, dimension):
            for t in range(j + 1, dimension):
                numerator = matrix[i][t] * value - matrix[i][j] * matrix[j][t]
                assert numerator % denominator == 0
                matrix[i][t] = numerator // denominator
            matrix[i][j] = 0
        denominator = value
    return sign * matrix[-1][-1]


################################################################
def determinant_data(
    coefficients: list[int], points: list[int], modulus: int
) -> tuple[int, int, int, int]:
    """Check the Vandermonde identity and exact modulus divisibility."""
    degree = len(coefficients) - 1
    leading = coefficients[-1]
    k = len(points)
    total = k * (k - 1) // 2
    floors = sum(j // degree for j in range(k))
    vandermonde = math.prod(y - x for x, y in itertools.combinations(points, 2))
    matrix = [
        [
            x ** (j % degree) * evaluate(coefficients, x) ** (j // degree)
            for j in range(k)
        ]
        for x in points
    ]
    determinant = bareiss(matrix)
    assert determinant == leading**floors * vandermonde != 0
    assert determinant % modulus**floors == 0
    return floors, total, vandermonde, determinant // modulus**floors


# --- Entry point --- #


################################################################
def main() -> None:
    """Replay the determinant, lifting, CRT and weighted sign controls."""
    counts: dict[str, int | float | dict[str, float]] = {}
    randomizer = random.Random(20261210)
    floor_checks = 0
    for degree in range(2, 33):
        for k in range(2, 257):
            q, u = divmod(k, degree)
            floors = sum(j // degree for j in range(k))
            total = k * (k - 1) // 2
            assert floors == degree * q * (q - 1) // 2 + q * u
            assert 2 * degree * floors == k * (k - degree) + u * (degree - u)
            epsilon = Fraction(1, degree) - Fraction(floors, total)
            assert 0 <= epsilon <= Fraction(degree - 1, degree * (k - 1))
            floor_checks += 1
    counts["floor_sum_cases"] = floor_checks

    # Every tuple consists of content, primitive squarefree factors with
    # multiplicities, and a good prime checked independently below.
    cases = [
        (1, [([0, 1], 1), ([-1, 1], 1)], 2),
        (6, [([-1, 2], 2), ([1, 3], 1)], 7),
        (-3, [([1, 0, 1], 2), ([-2, 1], 1)], 13),
        (-2, [([1, 1], 3), ([-1, 1], 2)], 3),
        (10, [([0, 1], 4), ([-1, 1], 1)], 3),
        (6, [([1, 0, 1], 2)], 5),
        (5, [([1, 2], 1), ([-1, 3], 1)], 7),
        (-6, [([1, 1, 1], 1)], 7),
        (1, [([0, 1], 1), ([-2, 1], 1)], 3),
        (2, [([0, 1], 1), ([-1, 1], 1)], 3),
    ]
    moduli = [
        1,
        2,
        3,
        4,
        6,
        8,
        9,
        12,
        16,
        18,
        24,
        25,
        30,
        36,
        40,
        49,
        60,
        64,
        72,
        81,
        100,
        125,
        144,
        169,
        210,
    ]
    determinant_checks = bad_leading_checks = local_checks = zero_value_checks = 0
    for content, factors, p in cases:
        coefficients = polynomial(content, factors)
        degree = len(coefficients) - 1
        leading = coefficients[-1]
        assert leading % p
        root_data = []
        for residue in range(p):
            hit = [
                (factor, exponent)
                for factor, exponent in factors
                if evaluate(factor, residue) % p == 0
            ]
            assert len(hit) <= 1
            if hit:
                factor, exponent = hit[0]
                derivative = [i * factor[i] for i in range(1, len(factor))]
                assert evaluate(derivative, residue) % p
                root_data.append((residue, factor, exponent))
        assert root_data
        for modulus in moduli:
            residues = [
                x for x in range(modulus) if evaluate(coefficients, x) % modulus == 0
            ]
            candidates = sorted(
                {x + t * modulus for x in residues for t in range(-2, 3)}
            )
            for k in range(2, min(10, len(candidates)) + 1):
                points = randomizer.sample(candidates, k)
                determinant_data(coefficients, points, modulus)
                determinant_checks += 1
                bad_leading_checks += math.gcd(modulus, leading) > 1
                zero_value_checks += any(evaluate(coefficients, x) == 0 for x in points)
        for residue, factor, exponent in root_data:
            for precision in range(1, 6):
                lift_depth = (precision + exponent - 1) // exponent
                lift, power = residue, p
                for _ in range(1, lift_depth):
                    valid = [
                        lift + t * power
                        for t in range(p)
                        if evaluate(factor, lift + t * power) % (p * power) == 0
                    ]
                    assert len(valid) == 1
                    lift, power = valid[0], power * p
                for cofactor in (1, 2, 3, 6, 10, 30):
                    if cofactor % p == 0:
                        continue
                    modulus = cofactor * p**precision
                    candidates = [
                        lift + t * power
                        for t in range(-60, 61)
                        if evaluate(coefficients, lift + t * power) % modulus == 0
                    ]
                    for k in (2, 3, 5, 8, degree + 2):
                        if len(candidates) < k:
                            continue
                        points = randomizer.sample(candidates, k)
                        floors, total, vandermonde, quotient = determinant_data(
                            coefficients, points, modulus
                        )
                        bound = max(points) - min(points)
                        extra = total * lift_depth - floors * precision
                        assert extra >= 0
                        assert quotient % p**extra == 0
                        assert valuation(vandermonde, p) >= total * lift_depth
                        # The strong integer form preceding the relaxed (P1).
                        assert (
                            abs(leading) ** floors * bound**total
                            >= modulus**floors * p**extra
                        )
                        # Exact integral form of corrected (P2), after clearing
                        # r*e*(k-1) from all logarithmic coefficients.
                        lhs = p ** ((degree - exponent) * (k - 1) * precision)
                        lhs *= modulus ** (exponent * max(k - degree, 0))
                        rhs = bound ** (degree * exponent * (k - 1))
                        rhs *= abs(leading) ** (exponent * (k - 1))
                        rhs *= modulus ** (exponent * max(degree - k, 0))
                        assert lhs <= rhs
                        local_checks += 1
    counts.update(
        determinant_cases=determinant_checks,
        determinant_cases_sharing_a_prime_with_leading_coefficient=bad_leading_checks,
        determinant_cases_including_a_zero_polynomial_value=zero_value_checks,
        strengthened_local_cases=local_checks,
    )

    # Regression examples: dropping the leading coefficient and asking for
    # simple-root precision on a repeated factor must both fail.
    coefficients = [0, -2, 2]
    floors, _, vandermonde, _ = determinant_data(coefficients, [2, 3, 4], 4)
    assert floors == 1
    assert vandermonde % 4 != 0
    assert 9 * 9 * 8 % 27 == 0
    assert 18 * 18 * 17 % 27 == 0
    assert (18 - 9) % 9 == 0
    assert (18 - 9) % 27 != 0

    pair_checks = 0
    for anchor in (4, 5, 8, 12, 16, 20, 24):
        modulus = math.factorial(anchor) // 4
        blocks = prime_powers(modulus)
        states = [(0, 1)]
        for prime, block in blocks:
            targets = (0,) if prime == 2 else (0, -1)
            states = [
                (
                    (x + current * (((target - x) * pow(current, -1, block)) % block))
                    % (current * block),
                    current * block,
                )
                for x, current in states
                for target in targets
            ]
        roots = [x if 2 * x <= modulus else x - modulus for x, _ in states]
        for x, y in itertools.combinations(roots, 2):
            agreement = math.prod(
                block for _, block in blocks if x % block == y % block
            )
            assert agreement == math.gcd(modulus, x - y)
            assert 1 <= agreement <= abs(x - y)
            pair_checks += 1
    counts["full_block_signed_crt_pairs"] = pair_checks

    signed_pair_checks = 0
    for i, j in itertools.combinations((4, 5, 7), 2):
        first = (math.isqrt(math.factorial(i) + 1) - 1) // 2
        second = (math.isqrt(math.factorial(j) + 1) - 1) // 2
        ratio = math.factorial(j) // math.factorial(i)
        for u, v in itertools.product((first, -first - 1), (second, -second - 1)):
            nonzero = ratio * u - v
            assert nonzero == v * v - ratio * u * u != 0
            assert nonzero % math.gcd(u, v) ** 2 == 0
            assert nonzero**2 <= 16 * ratio**2 * (math.factorial(i) // 4)
            signed_pair_checks += 1
    counts["four_sign_squared_gcd_pairs"] = signed_pair_checks

    # Exhaust all subsets of the 16 sign vectors with the first of five
    # coordinates fixed. All arithmetic here is integral.
    weights = (13, 7, 5, 3, 2)
    vectors = [(1, *tail) for tail in itertools.product((-1, 1), repeat=4)]
    pair_products = [
        [
            sum(w * a * b for w, a, b in zip(weights, x, y, strict=False))
            for y in vectors
        ]
        for x in vectors
    ]
    accepted = 0
    for mask in range(1, 1 << len(vectors)):
        subset = [j for j in range(len(vectors)) if mask >> j & 1]
        if len(subset) == 1:
            error = 0
        else:
            error = max(
                pair_products[i][j] for i, j in itertools.combinations(subset, 2)
            )
        if error < weights[0]:
            assert len(subset) * (weights[0] - error) <= sum(weights) - error
            accepted += 1
    counts["weighted_sign_subsets_examined"] = (1 << len(vectors)) - 1
    counts["weighted_sign_subsets_satisfying_E_less_than_W"] = accepted

    # Literal pre-correction display regressions.
    malformed_p1_lhs = 9 * math.log(2)
    malformed_p1_rhs = 128 * math.log(2) ** 2 / 9
    malformed_p2_lhs = math.log(2) / 2
    malformed_p2_rhs = math.log(4) - math.log(30) / 2
    assert malformed_p1_lhs < malformed_p1_rhs
    assert malformed_p2_lhs > malformed_p2_rhs
    counts["malformed_equation_regressions"] = {
        "P1_lhs": malformed_p1_lhs,
        "P1_rhs": malformed_p1_rhs,
        "P2_lhs": malformed_p2_lhs,
        "P2_rhs": malformed_p2_rhs,
    }
    c = math.log(2) + math.log(3) / 2
    counts["two_prime_cubic_coefficient_approximation"] = 8 / (3 * c * c)
    print(json.dumps(counts, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
