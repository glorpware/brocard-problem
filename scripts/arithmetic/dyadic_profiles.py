"""Reproduce A11 joint factorial-parity tables with independent exact methods.

Method A uses Eratosthenes and Legendre's formula. Method B uses a linear
smallest-prime-factor sieve and updates factorial parity by factoring each
successive integer. The complete prime lists in every profile must agree.
Logarithms are presentation only; integer log brackets and coefficient
enclosures are recorded separately. No finite table proves an asymptotic.

The committed record is written from the repository root with

    python scripts/arithmetic/dyadic_profiles.py \
        --output docs/data/a11-dyadic-profiles.json

A checksum of that whole file also covers its floating-point diagnostic fields
(`log_mass_over_n_approx`, `midpoint_approx`), which depend on the platform's
logarithm. The `complete_lists_sha256` value of each table depends on integers only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from array import array
from fractions import Fraction
from pathlib import Path
from typing import Any

Groups = tuple[tuple[int, ...], ...]
LOG_SCALE = 128
COEFFICIENT_BITS = 80


def validate(n: int, scales: int) -> None:
    """Reject nonpositive factorial indices and unsupported profile widths."""
    if n < 1 or not 1 <= scales <= 16:
        raise ValueError("require n >= 1 and 1 <= scales <= 16")


def eratosthenes(limit: int) -> list[int]:
    """Return primes by crossing off multiples in an Eratosthenes sieve."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[: min(2, limit + 1)] = b"\x00" * min(2, limit + 1)
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            count = (limit - p * p) // p + 1
            sieve[p * p : limit + 1 : p] = b"\x00" * count
    return [p for p in range(2, limit + 1) if sieve[p]]


def linear_spf(limit: int) -> tuple[array[int], list[int]]:
    """Independently produce smallest prime factors by the linear sieve."""
    factors = array("I", [0]) * (limit + 1)
    primes: list[int] = []
    for value in range(2, limit + 1):
        if not factors[value]:
            factors[value] = value
            primes.append(value)
        for prime in primes:
            composite = value * prime
            if composite > limit or prime > factors[value]:
                break
            factors[composite] = prime
    return factors, primes


def factorial_valuation(n: int, prime: int) -> int:
    """Evaluate Legendre's sum by repeated integer division."""
    total = 0
    while n:
        n //= prime
        total += n
    return total


def legendre_groups(n: int, scales: int, *, full: bool = False) -> Groups:
    """Group primes by the parities of n!, (2n)!, ..., (2^(s-1)n)!."""
    validate(n, scales)
    bound = n << (scales - 1)
    groups: list[list[int]] = [[] for _ in range(1 << scales)]
    for prime in eratosthenes(bound if full else n):
        profile = 0
        for exponent in range(scales):
            profile = (profile << 1) | (factorial_valuation(n << exponent, prime) % 2)
        groups[profile].append(prime)
    return tuple(tuple(group) for group in groups)


def recurrence_groups(n: int, scales: int, *, full: bool = False) -> Groups:
    """Compute the same complete lists by factoring successive multipliers."""
    validate(n, scales)
    bound = n << (scales - 1)
    factors, primes = linear_spf(bound)
    selected = primes if full else [p for p in primes if p <= n]
    parity = bytearray(bound + 1)
    profiles = dict.fromkeys(selected, 0)
    previous = 1
    for exponent in range(scales):
        checkpoint = n << exponent
        for multiplier in range(previous + 1, checkpoint + 1):
            remaining = multiplier
            while remaining > 1:
                prime = factors[remaining]
                parity[prime] ^= 1
                remaining //= prime
        for prime in selected:
            profiles[prime] = (profiles[prime] << 1) | parity[prime]
        previous = checkpoint
    groups: list[list[int]] = [[] for _ in range(1 << scales)]
    for prime in selected:
        groups[profiles[prime]].append(prime)
    return tuple(tuple(group) for group in groups)


