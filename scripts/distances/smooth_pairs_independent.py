"""Independently enumerate positive repeated factorial shifts in smooth bases.

For all positive n, t, p, i, d and b >= 2, find

    n! + p = b**i, (n+t)! + p = b**(i+d), prime divisors of b <= P.

The recorded Lean results M4.4 and M4.7 give t < P and n < 8*P**2.
M4.5 permits an additional exact stopping rule: the part of n! supported
on primes greater than P is nondecreasing and must be less than R-1,
where R = (n+1)*...*(n+t). Throughout the bounded rectangle,
R-1 < (8*P**2+P)**P. Once the rough factorial part reaches this fixed
cap, the entire remaining tail is excluded.

This implementation derives factorial valuations by successively stripping
each integer n, generates OMITTED prime-power blocks by iterative subset
extension, and recognizes common powers through the primitive root of the
retained blocks. It shares no enumeration code with smooth_pairs.py.
All decisions use integers, including strict support and tail comparisons.

The unitary-divisor and primitive-base reduction specializes Dubickas--Sha,
"Multiplicative dependence of the translations of algebraic numbers",
Rev. Mat. Iberoam. 34 (2018), 1789--1808, Section 4.5, Algorithm 1:
https://doi.org/10.4171/rmi/1043 (publisher algorithm inspected).

Usage: python3 scripts/distances/smooth_pairs_independent.py --prime-bound 100
"""

import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path

Block = tuple[int, int, int]
Solution = tuple[int, int, int, int, int, int]
Support = tuple[int, int, int]


def primes_through(bound: int) -> list[int]:
    """List all primes at most bound by exact trial division."""
    return [
        candidate
        for candidate in range(2, bound + 1)
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1))
    ]


