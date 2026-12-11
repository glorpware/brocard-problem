#!/usr/bin/env python3
"""Finite exact replay of the Brown-packing arithmetic identities.

This is a mathematical regression check, not a search for Brown numbers. The
factorial examples are supplied explicitly: (4, 5), (5, 11), and (7, 71).
The separate polynomial sweep tests all integer root pairs in a stated box.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from math import factorial, gcd

# --- Configuration --- #

KNOWN_EXAMPLES = ((4, 5), (5, 11), (7, 71))


# --- Helpers --- #


################################################################
def divides(divisor: int, value: int) -> bool:
    """Test divisibility, allowing zero to divide only zero."""
    return value == 0 if divisor == 0 else value % divisor == 0


################################################################
def factor(value: int) -> dict[int, int]:
    """Map each prime divisor to its exponent in a positive integer."""
    assert value > 0
    result: dict[int, int] = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            result[p] = result.get(p, 0) + 1
            value //= p
        p = 3 if p == 2 else p + 2
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


################################################################
def valuation(value: int, prime: int) -> int:
    """Count factors of a prime in the absolute value of a nonzero integer."""
    assert value != 0
    value = abs(value)
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


################################################################
def code(root: int, modulus: int) -> dict[int, tuple[int, int]]:
    """Record the assignment of each prime-power block to a neighbor."""
    result: dict[int, tuple[int, int]] = {}
    for p, exponent in factor(modulus).items():
        q = p**exponent
        residue = root % q
        assert residue in (0, q - 1)
        result[p] = (q, int(residue != 0))
    return result


################################################################
def check_polynomial_pair(u: int, v: int, ratio: int) -> int:
    """Verify the squared gcd divisibility and return the linear term."""
    assert v * (v + 1) == ratio * u * (u + 1)
    common = gcd(u, v)
    linear = ratio * u - v
    assert linear == v * v - ratio * u * u
    assert divides(common * common, linear)
    if ratio > 1 and u != 0:
        assert linear != 0
    return linear


################################################################
def polynomial_sweep(radius: int) -> tuple[int, str]:
    """Check integral ratios on the signed grid and hash the results."""
    digest = hashlib.sha256()
    count = 0
    for u in range(-radius, radius + 1):
        left = u * (u + 1)
        for v in range(-radius, radius + 1):
            right = v * (v + 1)
            ratios: range | tuple[int, ...]
            if left == 0:
                ratios = range(-3, 4) if right == 0 else ()
            elif right % left == 0:
                ratios = (right // left,)
            else:
                ratios = ()
            for ratio in ratios:
                linear = check_polynomial_pair(u, v, ratio)
                digest.update(f"{u},{v},{ratio},{gcd(u, v)},{linear}\n".encode())
                count += 1
    return count, digest.hexdigest()


################################################################
def factorial_replay() -> dict[str, object]:
    """Check block agreements and complementary assignments on known roots."""
    count = 0
    complementary_count = 0
    collision_rows: list[dict[str, int]] = []
    digest = hashlib.sha256()
    for n, m in KNOWN_EXAMPLES:
        assert m * m == factorial(n) + 1
        a = (m - 1) // 2
        for baseline in range(4, n + 1):
            modulus = factorial(baseline) // 4
            first, second = code(a, modulus), code(-a - 1, modulus)
            assert all(first[p][1] != second[p][1] for p in first)
            assert gcd(modulus, 2 * a + 1) == 1
            assert gcd(modulus, a + (-a - 1) + 1) == modulus
            complementary_count += 1
    for position, (i, mi) in enumerate(KNOWN_EXAMPLES):
        for j, mj in KNOWN_EXAMPLES[position + 1 :]:
            ratio = factorial(j) // factorial(i)
            minimum_modulus = factorial(i) // 4
            a, b = (mi - 1) // 2, (mj - 1) // 2
            f, h = ratio * a - b, ratio * a + b + 1
            assert f > 0
            assert f * h == ratio * (ratio - 1) * a * a
            assert (f + ratio - 1) * (h + ratio - 1) == (
                ratio * (ratio - 1) * (a + 1) ** 2
            )
            for baseline in range(4, i + 1):
                modulus = factorial(baseline) // 4
                for u in (a, -a - 1):
                    for v in (b, -b - 1):
                        linear = check_polynomial_pair(u, v, ratio)
                        assert u != v
                        first, second = code(u, modulus), code(v, modulus)
                        agreement = 1
                        cells = [1, 1, 1, 1]
                        for p, (q, bit) in first.items():
                            other = second[p][1]
                            cells[2 * bit + other] *= q
                            if bit == other:
                                agreement *= q
                        disagreement = modulus // agreement
                        assert agreement == gcd(modulus, u - v)
                        assert disagreement == gcd(modulus, u + v + 1)
                        assert agreement <= abs(u - v)
                        assert disagreement <= abs(u + v + 1)
                        assert cells[0] * cells[1] * cells[2] * cells[3] == modulus
                        targets = (
                            ratio * u - v,
                            ratio * u + v + 1,
                            ratio * (u + 1) + v,
                            ratio * (u + 1) - (v + 1),
                        )
                        for cell, target in zip(cells, targets, strict=False):
                            assert target != 0
                            assert divides(cell * cell, target)
                            assert cell * cell <= abs(target)
                        common = gcd(u, v)
                        extra = 1
                        for p, exponent in factor(common).items():
                            assert exponent == valuation(minimum_modulus, p)
                            increment = valuation(ratio, p)
                            extra *= p**increment
                            if increment:
                                assert valuation(linear, p) == 2 * exponent + increment
                        assert divides(common * common * extra, linear)
                        if agreement == modulus:
                            collision_rows.append(
                                {"N": baseline, "i": i, "j": j, "u": u, "v": v}
                            )
                        digest.update(
                            f"{baseline},{i},{j},{u},{v},{agreement},{disagreement},{cells}\n".encode()
                        )
                        count += 1
    assert {"N": 5, "i": 5, "j": 7, "u": 5, "v": 35} in collision_rows
    return {
        "given_examples": KNOWN_EXAMPLES,
        "signed_pair_baseline_cases": count,
        "same_index_complement_cases": complementary_count,
        "encoded_row_collisions": collision_rows,
        "signed_pair_sha256": digest.hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the arithmetic replay for the requested grid radius."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--polynomial-radius", type=int, default=200)
    args = parser.parse_args()
    if args.polynomial_radius < 2:
        parser.error("--polynomial-radius must be at least 2")
    count, digest = polynomial_sweep(args.polynomial_radius)
    result = {
        "schema": "brown-arithmetic-finite-replay-v1",
        "purpose": "Identity regression only; no Brown-number search coverage claimed.",
        "polynomial_root_box": [-args.polynomial_radius, args.polynomial_radius],
        "zero_product_ratios": [-3, 3],
        "polynomial_cases": count,
        "polynomial_sha256": digest,
        "factorial": factorial_replay(),
        "status": "all assertions passed",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