def verify_case(n: int, scales: int, *, full: bool = False) -> Groups:
    """Compare complete lists and the quotient formula above its cutoff."""
    left = legendre_groups(n, scales, full=full)
    right = recurrence_groups(n, scales, full=full)
    if left != right:
        raise AssertionError(f"independent parity methods disagree at {(n, scales)}")
    bound = n << (scales - 1)
    modulus = 1 << scales
    for profile, primes in enumerate(left):
        for prime in primes:
            if prime * prime > bound and (bound // prime) % modulus != profile:
                raise AssertionError("large-prime quotient/profile mismatch")
    return left


def coefficient_enclosure(
    scales: int, profile: int, terms: int = 4096, bits: int = COEFFICIENT_BITS
) -> tuple[Fraction, Fraction]:
    """Bound the p<=n coefficient by exact rational arithmetic.

    With A=2^(s-1), q=2A and k0 the first k>=A of residue profile,
    c=A*sum_j 1/((k0+q*j)*(k0+q*j+1)). After J terms, K=k0+q*J.
    Telescoping comparisons bound the remaining tail between 1/(2K)
    and 1/(2(K-q+1)). Outward rounding has denominator 2^bits.
    """
    validate(1, scales)
    modulus = 1 << scales
    if not 0 <= profile < modulus or terms < 1 or bits < 1:
        raise ValueError("invalid profile, term count, or precision")
    half = modulus // 2
    start = half + (profile - half) % modulus
    unit = 1 << bits
    lower = 0
    upper = 0
    for index in range(terms):
        k = start + modulus * index
        numerator = unit * half
        denominator = k * (k + 1)
        lower += numerator // denominator
        upper += (numerator + denominator - 1) // denominator
    stop = start + modulus * terms
    lower += unit // (2 * stop)
    tail_denominator = 2 * (stop - modulus + 1)
    upper += (unit + tail_denominator - 1) // tail_denominator
    return Fraction(lower, unit), Fraction(upper, unit)


def exact_log_brackets(primes: tuple[int, ...]) -> tuple[int, int]:
    """Bracket LOG_SCALE times log_2 of the profile product using integers."""
    lower = sum((prime**LOG_SCALE).bit_length() - 1 for prime in primes)
    return lower, lower + len(primes)


def fraction_json(value: Fraction) -> dict[str, int]:
    """Serialize an exact rational independently of decimal formatting."""
    return {"numerator": value.numerator, "denominator": value.denominator}


def summarize(n: int, scales: int, groups: Groups) -> dict[str, Any]:
    """Record exact counts, integer log brackets, and diagnostic decimals."""
    records: list[dict[str, Any]] = []
    digest = hashlib.sha256()
    for profile, primes in enumerate(groups):
        encoding = f"{profile}:" + ",".join(str(prime) for prime in primes) + "\n"
        digest.update(encoding.encode("ascii"))
        lower, upper = exact_log_brackets(primes)
        records.append(
            {
                "profile": format(profile, f"0{scales}b"),
                "prime_count": len(primes),
                "scaled_log2_lower": lower,
                "scaled_log2_upper": upper,
                "log_mass_over_n_approx": math.fsum(map(math.log, primes)) / n,
            }
        )
    return {
        "n": n,
        "scales": scales,
        "prime_universe": "p <= n",
        "complete_lists_sha256": digest.hexdigest(),
        "profiles": records,
    }


def reproduce(exhaustive_limit: int, samples: list[int]) -> dict[str, Any]:
    """Run exact dual checks, then produce the tables used in the notes."""
    if exhaustive_limit < 1 or any(n < 1 for n in samples):
        raise ValueError("all limits and sample indices must be positive")
    cases = 0
    # Both prime universes are checked; published tables use p <= n.
    for n in range(1, exhaustive_limit + 1):
        for scales in range(1, 6):
            for full in (False, True):
                verify_case(n, scales, full=full)
                cases += 1
    tables = []
    for n in samples:
        for scales in (2, 3, 5):
            tables.append(summarize(n, scales, verify_case(n, scales)))
    coefficients: dict[str, Any] = {}
    for scales in (1, 2, 3, 5):
        entries = []
        for profile in range(1 << scales):
            lower, upper = coefficient_enclosure(scales, profile)
            entries.append(
                {
                    "profile": format(profile, f"0{scales}b"),
                    "lower": fraction_json(lower),
                    "upper": fraction_json(upper),
                    "midpoint_approx": float((lower + upper) / 2),
                }
            )
        coefficients[str(scales)] = entries
    return {
        "schema_version": 1,
        "exhaustive": {
            "n_min": 1,
            "n_max": exhaustive_limit,
            "scales": [1, 2, 3, 4, 5],
            "prime_universes": ["p <= n", "p <= 2^(s-1)n"],
            "cases": cases,
            "complete_prime_lists_agree": True,
            "large_prime_quotient_identity_agrees": True,
        },
        "methods": [
            "Eratosthenes sieve and independent Legendre divisions at each scale",
            "linear SPF sieve and parity updates while multiplying successive integers",
        ],
        "log_scale": LOG_SCALE,
        "decimal_values_are_diagnostics": True,
        "coefficient_terms": 4096,
        "coefficient_rounding_bits": COEFFICIENT_BITS,
        "coefficients": coefficients,
        "tables": tables,
    }


def main() -> None:
    """Write a deterministic JSON record, or emit a compact verification summary."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive-limit", type=int, default=300)
    parser.add_argument("--samples", type=int, nargs="+", default=[1000, 10000, 100000])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = reproduce(args.exhaustive_limit, args.samples)
    serialized = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    summary = {
        "exhaustive": result["exhaustive"],
        "sample_tables": len(result["tables"]),
    }
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
