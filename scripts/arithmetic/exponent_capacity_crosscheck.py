"""Recheck exponent-layer certificates using fixed-point integer intervals.

This implementation does not import the first certificate or use
Fraction or floating point. The analytic inputs are shared.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import cache
from math import isqrt
from pathlib import Path

# --- Configuration --- #
SCALE = 10**18
OLD_SCALE = 10**12
N0 = 10**9
KS = (1, 10, 100, 1000, 5000, 10000, 14450, 20000, 28900)


# --- Helpers --- #


################################################################
def require(condition: bool, message: str) -> None:
    """Keep every certificate check enabled under Python -O."""
    if not condition:
        raise ArithmeticError(message)


################################################################
def ceil_div(a: int, b: int) -> int:
    """Return the upward-rounded quotient for a positive denominator."""
    return -(-a // b)


################################################################
@cache
def reduced_log(a: int, b: int) -> tuple[int, int]:
    """Enclose log(a/b) on a 10^18 grid for 1 <= a/b <= 2.

    Use -log(1-t) = sum(t^j/j), with t = (a-b)/a <= 1/2.
    After 80 terms the tail is at most 2*t^81/81.
    Each power and term is rounded outward with integer arithmetic.
    """
    require(0 < b <= a <= 2 * b, "log domain")
    num = a - b
    pl = pu = SCALE
    lo = hi = 0
    for j in range(1, 81):
        pl = pl * num // a
        pu = ceil_div(pu * num, a)
        lo += pl // j
        hi += ceil_div(pu, j)
    pu = ceil_div(pu * num, a)
    return lo, hi + ceil_div(2 * pu, 81)


################################################################
@cache
def log_int(n: int) -> tuple[int, int]:
    """Use binary range reduction and the independent logarithm enclosure."""
    require(n >= 1, "positive logarithm argument")
    j = n.bit_length() - 1
    lo, hi = reduced_log(n, 1 << j)
    lo2, hi2 = reduced_log(2, 1)
    return lo + j * lo2, hi + j * hi2


################################################################
def primes_to(limit: int) -> list[int]:
    """Generate primes by trial division, rather than a sieve."""
    primes: list[int] = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes[: bisect_right(primes, isqrt(n))]):
            primes.append(n)
    return primes


################################################################
def harmonic(k: int) -> tuple[int, int]:
    """Enclose the harmonic sum with termwise directed rounding."""
    return (
        sum(SCALE // j for j in range(1, k + 1)),
        sum(ceil_div(SCALE, j) for j in range(1, k + 1)),
    )


################################################################
def height() -> tuple[int, int]:
    """Enclose the height lower-bound expression at n=10^9."""
    l10, u10 = log_int(10)
    l2, u2 = log_int(2)
    return (
        ((9 * l10 - SCALE) * N0 - 3 * u2) // (2 * N0),
        ceil_div((9 * u10 - SCALE) * N0 - 3 * l2, 2 * N0),
    )


################################################################
def capacity(k: int) -> tuple[int, int]:
    """Enclose B_k = (1+2e-8) H_k - .99 k/(k+1)."""
    require((k + 1) ** 2 <= N0, "square-root cutoff domain")
    require(32768 * (k + 1) <= N0, "Chebyshev lower-bound domain")
    hl, hu = harmonic(k)
    a, b = 99 * k * SCALE, 100 * (k + 1)
    return (
        50_000_001 * hl // 50_000_000 - ceil_div(a, b),
        ceil_div(50_000_001 * hu, 50_000_000) - a // b,
    )


################################################################
def check_tail_identities() -> int:
    """Compare complete prime exponent profiles, including cutoff endpoints."""
    primes = primes_to(1000)
    cases = 0
    for n in range(4, 1001):
        ps = primes[: bisect_right(primes, n)]
        exponents: dict[int, int] = {}
        for p in ps[1:]:
            e, q = 0, n
            while q:
                q //= p
                e += q
            exponents[p] = e
        for k in range(1, isqrt(n)):
            low = {p: e for p, e in exponents.items() if 1 <= e <= k}
            tail: Counter[int] = Counter()
            start = bisect_right(ps, n // (k + 1))
            for j in range(1, k + 1):
                tail.update(ps[start : bisect_right(ps, n // j)])
            require(low == dict(tail), f"tail profile differs at {(n, k)}")
            cases += 1
    return cases


################################################################
def check_uniform_constants() -> None:
    """Verify ELC3's inequalities with independently rounded logarithms."""
    l2, u2 = log_int(2)
    require(15 * l2 > 10 * SCALE, "lower theta domain")
    require(9 * log_int(10)[0] > 20 * SCALE, "t>10")
    require(u2 < SCALE, "log 2 < 1")
    require(
        1000 * (harmonic(1000)[1] - log_int(1000)[0]) < 578 * SCALE,
        "harmonic error",
    )
    require(
        10000 * (log_int(91)[1] - log_int(100)[0]) < -943 * SCALE,
        "log .91",
    )
    # .024334 * (10+.578) / 10^3 < .000258; .99*1000/1001 > .989.
    require(24334 * 10578 < 258 * 10**6, "theta upper error")
    require(99 * 1000 * 1000 > 989 * 100 * 1001, "theta subtraction")
    # -.0943 + .578 + .000258 - .989 = -.505042.
    require(505042 * 2 * N0 > 10**6 * (N0 + 3), "uniform margin")
    # k=floor(c*sqrt(n)), c=.91 or .455, and n>=N0.
    require(455 * isqrt(N0) >= 1000 * 1001, "k >= 1000")
    require(isqrt(N0) >= 1000, "k+1 <= .911 sqrt(n)")
    require(1000 * isqrt(N0) > 32768 * 911, "y >= 32768")


