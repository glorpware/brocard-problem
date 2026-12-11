#!/usr/bin/env python3
"""Exact coprime-split counts and rigorous random-series moment intervals.

No floating-point arithmetic is used.  The two counting methods use distinct
factorizations and enumerations: Legendre valuations with Gray-code subsets,
and successive trial factorization with meet-in-the-middle interval counting.
Logarithms are enclosed by an atanh series with explicit remainder and integer
rounding.  The infinite moment tails are bounded by integrals over all integers.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from bisect import bisect_left, bisect_right
from fractions import Fraction
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path

# --- Helpers --- #


################################################################
def ceil_div(numerator: int, denominator: int) -> int:
    """Compute the ceiling of a rational number with positive denominator."""
    return -(-numerator // denominator)


################################################################
def sieve(bound: int) -> list[int]:
    """List the primes by the sieve of Eratosthenes."""
    flags = bytearray(b"\1") * (bound + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(bound) + 1):
        if flags[prime]:
            flags[prime * prime : bound + 1 : prime] = b"\0" * (
                (bound - prime * prime) // prime + 1
            )
    return [value for value in range(2, bound + 1) if flags[value]]


################################################################
def legendre_exponent(n: int, prime: int) -> int:
    """Return v_p(n!) by repeated integer division."""
    result = 0
    quotient = n
    while quotient:
        quotient //= prime
        result += quotient
    return result


################################################################
def legendre_blocks(n: int) -> list[int]:
    """Build the full prime-power blocks of n!/4 by Legendre's formula."""
    return [
        prime ** (legendre_exponent(n, prime) - 2 * (prime == 2)) for prime in sieve(n)
    ]


################################################################
def trial_blocks(n: int) -> list[int]:
    """Build the same blocks by factoring each successive factorial factor."""
    exponents: dict[int, int] = {}
    for value in range(2, n + 1):
        remainder = value
        divisor = 2
        while divisor * divisor <= remainder:
            while remainder % divisor == 0:
                exponents[divisor] = exponents.get(divisor, 0) + 1
                remainder //= divisor
            divisor += 1
        if remainder > 1:
            exponents[remainder] = exponents.get(remainder, 0) + 1
    exponents[2] -= 2
    return [prime ** exponents[prime] for prime in sorted(exponents)]


################################################################
def gray_counts(n: int) -> dict[str, int]:
    """Enumerate every oriented split, using exact ratio and gap comparisons."""
    blocks = legendre_blocks(n)
    total = factorial(n) // 4
    if prod(blocks) != total:
        raise ArithmeticError("Legendre block product differs from n!/4")
    counts = {
        "macroscopic_log2": 0,
        "macroscopic_log3over2": 0,
        "ratio_at_most_2": 0,
        "absolute_gap_at_most_n": 0,
        "minimum_gap": total - 1,
        "assignments": 1 << len(blocks),
    }
    numerator = 3**n
    denominator = 2**n
    factor = 1
    previous_gray = 0
    for index in range(1 << len(blocks)):
        gray = index ^ (index >> 1)
        if index:
            changed = gray ^ previous_gray
            block = blocks[changed.bit_length() - 1]
            factor = factor * block if gray & changed else factor // block
        companion = total // factor
        low, high = sorted((factor, companion))
        counts["macroscopic_log2"] += high <= denominator * low
        counts["macroscopic_log3over2"] += denominator * high <= numerator * low
        counts["ratio_at_most_2"] += high <= 2 * low
        gap = high - low
        counts["absolute_gap_at_most_n"] += gap <= n
        counts["minimum_gap"] = min(counts["minimum_gap"], gap)
        previous_gray = gray
    return counts


################################################################
def subset_products(blocks: list[int]) -> list[int]:
    """Generate sorted subset products by repeated Cartesian extension."""
    products = [1]
    for block in blocks:
        products += [value * block for value in products]
    return sorted(products)


