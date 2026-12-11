#!/usr/bin/env python3
"""Exact producer for one binary factorial depth opposite a prime power.

The proof note supplies r < 2*C(n), with
C(n)=2+sum(p-1 for odd primes p<=n). This script covers the finite range
4<=n<=23, with no independent height cutoff. It uses a sieve, Legendre
floors, iterative powers, and full prime-factor removal. A separately
written verifier uses different primes, depths, and smoothness tests.
"""

# --- Imports --- #
from __future__ import annotations

import hashlib
import json

# --- Helpers --- #


################################################################
def primes_up_to(limit: int) -> list[int]:
    """Return all primes at most limit using an Eratosthenes sieve."""
    is_prime = [True] * (limit + 1)
    is_prime[:2] = [False, False]
    for p in range(2, limit + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [p for p in range(2, limit + 1) if is_prime[p]]


################################################################
def binary_factorial_depth(n: int) -> int:
    """Compute v_2(n!/4) by Legendre's floor sum."""
    depth = -2
    quotient = n // 2
    while quotient:
        depth += quotient
        quotient //= 2
    return depth


################################################################
def is_smooth(value: int, primes: list[int]) -> bool:
    """Test complete smoothness by stripping each permitted prime."""
    if value < 1:
        return False
    for p in primes:
        while value % p == 0:
            value //= p
    return value == 1


# --- Entry point --- #


################################################################
# Ascending exponents need just one multiplication per new power.
def main() -> None:
    """Print a deterministic complete finite certificate."""
    rows: list[list[int]] = []
    signed_cases = 0
    for n in range(4, 24):
        primes = primes_up_to(n)
        cap = 2 * (2 + sum(p - 1 for p in primes if p != 2))
        modulus = 1 << binary_factorial_depth(n)
        for q in primes:
            if q == 2:
                continue
            y = 1
            for exponent in range(1, cap):
                y *= q
                for x in (y - 1, y + 1):
                    signed_cases += 1
                    if x % modulus == 0 and is_smooth(x, primes):
                        rows.append([n, x, y, q, exponent])
    rows.sort()
    encoded = "".join(",".join(map(str, row)) + "\n" for row in rows)
    if len(rows) != 27 or any(row[0] >= 10 for row in rows):
        raise RuntimeError("The finite classification differs from the proof note")
    anchors = []
    for n in (24, 25):
        forced = 1 << binary_factorial_depth(n)
        upper = 2 * n**4
        if forced < upper:
            raise RuntimeError("The analytic tail anchor fails")
        anchors.append({"n": n, "forced_power": forced, "upper_bound": upper})
    if 13**4 >= 2 * 12**4:
        raise RuntimeError("The step-two induction multiplier fails")
    print(
        json.dumps(
            {
                "method": "sieve, Legendre floors, iterative powers, prime removal",
                "range": {"n_min": 4, "n_max": 23, "exponent_bound": "r < 2*C(n)"},
                "signed_cases": signed_cases,
                "row_schema": ["n", "X", "Y", "q", "r"],
                "rows": rows,
                "row_count": len(rows),
                "sha256_csv_rows": hashlib.sha256(encoded.encode("ascii")).hexdigest(),
                "tail_anchors": anchors,
                "scope": (
                    "Finite enumeration and exact scalar anchors; the proof "
                    "supplies the unbounded tail."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
