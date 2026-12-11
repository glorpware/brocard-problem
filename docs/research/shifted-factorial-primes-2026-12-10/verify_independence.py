#!/usr/bin/env python3
"""Finite checks of gcd, overlap bounds and the higher Wilson digit.

No analytic asymptotic or independence theorem is inferred from this run.
Uses exact integers and the standard library only.
"""

# --- Imports --- #
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def prime(p: int) -> bool:
    """Test primality by trial division up to the integer square root."""
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the verify independence calculations and report their results."""
    A = [factorial(n) + 1 for n in range(251)]
    pair_count = 0
    for i in range(1, 250):
        tail = 1
        for j in range(i + 1, 251):
            tail *= j
            g = gcd(A[i], A[j])
            assert g == gcd(A[i], tail - 1)
            assert g * g <= A[j]
            assert g <= tail - 1
            if j == i + 1:
                assert g == 1
            pair_count += 1
    windows = 0
    members = 0
    dominant = 0
    for N in (4, 10, 50, 100, 200, 500, 1000):
        H = isqrt(2 * N - 1)
        vals = [factorial(n) + 1 for n in range(N, N + H + 1)]
        total = prod(vals)
        windows += 1
        for i, a in enumerate(vals):
            others = total // a
            V = a // gcd(a, others)
            overlap = prod(gcd(a, b) for j, b in enumerate(vals) if j != i)
            distance = sum(abs(i - j) for j in range(H + 1))
            assert V * overlap >= a
            assert overlap <= (N + H) ** distance
            assert distance <= H * (H + 1) // 2
            if overlap < a:
                assert V > 1
                dominant += 1
            members += 1
    # Independent exact factorial calculations, not a forward/backward recurrence.
    wilson_count = reflection_count = 0
    F = [factorial(n) for n in range(1000)]
    for p in range(3, 1000, 2):
        if not prime(p):
            continue
        W = (F[p - 1] + 1) // p
        harmonic = [0]
        for k in range(1, p):
            harmonic.append((harmonic[-1] + pow(k, -1, p)) % p)
        for n in range(1, p):
            k = p - 1 - n
            a = F[n] + 1
            s = (-1) ** k * F[k]
            assert (a % p == 0) == (s % p == 1)
            if a % p:
                continue
            C = (s - 1) // p
            assert (a // p - W - C + harmonic[k]) % p == 0
            wilson_count += 1
            if n % 2 and n < k:
                b = F[k] + 1
                assert b % p == 0
                assert (a // p + b // p - W + harmonic[k]) % p == 0
                reflection_count += 1
    repeated = [(4, 5), (5, 11), (12, 13), (23, 47), (7, 71), (562, 563), (229, 613)]
    for n, p in repeated:
        a = factorial(n) + 1
        assert prime(p)
        assert a % p**2 == 0
        assert a % p**3 != 0
    print(f"gcd pairs: {pair_count}")
    print(
        f"overlap checks: {windows} windows, {members} members, "
        f"{dominant} strict certificates"
    )
    print(f"higher Wilson digit: {wilson_count} incidences for odd primes < 1000")
    print(f"reflected digit: {reflection_count} distinct reflected pairs")
    print(f"exact valuation two: {len(repeated)} recorded events")


if __name__ == "__main__":
    main()