################################################################
def ratio_interval(total: int, numerator: int, denominator: int) -> tuple[int, int]:
    """Convert a symmetric factor-ratio bound to an exact divisor interval."""
    squared_lower = ceil_div(total * denominator, numerator)
    lower = isqrt(squared_lower - 1) + 1
    upper = isqrt(total * numerator // denominator)
    return lower, upper


################################################################
def mitm_counts(n: int) -> dict[str, int]:
    """Count unitary divisors in exact intervals by meet in the middle."""
    blocks = trial_blocks(n)
    total = prod(blocks)
    if total != factorial(n) // 4:
        raise ArithmeticError("trial block product differs from n!/4")
    middle = len(blocks) // 2
    left = subset_products(blocks[:middle])
    right = subset_products(blocks[middle:])
    upper_gap = (n + isqrt(n * n + 4 * total)) // 2
    intervals = {
        "macroscopic_log2": ratio_interval(total, 2**n, 1),
        "macroscopic_log3over2": ratio_interval(total, 3**n, 2**n),
        "ratio_at_most_2": ratio_interval(total, 2, 1),
        "absolute_gap_at_most_n": (ceil_div(total, upper_gap), upper_gap),
    }
    result = {}
    for name, (lower, upper) in intervals.items():
        result[name] = sum(
            bisect_right(right, upper // value)
            - bisect_left(right, ceil_div(lower, value))
            for value in left
        )
    root = isqrt(total)
    closest_lower = 1
    for value in left:
        index = bisect_right(right, root // value)
        if index:
            closest_lower = max(closest_lower, value * right[index - 1])
    result["minimum_gap"] = total // closest_lower - closest_lower
    result["assignments"] = len(left) * len(right)
    return result


################################################################
def decimal_bound(numerator: int, denominator: int, digits: int, upper: bool) -> str:
    """Render an outward-rounded decimal without using floating point."""
    scale = 10**digits
    scaled = (
        ceil_div(numerator * scale, denominator)
        if upper
        else numerator * scale // denominator
    )
    sign = "-" if scaled < 0 else ""
    absolute = abs(scaled)
    return f"{sign}{absolute // scale}.{absolute % scale:0{digits}d}"


################################################################
def interval_record(lower: int, upper: int, denominator: int) -> dict[str, str]:
    """Record exact rational endpoints and outward decimal displays."""
    if lower > upper:
        raise ArithmeticError("invalid interval")
    return {
        "lower_numerator": str(lower),
        "upper_numerator": str(upper),
        "denominator": str(denominator),
        "lower_decimal": decimal_bound(lower, denominator, 12, False),
        "upper_decimal": decimal_bound(upper, denominator, 12, True),
    }


################################################################
def atanh_log_interval(a: int, b: int, scale: int, terms: int) -> tuple[int, int]:
    """Enclose 2 atanh(a/b) in units of 1/scale, for 0 <= a/b <= 1/3."""
    if not 0 <= 3 * a <= b:
        raise ValueError("atanh argument must lie in [0,1/3]")
    if a == 0:
        return 0, 0
    numerator_power, denominator_power = a, b
    partial = 0
    for index in range(terms):
        partial += 2 * (
            scale * numerator_power // (denominator_power * (2 * index + 1))
        )
        numerator_power *= a * a
        denominator_power *= b * b
    # Sum_{j>=terms} 2 z^(2j+1)/(2j+1)
    # <= 2 z^(2terms+1)/((2terms+1)(1-z^2)).
    remainder = ceil_div(
        2 * scale * numerator_power * b * b,
        denominator_power * (2 * terms + 1) * (b * b - a * a),
    )
    return partial, partial + 2 * terms + remainder


################################################################
def log_interval(
    value: int, scale: int, terms: int, log_two: tuple[int, int]
) -> tuple[int, int]:
    """Enclose log(value) after exact range reduction by a power of two."""
    exponent = value.bit_length() - 1
    power = 1 << exponent
    lower, upper = atanh_log_interval(value - power, value + power, scale, terms)
    return lower + exponent * log_two[0], upper + exponent * log_two[1]


################################################################
def moment_record(
    second_lower: int,
    second_upper: int,
    fourth_lower: int,
    fourth_upper: int,
    scale: int,
) -> dict[str, object]:
    """Enclose variance, fourth cumulant, fourth moment and excess kurtosis."""
    excess_lower = Fraction(-2 * fourth_upper, second_lower**2)
    excess_upper = Fraction(-2 * fourth_lower, second_upper**2)
    return {
        "variance": interval_record(second_lower, second_upper, scale**2),
        "sum_fourth_weights": interval_record(fourth_lower, fourth_upper, scale**4),
        "fourth_cumulant": interval_record(
            -2 * fourth_upper, -2 * fourth_lower, scale**4
        ),
        "fourth_moment": interval_record(
            3 * second_lower**2 - 2 * fourth_upper,
            3 * second_upper**2 - 2 * fourth_lower,
            scale**4,
        ),
        "excess_kurtosis": interval_record(
            (excess_lower * scale).numerator // (excess_lower * scale).denominator,
            ceil_div(
                (excess_upper * scale).numerator,
                (excess_upper * scale).denominator,
            ),
            scale,
        ),
    }


################################################################
def moment_intervals(
    indices: list[int],
    prime_bound: int,
    digits: int,
    terms: int,
    coupling_indices: list[int] | None = None,
) -> dict[str, object]:
    """Compute certified finite moments and enclose the limiting moments."""
    scale = 10**digits
    coupling_indices = coupling_indices or []
    primes = sieve(max([prime_bound, *indices, *coupling_indices]))
    log_two = atanh_log_interval(1, 3, scale, terms)
    logs = {prime: log_interval(prime, scale, terms, log_two) for prime in primes}
    finite = []
    for n in indices:
        lower_weights, upper_weights = [], []
        for prime in primes:
            if prime > n:
                break
            exponent = legendre_exponent(n, prime) - 2 * (prime == 2)
            lower, upper = logs[prime]
            lower_weights.append(exponent * lower // n)
            upper_weights.append(ceil_div(exponent * upper, n))
        finite.append(
            {
                "n": n,
                **moment_record(
                    sum(value**2 for value in lower_weights),
                    sum(value**2 for value in upper_weights),
                    sum(value**4 for value in lower_weights),
                    sum(value**4 for value in upper_weights),
                    scale,
                ),
            }
        )
    lower_weights, upper_weights = [], []
    for prime in primes:
        if prime > prime_bound:
            break
        lower, upper = logs[prime]
        lower_weights.append(lower // (prime - 1))
        upper_weights.append(ceil_div(upper, prime - 1))
    _, log_bound_upper = log_interval(prime_bound, scale, terms, log_two)
    logarithm = Fraction(log_bound_upper, scale)
    ratio = Fraction(prime_bound + 1, prime_bound)
    second_tail = ratio**2 * (logarithm**2 + 2 * logarithm + 2) / prime_bound
    fourth_tail = (
        ratio**4
        / prime_bound**3
        * (
            logarithm**4 / 3
            + 4 * logarithm**3 / 9
            + 4 * logarithm**2 / 9
            + 8 * logarithm / 27
            + Fraction(8, 81)
        )
    )
    second_tail_scaled = ceil_div(
        second_tail.numerator * scale**2, second_tail.denominator
    )
    fourth_tail_scaled = ceil_div(
        fourth_tail.numerator * scale**4, fourth_tail.denominator
    )
    limit = moment_record(
        sum(value**2 for value in lower_weights),
        sum(value**2 for value in upper_weights) + second_tail_scaled,
        sum(value**4 for value in lower_weights),
        sum(value**4 for value in upper_weights) + fourth_tail_scaled,
        scale,
    )
    coupling = []
    for n in coupling_indices:
        second_lower = second_upper = 0
        for prime in primes:
            if prime > n:
                break
            exponent = legendre_exponent(n, prime) - 2 * (prime == 2)
            numerator = n - exponent * (prime - 1)
            denominator = n * (prime - 1)
            lower, upper = logs[prime]
            lower_weight = numerator * lower // denominator
            upper_weight = ceil_div(numerator * upper, denominator)
            second_lower += lower_weight**2
            second_upper += upper_weight**2
        log_n_lower, log_n_upper = log_interval(n, scale, terms, log_two)
        normalized_lower = Fraction(n * second_lower, scale * log_n_upper)
        normalized_upper = Fraction(n * second_upper, scale * log_n_lower)
        coupling.append(
            {
                "n": n,
                "finite_coefficient_error": interval_record(
                    second_lower, second_upper, scale**2
                ),
                "n_times_error_over_log_n": interval_record(
                    (normalized_lower * scale).numerator
                    // (normalized_lower * scale).denominator,
                    ceil_div(
                        (normalized_upper * scale).numerator,
                        (normalized_upper * scale).denominator,
                    ),
                    scale,
                ),
            }
        )
    return {
        "log_scale": str(scale),
        "atanh_terms": terms,
        "prime_cutoff": prime_bound,
        "finite": finite,
        "limit": limit,
        "variance_tail_upper": interval_record(0, second_tail_scaled, scale**2),
        "fourth_weight_tail_upper": interval_record(0, fourth_tail_scaled, scale**4),
        "finite_coupling_errors": coupling,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Run two exact finite counts and rigorous logarithmic moment enclosures."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=64)
    parser.add_argument(
        "--moment-indices",
        type=int,
        nargs="+",
        default=[4, 10, 20, 50, 100, 1000, 10000, 100000, 1000000],
    )
    parser.add_argument(
        "--coupling-indices",
        type=int,
        nargs="+",
        default=[10, 100, 1000, 10000, 100000, 1000000],
    )
    parser.add_argument("--prime-cutoff", type=int, default=1000000)
    parser.add_argument("--digits", type=int, default=24)
    parser.add_argument("--atanh-terms", type=int, default=32)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if (
        args.through < 4
        or min(args.moment_indices) < 4
        or min(args.coupling_indices) < 4
        or args.prime_cutoff < 3
    ):
        parser.error("split and moment indices must be >=4 and prime cutoff >=3")
    if args.digits < 4 or args.atanh_terms < 1:
        parser.error("use at least four decimal digits and one atanh term")
    rows = []
    digest = sha256()
    keys = [
        "assignments",
        "macroscopic_log2",
        "macroscopic_log3over2",
        "ratio_at_most_2",
        "absolute_gap_at_most_n",
        "minimum_gap",
    ]
    for n in range(4, args.through + 1):
        first, second = gray_counts(n), mitm_counts(n)
        if first != second:
            raise ArithmeticError(f"independent split counts disagree at n={n}")
        rows.append({"n": n, **first})
        encoded = str(n) + "," + ",".join(str(first[key]) for key in keys) + "\n"
        digest.update(encoded.encode("ascii"))
    moments = moment_intervals(
        args.moment_indices,
        args.prime_cutoff,
        args.digits,
        args.atanh_terms,
        args.coupling_indices,
    )
    report = {
        "schema": "random-coprime-split-exact-v1",
        "count_methods": [
            "Legendre blocks and Gray-code enumeration",
            "trial-factor blocks and meet-in-the-middle divisor intervals",
        ],
        "count_hash_columns": ["n", *keys],
        "count_rows_sha256": digest.hexdigest(),
        "counts": rows,
        "moments": moments,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "through": args.through,
                "count_rows_sha256": digest.hexdigest(),
                "limit": moments["limit"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
