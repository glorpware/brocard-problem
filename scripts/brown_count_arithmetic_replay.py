#!/usr/bin/env python3
"""Exact finite replay of the Brown assignment arithmetic.

This is a regression check of identities proved in
docs/reviews/brown-count-arithmetic.md.  The abstract modular-root cases are
not Brown indices, and the finite Brown search does not prove a global claim.
Only Python's standard library is used.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from math import factorial, gcd, isqrt, prod

# --- Helpers --- #


################################################################
def prime_powers(value: int) -> list[tuple[int, int, int]]:
    """Return (prime, exponent, full prime power) by trial division."""
    result = []
    remaining = value
    prime = 2
    while prime * prime <= remaining:
        exponent = 0
        power = 1
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
            power *= prime
        if exponent:
            result.append((prime, exponent, power))
        prime += 1
    if remaining > 1:
        result.append((remaining, 1, remaining))
    return result


################################################################
def valuation(value: int, prime: int) -> int:
    """Count factors of a prime in a positive integer."""
    assert value > 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


################################################################
def assignments(root: int, blocks: list[tuple[int, int, int]]) -> tuple[int, ...]:
    """Encode which neighbor receives each prime-power block."""
    result = []
    for _, _, power in blocks:
        residue = root % power
        assert residue in (0, power - 1)
        result.append(0 if residue == 0 else 1)
    return tuple(result)


################################################################
def crt_roots(modulus: int, blocks: list[tuple[int, int, int]]) -> set[int]:
    """Construct roots from all binary assignments using the CRT formula."""
    result = set()
    for signs in itertools.product((0, 1), repeat=len(blocks)):
        residue = 0
        for sign, (_, _, power) in zip(signs, blocks, strict=True):
            cofactor = modulus // power
            residue += sign * (power - 1) * cofactor * pow(cofactor, -1, power)
        result.add(residue % modulus)
    return result


################################################################
def check_pair(
    modulus: int,
    blocks: list[tuple[int, int, int]],
    left: int,
    right: int,
) -> tuple[int, int, int, int, int]:
    """Check agreement and disagreement products against their gcds."""
    assert left != right
    assert left * (left + 1) % modulus == 0
    assert right * (right + 1) % modulus == 0
    left_bits = assignments(left, blocks)
    right_bits = assignments(right, blocks)
    agreement = prod(
        power
        for lbit, rbit, (_, _, power) in zip(left_bits, right_bits, blocks, strict=True)
        if lbit == rbit
    )
    disagreement = modulus // agreement
    difference = abs(left - right)
    total = abs(left + right + 1)
    assert agreement == gcd(modulus, difference)
    assert disagreement == gcd(modulus, total)
    assert gcd(agreement, disagreement) == 1
    assert difference % agreement == 0
    assert total % disagreement == 0
    assert agreement <= difference
    delta = abs(left * (left + 1) - right * (right + 1)) // modulus
    if delta == 0:
        assert left + right + 1 == 0
        assert agreement == 1
        return agreement, disagreement, delta, 1, modulus

    assert total > 0
    assert disagreement <= total
    a = difference // agreement
    b = total // disagreement
    assert a * b == delta
    assert gcd(a, disagreement) == 1
    assert gcd(b, agreement) == 1

    enhanced_agreement = 1
    enhanced_disagreement = 1
    smooth_delta = 1
    for lbit, rbit, (prime, exponent, _) in zip(
        left_bits, right_bits, blocks, strict=True
    ):
        extra_exponent = valuation(delta, prime)
        enhanced_power = prime ** (exponent + extra_exponent)
        smooth_delta *= prime**extra_exponent
        if lbit == rbit:
            enhanced_agreement *= enhanced_power
            assert valuation(difference, prime) == exponent + extra_exponent
            assert total % prime != 0
        else:
            enhanced_disagreement *= enhanced_power
            assert valuation(total, prime) == exponent + extra_exponent
            assert difference % prime != 0
    assert enhanced_agreement * enhanced_disagreement == modulus * smooth_delta
    assert difference % enhanced_agreement == 0
    assert total % enhanced_disagreement == 0
    residual_a = difference // enhanced_agreement
    residual_b = total // enhanced_disagreement
    assert residual_a * residual_b == delta // smooth_delta
    assert gcd(residual_a, modulus) == gcd(residual_b, modulus) == 1
    return agreement, disagreement, delta, enhanced_agreement, enhanced_disagreement


################################################################
def run(max_modulus: int, root_radius: int, brown_limit: int) -> dict[str, object]:
    """Compare CRT and enumerated roots and check the bounded Brown search."""
    assert max_modulus >= 2
    assert root_radius >= 1
    assert brown_limit >= 7
    digest = hashlib.sha256()
    abstract_pairs = 0
    abstract_antipodal_pairs = 0
    modular_roots = 0
    for modulus in range(2, max_modulus + 1):
        blocks = prime_powers(modulus)
        brute_residues = {
            root for root in range(modulus) if root * (root + 1) % modulus == 0
        }
        assert brute_residues == crt_roots(modulus, blocks)
        assert len(brute_residues) == 2 ** len(blocks)
        modular_roots += len(brute_residues)
        roots = [
            root
            for root in range(-root_radius, root_radius + 1)
            if root * (root + 1) % modulus == 0
        ]
        for left, right in itertools.combinations(roots, 2):
            outcome = check_pair(modulus, blocks, left, right)
            abstract_pairs += 1
            abstract_antipodal_pairs += outcome[2] == 0
            digest.update(f"{modulus}:{left}:{right}:{outcome}\n".encode())

    brown = []
    current_factorial = 1
    for index in range(brown_limit + 1):
        if index:
            current_factorial *= index
        square_root = isqrt(current_factorial + 1)
        if square_root * square_root == current_factorial + 1:
            brown.append((index, square_root))
    assert brown == [(4, 5), (5, 11), (7, 71)]

    brown_pairs = 0
    brown_antipodal_pairs = 0
    assignment_collisions = []
    for baseline in range(4, max(index for index, _ in brown) + 1):
        modulus = factorial(baseline) // 4
        blocks = prime_powers(modulus)
        rows = [
            (index, sign, (sign * square_root - 1) // 2)
            for index, square_root in brown
            if index >= baseline
            for sign in (-1, 1)
        ]
        for first, second in itertools.combinations(rows, 2):
            outcome = check_pair(modulus, blocks, first[2], second[2])
            brown_pairs += 1
            brown_antipodal_pairs += outcome[2] == 0
            if outcome[0] == modulus:
                assignment_collisions.append(
                    {"baseline": baseline, "first": first, "second": second}
                )
            digest.update(f"B:{baseline}:{first}:{second}:{outcome}\n".encode())

    assert len(assignment_collisions) == 4
    assert 2 * (2 + 1) % (factorial(5) // 4) != 0
    assert pow(5, 2, 8) == 1
    assert 5 % 8 not in (1, 7)
    return {
        "status": "all exact assertions passed",
        "inputs": {
            "max_modulus": max_modulus,
            "root_radius": root_radius,
            "brown_limit": brown_limit,
        },
        "abstract_crt_residues": modular_roots,
        "abstract_pairs": abstract_pairs,
        "abstract_antipodal_pairs": abstract_antipodal_pairs,
        "brown_solutions": brown,
        "brown_pairs": brown_pairs,
        "brown_antipodal_pairs": brown_antipodal_pairs,
        "assignment_collisions": assignment_collisions,
        "case_sha256": digest.hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the exact arithmetic replay for the selected bounds."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-modulus", type=int, default=160)
    parser.add_argument("--root-radius", type=int, default=160)
    parser.add_argument("--brown-limit", type=int, default=1000)
    arguments = parser.parse_args()
    print(json.dumps(run(**vars(arguments)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
