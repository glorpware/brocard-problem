#!/usr/bin/env python3
"""Finite diagnostics: direct character-side checks, stable bands, collisions."""

# --- Imports --- #
import itertools
import json
from fractions import Fraction
from math import isqrt, prod

from internal_external_sieve import internal, make_pre, parity
from positive_prime_sieve import chi, kernel_a, primes_to

# --- Helpers --- #


################################################################
def direct_internal(n: int, d: int, D: int, ps: list[int]) -> bool:
    """Test the character conditions directly for an allocation d."""
    a = D // d
    for p in ps:
        if p > n:
            break
        if p == 2:
            continue
        if d % p == 0:
            ok = chi(-a, p) == 1
        elif a % p == 0:
            ok = chi(d, p) == 1
        else:
            ok = chi(d, p) == 1 or chi(-a, p) == 1
        if not ok:
            return False
    if n < 8:
        return True
    if D % 2 == 0:
        return a % 8 == 7 if d % 2 == 0 else d % 8 == 1
    return d % 8 == 1 or a % 8 == 7


################################################################
def valuation(n: int, p: int) -> int:
    """Compute the exponent of p in n! by floor division."""
    v = 0
    while n:
        n //= p
        v += n
    return v


# --- Entry point --- #


################################################################
def main() -> None:
    """Compare internal tests and check stable bands and collision bounds."""
    ps = primes_to(60)
    pre = make_pre(ps)
    allocation_checks = 0
    for n in range(4, 61):
        ds = kernel_a(n, ps)
        D = prod(ds)
        _, rows = internal(n, ps, ds, "a", pre)
        ix = {p: i for i, p in enumerate(ps)}
        for bits in itertools.product((0, 1), repeat=len(ds)):
            d = prod(p for p, b in zip(ds, bits, strict=False) if b)
            mask = sum(b << ix[p] for p, b in zip(ds, bits, strict=False))
            assert all(
                parity(row & mask) == rhs for _, row, rhs in rows
            ) == direct_internal(n, d, D, ps)
            allocation_checks += 1
    ps = primes_to(20000)
    band_windows = band_checks = 0
    for N in (64, 100, 256, 1000, 10000):
        for H in (1, 2, N // 100, N // 10, N // 3):
            if H < 1:
                continue
            J = min(N // (2 * H), isqrt(N) // 2)
            band_windows += 1
            seen = set()
            for j in range(1, J + 1):
                for p in ps:
                    if p > N // j:
                        break
                    # exact rational endpoints, plus p^2>N+H.
                    if p * (j + 1) <= N + H or p * p <= N + H:
                        continue
                    assert p not in seen
                    seen.add(p)
                    assert valuation(N, p) == j == valuation(N + H, p)
                    band_checks += 1
    collision_checks = 0
    for ms in ((2, 1, 1), (3, 1), (2, 2, 1), (3, 2, 1), (4, 3, 2, 1)):
        d = sum(ms)
        for j in range(1, 13):
            allowed = tuple(m for m in ms if j % m == 0)
            if not allowed:
                continue
            dp = sum(allowed)
            for ks in itertools.product(range(5), repeat=len(allowed)):
                K = sum(ks)
                L = sum(
                    Fraction(k * (k - 1), 2 * m)
                    for m, k in zip(allowed, ks, strict=False)
                )
                base = Fraction(K * K, 2 * d) - Fraction(K, 2)
                surplus = Fraction(K * K, 2) * (Fraction(1, dp) - Fraction(1, d))
                assert base + surplus <= L
                collision_checks += 1
    print(
        json.dumps(
            {
                "status": "PASS",
                "allocation_checks": allocation_checks,
                "allocation_indices": [4, 60],
                "band_windows": band_windows,
                "stable_prime_checks": band_checks,
                "collision_checks": collision_checks,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
