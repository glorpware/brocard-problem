"""Compare exact gcd-stratum interval counts with direct integer enumeration."""

# --- Imports --- #
from __future__ import annotations

import hashlib
import json
import math
from collections import Counter
from itertools import product

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def valuations(n: int) -> list[tuple[int, int]]:
    """Factor n! using trial primality and Legendre sums."""
    result = []
    for p in range(2, n + 1):
        if any(p % j == 0 for j in range(2, math.isqrt(p) + 1)):
            continue
        a, t = 0, n
        while t:
            t //= p
            a += t
        result.append((p, a))
    return result


################################################################
def integer_root(x: int, k: int) -> int:
    """Return the floor kth root by bisection."""
    lo, hi = 0, 1 << ((x.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= x:
            lo = mid
        else:
            hi = mid
    return lo


################################################################
def signed_divisors(primes: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return (squarefree divisor, Moebius sign) pairs."""
    terms = [(1, 1)]
    for p in primes:
        terms += [(q * p, -sign) for q, sign in terms]
    return terms


################################################################
def exact_count(lo: int, hi: int, h: int, terms: list[tuple[int, int]]) -> int:
    """Evaluate inclusion-exclusion on the interval (lo, hi]."""
    return sum(sign * (hi // (h * q) - lo // (h * q)) for q, sign in terms)


# --- Verification --- #


################################################################
def verify() -> dict[str, int | str]:
    """Exhaust every feasible stratum in a fixed suite of finite intervals."""
    cases = windows = strata = bases = period_windows = moment_checks = 0
    digest = hashlib.sha256()
    for n in range(2, 25):
        f = math.factorial(n)
        vals = valuations(n)
        assert math.prod(p**a for p, a in vals) == f
        for k in (2, 3, 4, 5, 8):
            caps = [(a + k - 1) // k for _, a in vals]
            period = math.prod(p**c for (p, _), c in zip(vals, caps, strict=True))
            root = integer_root(f, k)
            assert root**k < f < (root + 1) ** k
            intervals = [
                (0, 257),
                (max(0, root - 257), root),
                (root, root + 257),
                (max(0, period - 129), period + 128),
                (root, root + 1),
            ]
            if period <= 5000:
                intervals.append((0, period))
                period_windows += 1
            observed = [
                Counter(math.gcd(f, m**k) for m in range(lo + 1, hi + 1))
                for lo, hi in intervals
            ]
            # Local residue enumeration supplies an independent check of the
            # product model, including saturated prime exponents.
            local = [
                Counter(math.gcd(p**a, t**k) for t in range(1, p**c + 1))
                for (p, a), c in zip(vals, caps, strict=True)
            ]
            options = [
                [(p ** (k * j), p**j, p) for j in range(c)] + [(p**a, p**c, 1)]
                for (p, a), c in zip(vals, caps, strict=True)
            ]
            seen = set()
            mass_sum = error_budget = 0
            moments = [0, 0]
            sums = [0] * len(intervals)
            errors = [0] * len(intervals)
            for row in product(*options):
                d = math.prod(v[0] for v in row)
                h = math.prod(v[1] for v in row)
                primes = tuple(v[2] for v in row if v[2] > 1)
                assert d not in seen
                assert f % d == 0
                seen.add(d)
                terms = signed_divisors(primes)
                mass = period // h
                for p in primes:
                    assert mass % p == 0
                    mass = mass // p * (p - 1)
                assert mass == math.prod(
                    counter[v[0]] for counter, v in zip(local, row, strict=True)
                )
                mass_sum += mass
                error_budget += len(terms)
                for i, q in enumerate((1, 2)):
                    moments[i] += mass * d**q
                for i, (lo, hi) in enumerate(intervals):
                    count = exact_count(lo, hi, h, terms)
                    assert count == observed[i].get(d, 0)
                    error = abs(period * count - (hi - lo) * mass)
                    assert error <= period * len(terms)
                    if lo == 0 and hi == period:
                        assert count == mass
                    sums[i] += count
                    errors[i] += error
                    digest.update(f"{n}|{k}|{i}|{d:x}|{count:x}|{mass:x}\n".encode())
                    strata += 1
            assert mass_sum == period
            assert error_budget == math.prod(2 * c + 1 for c in caps)
            for i, (lo, hi) in enumerate(intervals):
                assert observed[i].keys() <= seen
                assert sums[i] == hi - lo
                assert errors[i] <= period * error_budget
                bases += hi - lo
            for i, q in enumerate((1, 2)):
                assert moments[i] == math.prod(
                    sum(v**q * count for v, count in counter.items())
                    for counter in local
                )
                moment_checks += 1
            cases += 1
            windows += len(intervals)
    return {
        "factorial_degree_pairs": cases,
        "integer_intervals": windows,
        "full_period_intervals": period_windows,
        "stratum_interval_comparisons": strata,
        "bases_enumerated": bases,
        "exact_model_moment_checks": moment_checks,
        "sha256": digest.hexdigest(),
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(verify(), indent=2, sort_keys=True))
