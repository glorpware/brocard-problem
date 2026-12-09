"""Classify positive factorial shifts with a bounded index gap and any base.

For 1 <= t <= T, enumerate every positive n,p,i,d and b >= 2 satisfying
n!+p=b**i and (n+t)!+p=b**(i+d). The proof in docs/research/M4-final-theory.md
gives n < max(563, 10*T*(10*T).bit_length()). This implementation uses a
larger integer cutoff and an independently implemented polynomial-inverse
search; no factorization oracle or floating-point arithmetic is used.

Usage: python scripts/distances/gap_pairs.py --gap-bound 100
"""

from __future__ import annotations

import argparse
import hashlib
import json
from bisect import bisect_right
from math import isqrt, prod

Representation = tuple[int, int, int, int]
Solution = tuple[int, int, int, int, int, int]


def global_index_bound(gap_bound: int) -> int:
    """Use a conservative integer enlargement of the proved strict bound."""
    if gap_bound < 1:
        raise ValueError("gap_bound must be positive")
    return max(1024, 16 * gap_bound * (16 * gap_bound).bit_length())


def primes_below(bound: int) -> list[int]:
    """Construct an exact prime table with a sieve."""
    flags = bytearray(b"\x01") * bound
    flags[:2] = b"\x00\x00"
    for prime in range(2, isqrt(bound - 1) + 1):
        if flags[prime]:
            for multiple in range(prime * prime, bound, prime):
                flags[multiple] = 0
    return [value for value in range(2, bound) if flags[value]]


