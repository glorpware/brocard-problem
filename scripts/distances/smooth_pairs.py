"""Classify positive common shifts to powers of a prime-bounded base.

For all primes dividing b at most P, search
    n! + p = b**i, (n+t)! + p = b**(i+d), n,t,p,i,d >= 1, b >= 2.
M4.4 and M4.7 give t < P and n < 8*P**2. A monotone prime-to-P
factorial part supplies an exact certificate for the unvisited tail. Enumerate
the included full prime-power blocks of D=(n+t)!-n!, then reconstruct every
base using divisors of their exponent gcd. All decisions use integers.

The unitary-divisor method specializes Dubickas--Sha (2018), Section 4.5,
Algorithm 1, DOI 10.4171/rmi/1043; the factorial cutoff and support filters
are proved in docs/research/M4-theory-notes.md.

Usage: python scripts/distances/smooth_pairs.py --prime-bound 100
The JSON output is reproducible and contains the complete solution tuples.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Iterator
from math import gcd, isqrt, prod


def primes_through(bound: int) -> list[int]:
    """List all primes at most bound by the sieve of Eratosthenes."""
    flags = bytearray(b"\x01") * (bound + 1)
    flags[:2] = b"\x00\x00"
    for q in range(2, isqrt(bound) + 1):
        if flags[q]:
            for multiple in range(q * q, bound + 1, q):
                flags[multiple] = 0
    return [q for q in range(2, bound + 1) if flags[q]]


def factorial_valuation(n: int, q: int) -> int:
    """Compute v_q(n!) using Legendre's formula."""
    result = 0
    while n:
        n //= q
        result += n
    return result


def split_small_primes(value: int, primes: list[int]) -> tuple[int, list[int]]:
    """Strip a positive value, returning its cofactor and prime valuations."""
    exponents = []
    for q in primes:
        exponent = 0
        while value % q == 0:
            value //= q
            exponent += 1
        exponents.append(exponent)
    return value, exponents


def divisors(value: int) -> list[int]:
    """List the positive divisors of a positive integer in increasing order."""
    small = [d for d in range(1, isqrt(value) + 1) if value % d == 0]
    return small + [value // d for d in reversed(small) if d * d != value]


def exact_power_exponent(value: int, base: int) -> int | None:
    """Return the positive exponent if value is a power of base, else None."""
    exponent = 0
    while value % base == 0:
        value //= base
        exponent += 1
    return exponent if value == 1 and exponent > 0 else None


def large_supported_parts(
    blocks: list[tuple[int, int]], lower: int
) -> Iterator[tuple[int, tuple[tuple[int, int], ...]]]:
    """Generate every full-block product above lower exactly once."""
    ordered = sorted(blocks, key=lambda item: item[0] ** item[1], reverse=True)
    suffix = [1] * (len(ordered) + 1)
    for j in range(len(ordered) - 1, -1, -1):
        q, exponent = ordered[j]
        suffix[j] = suffix[j + 1] * q**exponent

    def visit(
        index: int, value: int, chosen: tuple[tuple[int, int], ...]
    ) -> Iterator[tuple[int, tuple[tuple[int, int], ...]]]:
        if value * suffix[index] <= lower:
            return
        if index == len(ordered):
            yield value, chosen
            return
        q, exponent = ordered[index]
        yield from visit(index + 1, value * q**exponent, (*chosen, (q, exponent)))
        yield from visit(index + 1, value, chosen)

    yield from visit(0, 1, ())


def classify(prime_bound: int) -> dict[str, object]:
    """Enumerate all solutions, with exact finite-bound and transcript evidence."""
    if prime_bound < 2:
        raise ValueError("prime_bound must be at least 2")
    primes = primes_through(prime_bound)
    index_bound = 8 * prime_bound**2
    largest_factor = index_bound + prime_bound - 2
    tail_cap = largest_factor ** (prime_bound - 1)
    factorial = 1
    rough = 1
    pairs = rough_skips = smooth_skips = supports = exponent_candidates = 0
    solutions: list[tuple[int, int, int, int, int, int]] = []
    transcript = hashlib.sha256()
    tail_start = index_bound
    for n in range(1, index_bound):
        factorial *= n
        multiplier, _ = split_small_primes(n, primes)
        rough *= multiplier
        if rough >= tail_cap:
            tail_start = n
            break
        valuations = [factorial_valuation(n, q) for q in primes]
        ratio = 1
        for gap in range(1, prime_bound):
            ratio *= n + gap
            pairs += 1
            if rough >= ratio - 1:
                rough_skips += 1
                continue
            cofactor, extra = split_small_primes(ratio - 1, primes)
            if (ratio - 1) // cofactor <= rough:
                smooth_skips += 1
                continue
            blocks = [
                (q, first + second)
                for q, first, second in zip(primes, valuations, extra, strict=True)
                if first + second
            ]
            difference = factorial * (ratio - 1)
            candidates = sorted(large_supported_parts(blocks, factorial))
            for power, selected in candidates:
                supports += 1
                transcript.update(f"{n},{gap},{power}\n".encode("ascii"))
                exponent_gcd = gcd(*(exponent for _, exponent in selected))
                target = 1 + difference // power
                for first_exponent in divisors(exponent_gcd):
                    exponent_candidates += 1
                    base = prod(
                        q ** (exponent // first_exponent) for q, exponent in selected
                    )
                    exponent_gap = exact_power_exponent(target, base)
                    if exponent_gap is not None:
                        solutions.append(
                            (
                                n,
                                gap,
                                power - factorial,
                                base,
                                first_exponent,
                                exponent_gap,
                            )
                        )
    return {
        "method": "included-block-recursion-and-exponent-divisors",
        "prime_bound": prime_bound,
        "primes": primes,
        "strict_index_bound": index_bound,
        "strict_gap_bound": prime_bound,
        "tail_start": tail_start,
        "tail_rough_part": str(rough),
        "tail_cap": str(tail_cap),
        "tail_cap_largest_factor": largest_factor,
        "tail_cap_exponent": prime_bound - 1,
        "visited_index_pairs": pairs,
        "rough_part_rejections": rough_skips,
        "smooth_part_rejections": smooth_skips,
        "support_candidates": supports,
        "exponent_candidates": exponent_candidates,
        "support_transcript_sha256": transcript.hexdigest(),
        "tuple_fields": ["n", "t", "p", "b", "i", "d"],
        "solutions": sorted(solutions),
    }


def main() -> None:
    """Print the exact classification and its certificate metadata as JSON."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-bound", type=int, default=100)
    arguments = parser.parse_args()
    print(json.dumps(classify(arguments.prime_bound), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
