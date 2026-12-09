"""Classify positive common factorial shifts for every gap at most a fixed bound.

Find every n,t,p,i,d >= 1 and b >= 2 satisfying
    n! + p = b**i, (n+t)! + p = b**(i+d), 1 <= t <= T.
The base and its prime factors are unrestricted.

The reviewed interval-prime argument in docs/m4-final-theory.md gives
n < max(563, 10*T*(10*T).bit_length()). This script independently enumerates
the finite domain without factoring any factorial difference. For each upper
exponent k=i+d, the only possible base is floor(D**(1/k))+1, where
D=(n+t)!-n!. All roots and every other decision use integer arithmetic.

Usage: python scripts/distances/gap_pairs_independent.py --gap-bound 20
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import gcd, isqrt

Solution = tuple[int, int, int, int, int, int]
Representation = tuple[int, int, int, int]


def index_bound(gap_bound: int) -> int:
    """Return the proved strict bound on the smaller factorial index."""
    if gap_bound < 1:
        raise ValueError("gap_bound must be positive")
    return max(563, 10 * gap_bound * (10 * gap_bound).bit_length())


def prime_flags(bound: int) -> list[bool]:
    """Recognize each prime by trial division, independently of a sieve."""
    return [
        value >= 2
        and all(value % divisor for divisor in range(2, isqrt(value) + 1))
        for value in range(bound + 1)
    ]


def floor_root(value: int, exponent: int) -> int:
    """Compute an exact integer root by Newton descent or binary search."""
    if value < 1 or exponent < 1:
        raise ValueError("value and exponent must be positive")
    if exponent == 1:
        return value
    bits = value.bit_length()
    lower = 1 << ((bits - 1) // exponent)
    upper = 1 << ((bits + exponent - 1) // exponent)
    if exponent <= 16 and bits > 16 * exponent:
        root = upper
        while True:
            next_root = (
                (exponent - 1) * root + value // root ** (exponent - 1)
            ) // exponent
            if next_root >= root:
                return root
            root = next_root
    while upper - lower > 1:
        midpoint = (lower + upper) // 2
        if midpoint**exponent <= value:
            lower = midpoint
        else:
            upper = midpoint
    return lower


def floor_log(value: int, base: int) -> int:
    """Compute the greatest exponent with base**exponent<=value exactly."""
    if value < 1 or base < 2:
        raise ValueError("positive value and base at least two required")
    if base == 2:
        return value.bit_length() - 1
    bits = value.bit_length()
    base_bits = base.bit_length()
    lower = (bits - 1) // base_bits
    upper = (bits + base_bits - 2) // (base_bits - 1)
    while upper - lower > 1:
        midpoint = (lower + upper) // 2
        if base**midpoint <= value:
            lower = midpoint
        else:
            upper = midpoint
    return lower


def pair_representations(first: int, difference: int) -> list[Representation]:
    """Find every (p,b,i,d) with first+p=b**i and difference=b**i*(b**d-1)."""
    if first < 1 or difference < 1:
        raise ValueError("first and difference must be positive")
    # Powers of a common base have the same parity.
    if difference % 2:
        return []
    representations = []
    upper_exponent = 2
    while upper_exponent <= difference.bit_length():
        base = floor_root(difference, upper_exponent) + 1
        upper_power = base**upper_exponent
        first_power = upper_power - difference
        if first < first_power <= upper_power // base:
            residual = first_power
            first_exponent = 0
            while residual % base == 0:
                residual //= base
                first_exponent += 1
            if residual == 1 and 1 <= first_exponent < upper_exponent:
                representations.append(
                    (
                        first_power - first,
                        base,
                        first_exponent,
                        upper_exponent - first_exponent,
                    )
                )
        # A solution has D < b**k = D+b**i <= 2*D. Once b**k>D,
        # all later powers of that same base exceed 2*D. For small bases,
        # jump past every k with floor_root(D,k)+1 equal to this base.
        if base == 2:
            break
        if base <= 64:
            upper_exponent = floor_log(difference, base - 1) + 1
        else:
            upper_exponent += 1
    return sorted(representations)


def weighted_possible(
    factorial_valuations: dict[int, int], first: int, ratio: int
) -> bool:
    """Apply the a=1 valuation-budget obstruction with an exact exponent bound."""
    if first < 1 or ratio < 2:
        raise ValueError("positive first and ratio at least two required")
    exponent_lower = 1
    quotient = first
    while quotient >= ratio:
        quotient //= ratio
        exponent_lower += 1
    if exponent_lower == 1:
        return True
    cap = (ratio - 1) ** 2
    product = 1
    for prime, valuation in factorial_valuations.items():
        retained = min(valuation, max(0, exponent_lower - valuation))
        product *= prime**retained
        if product >= cap:
            return False
    return True


def forced_valuation_possible(
    factorial_valuations: dict[int, int], first: int, ratio: int
) -> bool:
    """Reject when full blocks forced out of the base already reach R-1."""
    if first < 1 or ratio < 2:
        raise ValueError("positive first and ratio at least two required")
    exponent_lower = 1
    quotient = first
    while quotient >= ratio:
        quotient //= ratio
        exponent_lower += 1
    if exponent_lower == 1:
        return True
    cap = ratio - 1
    product = 1
    for prime, valuation in factorial_valuations.items():
        if valuation >= exponent_lower:
            continue
        residue = cap
        total_valuation = valuation
        while residue % prime == 0:
            residue //= prime
            total_valuation += 1
        if total_valuation < exponent_lower:
            product *= prime**total_valuation
            if product >= cap:
                return False
    return True


def classify(gap_bound: int) -> dict[str, object]:
    """Enumerate all bounded-gap solutions and an exact candidate transcript."""
    bound = index_bound(gap_bound)
    flags = prime_flags(bound - 1)
    primes = [value for value in range(2, bound) if flags[value]]
    factorial_value = 1
    factorial_valuations: dict[int, int] = {}
    interval_product = 1
    counts = [0] * gap_bound
    largest = [0] * gap_bound
    first_possible_counts = [0] * gap_bound
    higher_possible_counts = [0] * gap_bound
    candidates = hashlib.sha256()
    solutions: list[Solution] = []
    upper_exponents_tested = 0
    weighted_rejections = [0] * gap_bound
    forced_valuation_rejections = [0] * gap_bound
    enumerated_upper_exponent_domain_size = 0
    largest_enumerated_index = 0

    for n in range(1, bound):
        factorial_value *= n
        increment = n
        for prime in primes:
            if prime * prime > increment:
                break
            while increment % prime == 0:
                increment //= prime
                factorial_valuations[prime] = factorial_valuations.get(prime, 0) + 1
        if increment > 1:
            factorial_valuations[increment] = (
                factorial_valuations.get(increment, 0) + 1
            )
        if flags[n]:
            interval_product *= n
        if n % 2 == 0 and flags[n // 2]:
            interval_product //= n // 2
        ratio = 1
        for gap in range(1, gap_bound + 1):
            ratio *= n + gap
            omitted = interval_product // gcd(interval_product, ratio - 1)
            first_possible = factorial_value < ratio
            higher_possible = omitted < ratio - 1
            first_possible_counts[gap - 1] += first_possible
            higher_possible_counts[gap - 1] += higher_possible
            if not (first_possible or higher_possible):
                continue
            counts[gap - 1] += 1
            largest[gap - 1] = n
            candidates.update(f"{n},{gap}\n".encode("ascii"))
            difference = factorial_value * (ratio - 1)
            if difference % 2 == 0:
                upper_exponents_tested += difference.bit_length() - 1
            if not weighted_possible(factorial_valuations, factorial_value, ratio):
                weighted_rejections[gap - 1] += 1
                continue
            if not forced_valuation_possible(
                factorial_valuations, factorial_value, ratio
            ):
                forced_valuation_rejections[gap - 1] += 1
                continue
            if difference % 2 == 0:
                enumerated_upper_exponent_domain_size += difference.bit_length() - 1
            largest_enumerated_index = n
            for shift, base, first_exponent, exponent_gap in pair_representations(
                factorial_value, difference
            ):
                assert factorial_value + shift == base**first_exponent
                assert factorial_value * ratio + shift == base ** (
                    first_exponent + exponent_gap
                )
                solutions.append(
                    (n, gap, shift, base, first_exponent, exponent_gap)
                )

    return {
        "method": "independent-upper-exponent-integer-root",
        "gap_bound_inclusive": gap_bound,
        "strict_index_bound": bound,
        "visited_index_pairs": (bound - 1) * gap_bound,
        "candidate_index_pairs": sum(counts),
        "candidate_pairs_by_gap": counts,
        "largest_candidate_index_by_gap": largest,
        "first_exponent_one_possible_by_gap": first_possible_counts,
        "higher_first_exponent_possible_by_gap": higher_possible_counts,
        "candidate_transcript_encoding": "sorted ASCII rows n,t\\n",
        "candidate_transcript_sha256": candidates.hexdigest(),
        "upper_exponent_domain_size": upper_exponents_tested,
        "weighted_filter_parameter": 1,
        "weighted_rejections_by_gap": weighted_rejections,
        "weighted_rejections": sum(weighted_rejections),
        "forced_valuation_rejections_by_gap": forced_valuation_rejections,
        "forced_valuation_rejections": sum(forced_valuation_rejections),
        "enumerated_index_pairs": (
            sum(counts) - sum(weighted_rejections) - sum(forced_valuation_rejections)
        ),
        "enumerated_upper_exponent_domain_size": enumerated_upper_exponent_domain_size,
        "largest_enumerated_index": largest_enumerated_index,
        "tuple_fields": ["n", "t", "p", "b", "i", "d"],
        "solutions": sorted(solutions),
    }


def main() -> None:
    """Print the complete bounded-gap classification and compact evidence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap-bound", type=int, default=20)
    arguments = parser.parse_args()
    print(json.dumps(classify(arguments.gap_bound), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