def inverse_power_difference(difference: int, upper_exponent: int) -> int:
    """Invert b**k-b using an exact upper Newton iteration or binary search."""
    if difference < 1 or upper_exponent < 2:
        raise ValueError("positive difference and exponent at least two required")
    bits = difference.bit_length()
    lower = 1 << ((bits - 1) // upper_exponent)
    upper = (1 << ((bits + upper_exponent - 1) // upper_exponent)) + 1
    if upper.bit_length() > 32:
        # Convexity keeps each real Newton step above the root. Rounding the
        # step down keeps this integer upper bound valid; exact correction
        # below guarantees the least integer even when the iteration stalls.
        while True:
            power = upper**upper_exponent
            step = (power - upper - difference) // (
                upper_exponent * (power // upper) - 1
            )
            if step == 0:
                break
            upper -= step
        while (upper - 1) ** upper_exponent - (upper - 1) >= difference:
            upper -= 1
        return upper
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle**upper_exponent - middle >= difference:
            upper = middle
        else:
            lower = middle
    return upper


def factorial_exponents(n: int, primes: list[int]) -> list[tuple[int, int]]:
    """Compute exact factorial valuations by Legendre division sums."""
    result = []
    for prime in primes:
        if prime > n:
            break
        quotient = n
        exponent = 0
        while quotient:
            quotient //= prime
            exponent += quotient
        result.append((prime, exponent))
    return result


def minimum_first_exponent(first: int, ratio: int) -> int:
    """Evaluate floor(log_R(F))+1 using exact repeated division."""
    lower_exponent = 1
    quotient = first
    while quotient >= ratio:
        quotient //= ratio
        lower_exponent += 1
    return lower_exponent


def forced_possible(first: int, ratio: int, valuations: list[tuple[int, int]]) -> bool:
    """Reject an oversized product of factorial primes forced out of the base."""
    lower_exponent = minimum_first_exponent(first, ratio)
    product = 1
    for prime, exponent in valuations:
        if exponent < lower_exponent and (ratio - 1) % prime:
            product *= prime**exponent
            if product >= ratio - 1:
                return False
    return True


def weighted_possible(
    first: int, ratio: int, valuations: list[tuple[int, int]]
) -> bool:
    """Apply three exact weighted obstructions using a lower bound for i."""
    lower_exponent = minimum_first_exponent(first, ratio)
    for amplification in range(1, min(3, lower_exponent - 1) + 1):
        cap = (ratio - 1) ** (amplification + 1)
        product = 1
        for prime, exponent in valuations:
            selected = min(
                exponent, max(0, (lower_exponent - exponent) // amplification)
            )
            product *= prime**selected
            if product**amplification >= cap:
                return False
    return True


def representations(first: int, difference: int) -> list[Representation]:
    """Invert the polynomial once per candidate base, then strip D exactly."""
    if first < 1 or difference < 1:
        raise ValueError("first and difference must be positive")
    answers = []
    exponent = 2
    while 1 << (exponent - 1) <= difference:
        base = inverse_power_difference(difference, exponent)
        upper_power = base**exponent
        if difference >= upper_power - upper_power // base:
            cofactor = difference
            power = 1
            first_exponent = 0
            while cofactor % base == 0:
                cofactor //= base
                power *= base
                first_exponent += 1
            if (
                power > first
                and 1 <= first_exponent < exponent
                and cofactor + 1 == base ** (exponent - first_exponent)
            ):
                answers.append(
                    (power - first, base, first_exponent, exponent - first_exponent)
                )
        if base == 2:
            break
        # A fixed base can occur at most once: D<b**k<=2D, and consecutive
        # powers differ by a factor at least two. Until (b-1)**k-(b-1)>=D,
        # the polynomial inverse stays b. Skip exactly those repeated bases.
        smaller_base = base - 1
        exponent += 1
        smaller_power = smaller_base**exponent
        while smaller_power - smaller_base < difference:
            smaller_power *= smaller_base
            exponent += 1
    return sorted(answers)


def classify(gap_bound: int) -> dict[str, object]:
    """Run the complete bounded-gap search and hash every surviving index pair."""
    bound = global_index_bound(gap_bound)
    primes = primes_below(bound)
    factorial_value = 1
    counts = [0] * gap_bound
    largest = [0] * gap_bound
    candidates = hashlib.sha256()
    solutions: list[Solution] = []
    exponent_tests = 0
    weighted_rejections = 0
    forced_rejections = 0
    power_test_pairs = 0

    for n in range(1, bound):
        factorial_value *= n
        interval = primes[bisect_right(primes, n // 2) : bisect_right(primes, n)]
        interval_product = prod(interval)
        valuations = None
        ratio = 1
        for gap in range(1, gap_bound + 1):
            ratio *= n + gap
            if factorial_value >= ratio:
                # i=1 has been excluded by the exponent barrier. For i>=2,
                # each interval prime absent from R-1 is absent from the base.
                if interval_product >= (ratio - 1) ** 2:
                    continue
                omitted = 1
                for prime in interval:
                    if (ratio - 1) % prime:
                        omitted *= prime
                        if omitted >= ratio - 1:
                            break
                if omitted >= ratio - 1:
                    continue
            counts[gap - 1] += 1
            largest[gap - 1] = n
            candidates.update(f"{n},{gap}\n".encode("ascii"))
            if factorial_value >= ratio:
                if valuations is None:
                    valuations = factorial_exponents(n, primes)
                if not forced_possible(factorial_value, ratio, valuations):
                    forced_rejections += 1
                    continue
                if not weighted_possible(factorial_value, ratio, valuations):
                    weighted_rejections += 1
                    continue
            power_test_pairs += 1
            difference = factorial_value * (ratio - 1)
            exponent_tests += difference.bit_length() - 1
            for shift, base, first_exponent, exponent_gap in representations(
                factorial_value, difference
            ):
                solutions.append((n, gap, shift, base, first_exponent, exponent_gap))

    return {
        "method": "exact-polynomial-newton-inverse-and-difference-stripping",
        "gap_bound_inclusive": gap_bound,
        "strict_index_bound": bound,
        "visited_index_pairs": (bound - 1) * gap_bound,
        "candidate_index_pairs": sum(counts),
        "candidate_pairs_by_gap": counts,
        "largest_candidate_index_by_gap": largest,
        "candidate_transcript_encoding": "sorted ASCII rows n,t\\n",
        "candidate_transcript_sha256": candidates.hexdigest(),
        "weighted_filter_amplifications": [1, 2, 3],
        "forced_prime_rejections": forced_rejections,
        "weighted_rejections": weighted_rejections,
        "power_test_pairs": power_test_pairs,
        "upper_exponent_domain_size": exponent_tests,
        "tuple_fields": ["n", "t", "p", "b", "i", "d"],
        "solutions": sorted(solutions),
    }


def main() -> None:
    """Print the complete classification and compact integer evidence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap-bound", type=int, default=20)
    arguments = parser.parse_args()
    print(json.dumps(classify(arguments.gap_bound), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