def divisors(number: int) -> list[int]:
    """List the positive divisors of a positive integer in increasing order."""
    small = [d for d in range(1, isqrt(number) + 1) if number % d == 0]
    return small + [number // d for d in reversed(small) if d * d != number]


def omitted_products(blocks: list[Block], limit: int) -> list[tuple[int, int]]:
    """List omitted block products <= limit together with their bit masks."""
    if limit < 1:
        return []
    products = [(1, 0)]
    for index, (_, _, block) in enumerate(blocks):
        products += [
            (value * block, mask | (1 << index))
            for value, mask in products
            if value <= limit // block
        ]
    return products


def common_base_representations(
    blocks: list[Block], omitted_mask: int, second_power: int
) -> list[tuple[int, int, int]]:
    """Find every (b,i,d) for Q=b**i and second_power=b**d."""
    if second_power < 2:
        return []
    retained = [
        (prime, exponent)
        for index, (prime, exponent, _) in enumerate(blocks)
        if not (omitted_mask >> index) & 1
    ]
    if not retained:
        return []
    common = 0
    for _, exponent in retained:
        common = gcd(common, exponent)
    primitive = 1
    for prime, exponent in retained:
        primitive *= prime ** (exponent // common)

    # A valuation of second_power fixes its only possible primitive exponent.
    # The final integer equality verifies all other prime factors at once.
    prime, first_exponent = retained[0]
    valuation = 0
    rest = second_power
    while rest % prime == 0:
        rest //= prime
        valuation += 1
    primitive_exponent = first_exponent // common
    if valuation == 0 or valuation % primitive_exponent:
        return []
    other_exponent = valuation // primitive_exponent
    if primitive**other_exponent != second_power:
        return []
    return [
        (primitive**scale, common // scale, other_exponent // scale)
        for scale in divisors(gcd(common, other_exponent))
    ]


def support_checksum(supports: list[Support]) -> str:
    """Hash the sorted (n,t,Q) support candidates in a reproducible encoding."""
    encoded = json.dumps(sorted(supports), separators=(",", ":")).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def support_transcript_checksum(supports: list[Support]) -> str:
    """Hash the sorted support transcript shared by the independent runs."""
    checksum = hashlib.sha256()
    for n, gap, first_power in sorted(supports):
        checksum.update(f"{n},{gap},{first_power}\n".encode("ascii"))
    return checksum.hexdigest()


def scan(prime_bound: int) -> dict[str, object]:
    """Enumerate the complete smooth-base family using exact finite bounds."""
    if prime_bound < 2:
        raise ValueError("prime_bound must be at least 2")
    primes = primes_through(prime_bound)
    index_bound = 8 * prime_bound**2
    tail_cap = (index_bound + prime_bound) ** prime_bound
    factorial_value = 1
    rough_factorial = 1
    factorial_valuations = [0 for _ in primes]
    pairs_visited = 0
    rough_survivors = 0
    candidate_pairs = 0
    support_count = 0
    support_json_digest = hashlib.sha256()
    support_json_digest.update(b"[")
    support_transcript_digest = hashlib.sha256()
    solutions: list[Solution] = []
    tail_start = index_bound
    largest_candidate_index = 0

    for n in range(1, index_bound):
        factorial_value *= n
        rough_increment = n
        for position, prime in enumerate(primes):
            while rough_increment % prime == 0:
                rough_increment //= prime
                factorial_valuations[position] += 1
        rough_factorial *= rough_increment
        if rough_factorial >= tail_cap:
            tail_start = n
            break

        ratio = 1
        for gap in range(1, prime_bound):
            pairs_visited += 1
            ratio *= n + gap
            if rough_factorial >= ratio - 1:
                continue
            rough_survivors += 1

            residue = ratio - 1
            blocks: list[Block] = []
            smooth_difference = 1
            for prime, factorial_exponent in zip(
                primes, factorial_valuations, strict=True
            ):
                exponent = factorial_exponent
                while residue % prime == 0:
                    residue //= prime
                    exponent += 1
                if exponent:
                    block = prime**exponent
                    smooth_difference *= block
                    blocks.append((prime, exponent, block))
            if smooth_difference <= factorial_value:
                continue
            candidate_pairs += 1
            largest_candidate_index = n

            difference = factorial_value * (ratio - 1)
            omitted_limit = (smooth_difference - 1) // factorial_value
            pair_supports: list[Support] = []
            for omitted, mask in omitted_products(blocks, omitted_limit):
                first_power = smooth_difference // omitted
                pair_supports.append((n, gap, first_power))
                second_power = 1 + difference // first_power
                for base, first_exponent, exponent_gap in common_base_representations(
                    blocks, mask, second_power
                ):
                    shift = first_power - factorial_value
                    solution = (n, gap, shift, base, first_exponent, exponent_gap)
                    # Check the equations themselves, independently of reconstruction.
                    assert factorial_value + shift == base**first_exponent
                    assert factorial_value * ratio + shift == base ** (
                        first_exponent + exponent_gap
                    )
                    solutions.append(solution)
            for row in sorted(pair_supports):
                if support_count:
                    support_json_digest.update(b",")
                support_json_digest.update(
                    json.dumps(row, separators=(",", ":")).encode("ascii")
                )
                support_transcript_digest.update(
                    f"{row[0]},{row[1]},{row[2]}\n".encode("ascii")
                )
                support_count += 1

    support_json_digest.update(b"]")
    return {
        "method": "independent-omitted-blocks-primitive-root",
        "prime_bound": prime_bound,
        "allowed_primes": primes,
        "index_bound_exclusive": index_bound,
        "gap_bound_exclusive": prime_bound,
        "tail_start": tail_start,
        "tail_cap": tail_cap,
        "rough_factorial_at_tail": rough_factorial,
        "pairs_visited": pairs_visited,
        "rough_survivor_pairs": rough_survivors,
        "candidate_pairs": candidate_pairs,
        "candidate_supports": support_count,
        "largest_candidate_index": largest_candidate_index,
        "support_sha256": support_json_digest.hexdigest(),
        "support_transcript_sha256": support_transcript_digest.hexdigest(),
        "solution_columns": ["n", "t", "p", "b", "i", "d"],
        "solutions": sorted(solutions),
    }


def main() -> None:
    """Run the independent complete enumeration and emit its JSON record."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-bound", type=int, default=100)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    if arguments.prime_bound < 2:
        parser.error("--prime-bound must be at least 2")
    result = json.dumps(scan(arguments.prime_bound), indent=2) + "\n"
    if arguments.output is None:
        print(result, end="")
    else:
        arguments.output.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