# --- Entry point --- #


################################################################
def main() -> None:
    """Compare the independently certified counts and original lower margins."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    raw = args.reference.read_bytes()
    data = json.loads(raw)
    require(data["n0"] == N0 and data["scale"] == OLD_SCALE, "reference scale")
    require(tuple(row["k"] for row in data["rows"]) == KS, "reference rows")
    lower, upper = height()
    require(
        lower // (SCALE // OLD_SCALE) >= data["height_lower_floor_1e12"],
        "reference height margin",
    )
    l2, u2 = log_int(2)
    prefix_lo, prefix_hi = [0], [0]
    for p in primes_to(100_000)[1:]:
        pl, pu = log_int(p)
        prefix_lo.append(prefix_lo[-1] + pl // (p - 1))
        prefix_hi.append(prefix_hi[-1] + ceil_div(pu, p - 1))
    results: list[dict[str, int]] = []
    for row in data["rows"]:
        k = int(row["k"])
        bl, bu = capacity(k)
        record = {"k": k}
        for even, name in ((False, "odd"), (True, "even")):
            al = lower - bu - (u2 if even else 0)
            au = upper - bl - (l2 if even else 0)
            count_lo = bisect_left(prefix_hi, al)
            count_hi = bisect_left(prefix_lo, au)
            require(count_lo == count_hi < len(prefix_lo), "ambiguous cutoff")
            count = count_lo
            require(count == row[f"{name}_min"], f"count mismatch {(k, name)}")
            record[f"{name}_min"] = count
            if count:
                margin = al - prefix_hi[count - 1]
                require(margin > 0, "strict margin")
                require(
                    margin // (SCALE // OLD_SCALE) >= row[f"{name}_margin_floor_1e12"],
                    "margin mismatch",
                )
                record[f"{name}_margin_lower_1e18"] = margin
        results.append(record)
    check_uniform_constants()
    print(
        json.dumps(
            {
                "reference_sha256": hashlib.sha256(raw).hexdigest(),
                "method": (
                    "trial division; integer Mercator intervals; two-sided cutoffs"
                ),
                "scale": SCALE,
                "n0": N0,
                "height_expression_lower_1e18": lower,
                "tail_profile_cases_4_to_1000": check_tail_identities(),
                "uniform_constants_checked": True,
                "all_original_counts_and_lower_margins_verified": True,
                "rows": results,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
