#!/usr/bin/env python3
"""Exact one-prime-support certificates for a single factorial valuation.

For n >= 4, one member is Y = q**r (q prime, r >= 1), and the other is
X = Y + delta, delta in {-1, 1}. Both must be n-smooth and X must carry
v_p(n!/4), for p in {2, 3, 5}. The accompanying proof gives r < n*n
and excludes n >= 24, 48, 125 respectively, without Zsigmondy's theorem.

The primary method uses Legendre, an Eratosthenes sieve, an LTE filter,
and trial removal of prime powers. The reference method uses factorials,
trial-division primes, a full exponent modular recurrence, and repeated
gcd with a primorial. Their finite acceptance decisions are independent.

Examples:
    python3 scripts/arithmetic/sparse_support_rank_one.py --method primary
    python3 scripts/arithmetic/sparse_support_rank_one.py --method reference
    python3 scripts/arithmetic/sparse_support_rank_one.py --method both
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
TAIL_STARTS = ((2, 24), (3, 48), (5, 125))


# --- Arithmetic checks --- #
################################################################
def valuation(value: int, prime: int) -> int:
    """Finite valuation of a positive integer; zero is never accepted."""
    if value <= 0 or prime < 2:
        raise ValueError("valuation requires a positive integer and prime >= 2")
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


################################################################
def factorial_target(n: int, prime: int) -> int:
    """Compute the required factorial depth."""
    quotient, exponent = n, 0
    while quotient:
        quotient //= prime
        exponent += quotient
    return exponent - (2 if prime == 2 else 0)


################################################################
def sieve_primes(n: int) -> list[int]:
    """List primes with a sieve."""
    composite = bytearray(n + 1)
    for divisor in range(2, isqrt(n) + 1):
        if not composite[divisor]:
            for multiple in range(divisor * divisor, n + 1, divisor):
                composite[multiple] = 1
    return [value for value in range(2, n + 1) if not composite[value]]


################################################################
def trial_primes(n: int) -> list[int]:
    """List primes by trial division."""
    return [
        value
        for value in range(2, n + 1)
        if all(value % divisor for divisor in range(2, isqrt(value) + 1))
    ]


################################################################
def smooth_by_division(value: int, primes: list[int]) -> bool:
    """Strip the allowed prime factors."""
    if value < 1:
        return False
    for prime in primes:
        while value % prime == 0:
            value //= prime
    return value == 1


################################################################
def smooth_by_gcd(value: int, primorial: int) -> bool:
    """Strip shared factors with the primorial."""
    if value < 1:
        return False
    while value > 1:
        common = gcd(value, primorial)
        if common == 1:
            return False
        value //= common
    return True


################################################################
def necessary_exponent_step(base: int, prime: int, target: int) -> int:
    """An LTE necessary condition for p**target | base**(2*r)-1."""
    if target == 0:
        return 1
    if base == prime:
        raise ValueError("a positive target excludes base == prime")
    if prime == 2:
        return 1 << max(0, target - valuation(base * base - 1, 2))
    order = next(
        exponent for exponent in range(1, prime) if pow(base, exponent, prime) == 1
    )
    local = valuation(base**order - 1, prime)
    return order // gcd(order, 2) * int(prime ** max(0, target - local))


################################################################
def tail_certificate(method: str) -> list[dict[str, object]]:
    """Verify the large-index bounds for each prime."""
    certificates: list[dict[str, object]] = []
    for prime, start in TAIL_STARTS:
        block = []
        for n in range(start, start + prime):
            target = (
                factorial_target(n, prime)
                if method == "primary"
                else valuation(factorial(n) // 4, prime)
            )
            forced, cap = prime**target, n ** (2 * prime)
            if not forced > cap:
                raise AssertionError(("endpoint failure", prime, n, forced, cap))
            block.append({"n": n, "target": target, "forced": forced, "cap": cap})
        step_margin = prime * start ** (2 * prime) - (start + prime) ** (2 * prime)
        if step_margin <= 0:
            raise AssertionError(("propagation failure", prime, step_margin))
        certificates.append(
            {
                "p": prime,
                "tail_start": start,
                "endpoint_block": block,
                "step_margin": step_margin,
            }
        )
    return certificates


################################################################
def exponent_ceiling_certificate(method: str) -> dict[str, object]:
    """Check the exponent ceiling by the chosen method."""
    small_cases = []
    for n in range(4, 8):
        primes = sieve_primes(n) if method == "primary" else trial_primes(n)
        twice_sum = 2 * sum(prime - 1 for prime in primes)
        margin = 2 ** (n * n - twice_sum) - 2 * n * n
        if margin <= 0:
            raise AssertionError(("small exponent ceiling failure", n))
        small_cases.append({"n": n, "twice_prime_sum": twice_sum, "margin": margin})
    # For n>=8, 2*S_n <= n*(n-1), and 2**n > 2*n*n propagates.
    if not 2**8 > 2 * 8**2 or not 9**2 < 2 * 8**2:
        raise AssertionError("exponent ceiling tail failure")
    return {"bound": "r < n*n for n >= 4", "small_cases": small_cases, "tail_start": 8}


################################################################
def controls(method: str) -> None:
    """Exercise the smoothness tests on known cases."""
    if method == "primary":
        ################################################################
        def smooth(value: int, n: int) -> bool:
            """Check smoothness with direct division."""
            return smooth_by_division(value, sieve_primes(n))
    else:
        ################################################################
        def smooth(value: int, n: int) -> bool:
            """Check smoothness with the reference method."""
            return smooth_by_gcd(value, prod(trial_primes(n)))

    for value, n, expected in (
        (1, 2, True),
        (2400, 7, True),
        (13, 11, False),
        (14, 5, False),
    ):
        if smooth(value, n) != expected:
            raise AssertionError(("smoothness control", value, n, expected))
    positive_controls = ((2, 9, 7, 4, -1), (3, 8, 5, 3, 1), (5, 14, 7, 2, 1))
    for prime, n, base, exponent, delta in positive_controls:
        value = base**exponent + delta
        if not smooth(value, n) or value % (prime ** factorial_target(n, prime)):
            raise AssertionError(("endpoint witness control", prime, n))


################################################################
def run_primary() -> dict[str, object]:
    """Enumerate possible prime powers with the primary test."""
    controls("primary")
    results: list[dict[str, object]] = []
    for prime, tail_start in TAIL_STARTS:
        rows: list[list[int]] = []
        tested_exponents = 0
        for n in range(4, tail_start):
            target = factorial_target(n, prime)
            modulus = prime**target
            primes = sieve_primes(n)
            for base in primes:
                if target > 0 and base == prime:
                    continue
                step = necessary_exponent_step(base, prime, target)
                for exponent in range(step, n * n, step):
                    tested_exponents += 1
                    power = base**exponent
                    for delta in (-1, 1):
                        value = power + delta
                        if value % modulus == 0 and smooth_by_division(value, primes):
                            rows.append([n, base, exponent, delta])
        results.append(result_record(prime, tail_start, rows, tested_exponents))
    return {
        "method": "primary",
        "exponent_ceiling_certificate": exponent_ceiling_certificate("primary"),
        "tail_certificates": tail_certificate("primary"),
        "results": results,
    }


################################################################
def run_reference() -> dict[str, object]:
    """Repeat the enumeration using independent arithmetic."""
    controls("reference")
    results: list[dict[str, object]] = []
    for prime, tail_start in TAIL_STARTS:
        rows: list[list[int]] = []
        tested_exponents = 0
        for n in range(4, tail_start):
            target = valuation(factorial(n) // 4, prime)
            modulus = prime**target
            primes = trial_primes(n)
            primorial = prod(primes)
            for base in primes:
                # This method deliberately does not use the LTE filter.
                residue = 1 % modulus
                for exponent in range(1, n * n):
                    tested_exponents += 1
                    residue = residue * base % modulus
                    for delta in (-1, 1):
                        if (residue + delta) % modulus == 0:
                            value = base**exponent + delta
                            if smooth_by_gcd(value, primorial):
                                rows.append([n, base, exponent, delta])
        results.append(result_record(prime, tail_start, rows, tested_exponents))
    return {
        "method": "reference",
        "exponent_ceiling_certificate": exponent_ceiling_certificate("reference"),
        "tail_certificates": tail_certificate("reference"),
        "results": results,
    }


################################################################
def result_record(
    prime: int, tail_start: int, rows: list[list[int]], tested: int
) -> dict[str, object]:
    """Summarize sorted solutions and their exponent range."""
    rows.sort()
    indices = sorted({row[0] for row in rows})
    return {
        "p": prime,
        "index_domain": [4, tail_start - 1],
        "exponent_bound": "1 <= r < n*n",
        "tested_exponents": tested,
        "indices": indices,
        "tuple_count": len(rows),
        "tuple_columns": ["n", "prime_base", "exponent", "delta"],
        "tuples": rows,
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare selected methods and print the census."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--method", choices=("primary", "reference", "both"), default="both"
    )
    args = parser.parse_args()
    if args.method == "primary":
        output = run_primary()
    elif args.method == "reference":
        output = run_reference()
    else:
        primary, reference = run_primary(), run_reference()
        if primary["tail_certificates"] != reference["tail_certificates"]:
            raise AssertionError("tail certificate disagreement")
        if (
            primary["exponent_ceiling_certificate"]
            != reference["exponent_ceiling_certificate"]
        ):
            raise AssertionError("exponent ceiling certificate disagreement")
        assert isinstance(primary["results"], list)
        assert isinstance(reference["results"], list)
        for first, second in zip(primary["results"], reference["results"], strict=True):
            if first["tuples"] != second["tuples"]:
                raise AssertionError(("finite classification disagreement", first["p"]))
        output = {"agreement": True, "primary": primary, "reference": reference}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
