"""Primary exact A8.69 evidence using the existing composite forced-class lift.

Factorial regressions use sieve/Legendre valuations. The independently written
Newton verifier reads none of this implementation. Synthetic groups explicitly
concern NONFACTORIAL inputs and do not extend a factorial search range.
"""

from __future__ import annotations

import argparse
import json
from math import factorial, isqrt, prod
from pathlib import Path
from typing import Any

from cubic_linear_lift import SURVIVORS, cubic_product, factorial_mask, lift

DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[2] / "docs/data/A8-forced-residue-primary.json"
)


def small_factorization(value: int) -> list[tuple[int, int]]:
    """Factor a small positive integer using a prime sieve, not trial integers."""
    if value < 1:
        raise ValueError("a positive integer is required")
    bound = isqrt(value)
    sieve = bytearray(b"\x01") * (bound + 1)
    primes = []
    for candidate in range(2, bound + 1):
        if not sieve[candidate]:
            continue
        primes.append(candidate)
        for multiple in range(candidate * candidate, bound + 1, candidate):
            sieve[multiple] = 0
    blocks = []
    remaining = value
    for prime in primes:
        if prime * prime > remaining:
            break
        exponent = 0
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
        if exponent:
            blocks.append((prime, exponent))
    if remaining > 1:
        blocks.append((remaining, 1))
    assert prod(prime**exponent for prime, exponent in blocks) == value
    return blocks


def divisor_from_blocks(blocks: list[tuple[int, int]]) -> int:
    """Select precisely the full prime blocks used in A8.57."""
    return prod(p**e for p, e in blocks if p % 3 == 2 and e % 3 != 0)


def evidence() -> dict[str, Any]:
    """Produce the complete mathematical payload for cross-method comparison."""
    output: dict[str, Any] = {"survivors": []}
    for n in SURVIVORS:
        value = factorial(n) // 4
        divisor = factorial_mask(n)
        roots = []
        for depth in (1, 2, 3):
            modulus = divisor**depth
            residue = lift(value, divisor, depth)
            assert (cubic_product(residue) - value) % modulus == 0
            distance = min(residue, modulus - residue)
            roots.append(
                {
                    "depth": depth,
                    "root": str(residue),
                    "modulus": str(modulus),
                    "distance": str(distance),
                    "rejects": 7 * distance**6 > 8 * value,
                }
            )
        first = next(row["depth"] for row in roots if row["rejects"])
        assert first == (3 if n == 15 else 2)
        output["survivors"].append(
            {
                "n": n,
                "N": str(value),
                "D": str(divisor),
                "first_reject": first,
                "roots": roots,
            }
        )

    # NONFACTORIAL examples with arbitrarily prescribed depth in the theorem.
    # This finite replay checks only the fifteen indicated parameters.
    families = []
    for sign, depths in ((1, range(3, 10)), (-1, range(2, 10))):
        for depth in depths:
            exponent = 3 + 2 ** (depth - 2 if sign > 0 else 2 * depth - 2)
            coefficient = 26 if sign > 0 else 28
            value = coefficient * 3**exponent
            blocks = [*small_factorization(coefficient), (3, exponent)]
            assert prod(p**e for p, e in blocks) == value
            assert all(e % 3 != 0 for _, e in blocks)
            divisor = divisor_from_blocks(blocks)
            modulus = divisor**depth
            residue = lift(value, divisor, depth)
            assert residue == (sign * 3) % modulus
            distance = min(residue, modulus - residue)
            assert distance == 3
            assert 7 * distance**6 <= 8 * value
            families.append(
                {
                    "sign": sign,
                    "depth": depth,
                    "exponent_of_3": exponent,
                    "D": divisor,
                    "distance": distance,
                }
            )
    output["constant_distance_families"] = families

    # Fixed selected NONFACTORIAL inputs; the independent method rediscovers
    # their prime cofactors by scanning depth ranges and integer trial division.
    cases = ((1, 5), (1, 9), (1, 13), (-1, 2), (-1, 6), (-1, 8), (-1, 12))
    false_positives = []
    for sign, depth in cases:
        divisor = 2 if sign > 0 else 4
        modulus = divisor**depth
        value = cubic_product(sign * 3) + modulus
        blocks = small_factorization(value)
        assert divisor_from_blocks(blocks) == divisor
        assert len(blocks) == 2
        assert blocks[0][0] == 2
        assert all(e % 3 != 0 for _, e in blocks)
        prime, exponent = blocks[1]
        assert prime % 3 == 1
        assert exponent == 1
        assert value // divisor == prime
        residue = lift(value, divisor, depth)
        distance = min(residue, modulus - residue)
        assert distance == 3
        assert residue == (sign * 3) % modulus
        assert 7 * distance**6 <= 8 * value
        assert 7 * modulus**6 > 512 * value
        assert cubic_product(sign * distance) != value
        false_positives.append(
            {
                "sign": sign,
                "depth": depth,
                "N": value,
                "D": divisor,
                "M": modulus,
                "split_prime": prime,
                "root": residue,
                "distance": distance,
            }
        )
    output["unique_candidate_false_positives"] = false_positives

    value, divisor, depth = 16777972, 4, 13
    modulus = divisor**depth
    residue = lift(value, divisor, depth)
    distance = min(residue, modulus - residue)
    assert modulus > value
    assert 7 * distance**6 > 8 * value
    assert divisor**12 == value - cubic_product(-3)
    output["near_threshold_transition"] = {
        "N": value,
        "D": divisor,
        "depth": depth,
        "M": modulus,
        "root": residue,
        "distance": distance,
        "rejects": True,
    }
    return output


def main() -> None:
    """Write deterministic evidence and optionally compare the independent file."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args()
    result = evidence()
    if args.compare:
        assert result == json.loads(args.compare.read_text()), "payloads differ"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "27 factorial roots; 15 nonfactorial family checks; "
        "7 nonfactorial unique-candidate false positives; "
        "1 exact-decision transition checked"
    )
    if args.compare:
        print("Primary mathematical payload agrees with comparison file")


if __name__ == "__main__":
    main()
