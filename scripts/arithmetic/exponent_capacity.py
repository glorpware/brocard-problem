"""Exact certificates accompanying H-exponent-capacity-extension.md.

Analytic inputs are cited in the note. No floating point is used here.
"""

# --- Imports --- #
from __future__ import annotations

import json
from fractions import Fraction
from functools import cache
from math import factorial, isqrt, prod

# --- Configuration --- #
SCALE = 10**12
N0 = 10**9
UPPER_THETA = Fraction(50_000_001, 50_000_000)
LOWER_THETA = Fraction(99, 100)
TERMS = 20


# --- Helpers --- #


################################################################
def ceil_div(a: int, b: int) -> int:
    """Round a quotient upward for a positive denominator."""
    return -(-a // b)


################################################################
def enclosure(q: Fraction) -> tuple[int, int]:
    """Enclose a rational on the scaled integer grid."""
    a = q.numerator * SCALE
    return a // q.denominator, ceil_div(a, q.denominator)


################################################################
def log_series(x: Fraction) -> tuple[int, int]:
    """Enclose log(x) for 1 <= x <= 2 in scaled integers."""
    if not 1 <= x <= 2:
        raise ValueError(x)
    z = (x - 1) / (x + 1)
    s = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(TERMS)), Fraction())
    rem = 2 * z ** (2 * TERMS + 1) / ((2 * TERMS + 1) * (1 - z * z))
    return enclosure(s)[0], enclosure(s + rem)[1]


################################################################
@cache
def log_int(x: int) -> tuple[int, int]:
    """Bound the logarithm of a positive integer on the scaled grid."""
    if x < 1:
        raise ValueError(x)
    r = x.bit_length() - 1
    lo2, hi2 = log_series(Fraction(2))
    lo, hi = log_series(Fraction(x, 1 << r))
    return lo + r * lo2, hi + r * hi2


################################################################
def harmonic_upper(k: int) -> Fraction:
    """Bound the kth harmonic sum above by rounding each term upward."""
    return Fraction(sum(ceil_div(SCALE, j) for j in range(1, k + 1)), SCALE)


################################################################
def low_capacity(k: int) -> Fraction:
    """Bound the contribution of the low-exponent prime blocks from above."""
    # For all n >= N0, y=n/(k+1) is at least sqrt(n) and 32768.
    if not (k >= 1 and (k + 1) ** 2 <= N0 and (k + 1) * 32768 <= N0):
        raise ValueError(k)
    if 15 * log_int(2)[0] <= 10 * SCALE:
        raise ArithmeticError("log threshold not certified")
    return UPPER_THETA * harmonic_upper(k) - LOWER_THETA * Fraction(k, k + 1)


################################################################
def height_lower() -> Fraction:
    """Return the certified lower height at the threshold N0."""
    return (9 * Fraction(log_int(10)[0], SCALE) - 1) / 2 - Fraction(
        3 * log_int(2)[1], 2 * N0 * SCALE
    )


################################################################
def primes_to(n: int) -> list[int]:
    """List primes through n using a sieve."""
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


################################################################
def certified_counts(ks: tuple[int, ...]) -> list[dict[str, int]]:
    """Certify the required odd-prime counts and margins for each cutoff."""
    ps = primes_to(100_000)
    masses = [0]
    for p in ps[1:]:
        masses.append(masses[-1] + ceil_div(log_int(p)[1], p - 1))
        if masses[-1] > 12 * SCALE:
            break
    rows = []
    L = height_lower()
    for k in ks:
        B = low_capacity(k)
        result: dict[str, int] = {"k": k}
        for even in (False, True):
            allowance = L - B - (Fraction(log_int(2)[1], SCALE) if even else 0)
            cnt = 0
            for r, mass in enumerate(masses):
                if Fraction(mass, SCALE) < allowance:
                    cnt = r + 1
                else:
                    break
            else:
                raise ArithmeticError("prime list exhausted")
            result["even_min" if even else "odd_min"] = cnt
            if cnt:
                margin = allowance - Fraction(masses[cnt - 1], SCALE)
                result[
                    "even_margin_floor_1e12" if even else "odd_margin_floor_1e12"
                ] = margin.numerator * SCALE // margin.denominator
        rows.append(result)
    return rows


################################################################
def check_tail_identity() -> int:
    """Compare the factorial and prime-interval products for small indices."""
    count = 0
    for n in range(4, 301):
        f = factorial(n)
        ps = primes_to(n)
        for k in range(1, isqrt(n)):
            low = 1
            for p in ps[1:]:
                t, v = f, 0
                while t % p == 0:
                    t //= p
                    v += 1
                if 1 <= v <= k:
                    low *= p**v
            tail = prod(
                prod(p for p in ps if n // (k + 1) < p <= n // j)
                for j in range(1, k + 1)
            )
            if low != tail:
                raise ArithmeticError((n, k))
            count += 1
    return count


################################################################
def check_uniform_constants() -> None:
    """Check the rational inequalities used in the uniform exponent cutoff."""
    h_error = harmonic_upper(1000) - Fraction(log_int(1000)[0], SCALE)
    log_c = Fraction(log_int(91)[1] - log_int(100)[0], SCALE)
    if h_error >= Fraction(578, 1000) or log_c >= -Fraction(943, 10000):
        raise ArithmeticError("harmonic/log coefficient")
    if 9 * log_int(10)[0] <= 20 * SCALE or log_int(2)[1] >= SCALE:
        raise ArithmeticError("threshold log")
    if Fraction(24334, 10**6) * Fraction(10578, 1000) / 1000 >= Fraction(258, 10**6):
        raise ArithmeticError("theta error")
    if Fraction(99, 100) * Fraction(1000, 1001) <= Fraction(989, 1000):
        raise ArithmeticError("lower theta contribution")
    upper = (
        -Fraction(943, 10000)
        + Fraction(578, 1000)
        - Fraction(989, 1000)
        + Fraction(258, 10**6)
    )
    if upper >= -Fraction(1, 2) - Fraction(3, 2 * N0):
        raise ArithmeticError("uniform margin")


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify the exponent cutoffs and print the finite certificates as JSON."""
    rows = certified_counts((1, 10, 100, 1000, 5000, 10000, 14450, 20000, 28900))
    if rows[-1]["odd_min"] < 1 or rows[6]["even_min"] < 1:
        raise ArithmeticError("claimed cutoffs not certified")
    check_uniform_constants()
    print(
        json.dumps(
            {
                "n0": N0,
                "scale": SCALE,
                "height_lower_floor_1e12": enclosure(height_lower())[0],
                "tail_identity_cases": check_tail_identity(),
                "uniform_constants_checked": True,
                "rows": rows,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
