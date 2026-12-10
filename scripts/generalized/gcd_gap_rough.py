"""Finite exact checks for J8 rough-square sieve and quadratic norm bound.

No third-party dependencies. This does not test abc or an asymptotic claim.
Run without Python -O; output is deterministic JSON.
"""

# --- Imports --- #
import hashlib
import json
import math
from collections import defaultdict
from fractions import Fraction
from functools import cache

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
type Pair = tuple[int, int]


# --- Helpers --- #


################################################################
def tau_by_pairs(n: int) -> int:
    """Count divisors by pairing across the square root."""
    return sum(
        1 if j * j == n else 2 for j in range(1, math.isqrt(n) + 1) if n % j == 0
    )


################################################################
def norm_checks() -> dict[str, int | str]:
    """Compare solution-by-target and solution-by-parameter enumerations."""
    limit, bound = 1200, 80
    coeffs = [a for a in range(-bound, bound + 1) if a]
    primary: dict[Pair, list[Pair]] = defaultdict(list)
    reference: dict[Pair, list[Pair]] = defaultdict(list)
    tau = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            tau[n] += 1
    for y in range(1, limit + 1):
        assert tau[y] == tau_by_pairs(y)
        lo = math.isqrt((y - 1) // 4) + 1
        hi = math.isqrt(9 * y) // 2
        for a in coeffs:
            for t in range(lo, hi + 1):
                b, r = divmod(t * t - y, a)
                if r == 0 and b > 0 and math.isqrt(b) ** 2 == b:
                    primary[y, a].append((t, math.isqrt(b)))
    # Enumerate (a,t,z) first, derive y, and apply the shell inequalities.
    for a in coeffs:
        for t in range(1, math.isqrt(9 * limit) // 2 + 1):
            b = t * t - 1 if a > 0 else limit - t * t
            if b < 0:
                continue
            for z in range(1, math.isqrt(b // abs(a)) + 1):
                y = t * t - a * z * z
                if 1 <= y <= limit and y <= 4 * t * t <= 9 * y:
                    reference[y, a].append((t, z))
    assert dict(primary) == dict(reference)
    digest = hashlib.sha256()
    ratio = Fraction(0)
    total = 0
    for (y, a), rows in sorted(primary.items()):
        assert len(rows) <= 6 * tau[y]
        if a > 0:
            assert len(rows) <= 2 * tau[y]
        total += len(rows)
        ratio = max(ratio, Fraction(len(rows), tau[y]))
        line = json.dumps([y, a, rows], separators=(",", ":"))
        digest.update((line + "\n").encode())
    return {
        "Y_max": limit,
        "absolute_coefficient_max": bound,
        "coefficient_target_cells": limit * len(coeffs),
        "nonempty_cells": len(primary),
        "solutions": total,
        "max_observed_count_over_tau": str(ratio),
        "solution_stream_sha256": digest.hexdigest(),
    }


################################################################
def primes_up_to(n: int) -> list[int]:
    """Return a sieve of Eratosthenes."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


################################################################
def valuation(n: int, p: int) -> int:
    """Return the p-adic valuation of a positive integer."""
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


################################################################
def cube_root(n: int) -> int:
    """Return the integer floor cube root."""
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


################################################################
def progression(lo: int, hi: int, residue: int, step: int, sign: int) -> list[int]:
    """Take at most 64 consecutive progression points near the root."""
    first = lo + (residue - lo) % step
    last = hi - (hi - residue) % step
    if sign > 0:
        last = min(last, first + 63 * step)
    else:
        first = max(first, last - 63 * step)
    return list(range(first, last + 1, step))


################################################################
def repeated_primes(n: int, cutoff: int, primes: list[int]) -> set[int]:
    """Find repeated primes above cutoff by trial factorization."""
    result: set[int] = set()
    for p in primes:
        if p * p > n:
            break
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e >= 2 and p > cutoff:
            result.add(p)
    return result


################################################################
@cache
def square_roots_mod_p2(y: int, p: int) -> tuple[int, ...]:
    """Use simple-root Hensel lifting, for odd p not dividing y."""
    assert p > 2
    assert y % p
    return tuple(
        r + p * (((y - r * r) // p) * pow(2 * r, -1, p) % p)
        for r in range(1, p)
        if (r * r - y) % p == 0
    )


################################################################
def sieve_checks() -> dict[str, int | str]:
    """Compare trial factoring, progression roots and cofactor reconstruction."""
    nmax = 13
    primes = primes_up_to(math.isqrt(2 * math.factorial(nmax)) + 1)
    prime_set = set(primes)
    counts = dict.fromkeys(
        (
            "shells",
            "candidates",
            "base_repeat_positions",
            "gap_repeat_positions",
            "small_gap_prime_hits",
            "large_gap_prime_hits",
            "nonempty_large_tails",
            "cofactor_cells",
            "cofactor_solutions",
            "base_prime_hits",
        ),
        0,
    )
    digest = hashlib.sha256()
    for n in range(4, nmax + 1):
        f = math.factorial(n)
        hmax = math.prod(p ** (valuation(f, p) // 2) for p in primes if p <= n)
        for h in sorted({1, 2 ** (valuation(f, 2) // 2), hmax}):
            y = f // (h * h)
            assert y * h * h == f
            assert math.isqrt(y) ** 2 != y
            tau = math.prod(valuation(y, p) + 1 for p in primes if p <= n)
            for step in (1, 2, 6, 12, 30):
                if n < 5 and step == 30:
                    continue
                for residue in sorted({0, 1 % step, step // 2, step - 1}):
                    c = math.gcd(step, residue * residue - y)
                    q = math.gcd(step, residue)
                    for sign in (-1, 1):
                        lo = (
                            math.isqrt(y - 1) + 1
                            if sign > 0
                            else math.isqrt((y - 1) // 4) + 1
                        )
                        hi = math.isqrt(9 * y) // 2 if sign > 0 else math.isqrt(y - 1)
                        ts = progression(lo, hi, residue, step, sign)
                        if not ts:
                            continue
                        w = len(ts)
                        gaps = [sign * (t * t - y) for t in ts]
                        assert all(d > 0 and d % c == 0 for d in gaps)
                        assert all(t % q == 0 and y <= 4 * t * t <= 9 * y for t in ts)
                        vs = [d // c for d in gaps]
                        v = max(vs)
                        u = ts[-1] // q
                        z = max(n, cube_root(v))
                        # Method A: trial factor each value; record every prime hit.
                        base = {
                            (t, p)
                            for t in ts
                            for p in repeated_primes(t // q, n, primes)
                        }
                        all_gap = {
                            (t, p)
                            for t, d in zip(ts, vs, strict=True)
                            for p in repeated_primes(d, n, primes)
                        }
                        # Method B, base: solve linear congruences in the AP index.
                        base_sieve: set[Pair] = set()
                        for p in primes:
                            if p * p > u:
                                break
                            if p <= n:
                                continue
                            p2 = p * p
                            j = (-(ts[0] // q) * pow(step // q, -1, p2)) % p2
                            base_sieve.update((ts[i], p) for i in range(j, w, p2))
                        assert base == base_sieve
                        # Method B, small gap: roots modulo p^2, then AP indices.
                        small: set[Pair] = set()
                        for p in primes:
                            if p > z:
                                break
                            if p <= n:
                                continue
                            roots = square_roots_mod_p2(y, p)
                            assert len(roots) <= 2
                            p2 = p * p
                            for root in roots:
                                assert (root * root - y) % p2 == 0
                                j = ((root - ts[0]) * pow(step, -1, p2)) % p2
                                small.update((ts[i], p) for i in range(j, w, p2))
                        # Method B, large gap: enumerate the complementary coefficient
                        # d, then reconstruct z^2=V/d without factoring V.
                        large: set[Pair] = set()
                        cells = v // (z * z)
                        norm_solutions = 0
                        for d in range(1, cells + 1):
                            hits = 0
                            for t, value in zip(ts, vs, strict=True):
                                quotient, rem = divmod(value, d)
                                if rem or not quotient:
                                    continue
                                a = math.isqrt(quotient)
                                if a > z and a * a == quotient:
                                    assert t * t - sign * c * d * a * a == y
                                    hits += 1
                                    if a in prime_set:
                                        large.add((t, a))
                            assert hits <= 6 * tau
                            norm_solutions += hits
                        assert small == {(t, p) for t, p in all_gap if p <= z}
                        assert large == {(t, p) for t, p in all_gap if p > z}
                        bad_base = len({t for t, _ in base})
                        bad_gap = len({t for t, _ in all_gap})
                        bad_small = len({t for t, _ in small})
                        bad_large = len({t for t, _ in large})
                        assert n * bad_base <= w + n * math.isqrt(u)
                        assert n * bad_small <= 2 * w + 2 * n * z
                        assert bad_large <= 6 * tau * cells
                        assert n * bad_gap <= 2 * w + 2 * n * z + 6 * n * tau * cells
                        counts["shells"] += 1
                        counts["candidates"] += w
                        counts["base_repeat_positions"] += bad_base
                        counts["gap_repeat_positions"] += bad_gap
                        counts["base_prime_hits"] += len(base)
                        counts["small_gap_prime_hits"] += len(small)
                        counts["large_gap_prime_hits"] += len(large)
                        counts["nonempty_large_tails"] += bool(large)
                        counts["cofactor_cells"] += cells
                        counts["cofactor_solutions"] += norm_solutions
                        row = [
                            n,
                            h,
                            step,
                            residue,
                            c,
                            q,
                            sign,
                            ts,
                            z,
                            sorted(base),
                            sorted(small),
                            sorted(large),
                            norm_solutions,
                        ]
                        line = json.dumps(row, separators=(",", ":"))
                        digest.update((line + "\n").encode())
    return {
        "n_min": 4,
        "n_max": nmax,
        **counts,
        "comparison_stream_sha256": digest.hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the full finite evidence, with no floating-point acceptance tests."""
    print(
        json.dumps(
            {
                "quadratic_norm": norm_checks(),
                "factorial_progressions": sieve_checks(),
                "scope": (
                    "Exact finite counts and inequalities only; "
                    "no abc or asymptotic test."
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
