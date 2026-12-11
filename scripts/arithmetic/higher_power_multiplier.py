#!/usr/bin/env python3
"""Exact finite checks for higher-power factorial divisibility. Standard library."""

# --- Imports --- #
import json
from collections.abc import Callable
from functools import lru_cache
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
SCALE = 10**15


# --- Arithmetic checks --- #
################################################################
def require(ok: object, msg: object) -> None:
    """Reject a failed certificate with its diagnostic."""
    if not ok:
        raise ArithmeticError(msg)


################################################################
def primes(n: int) -> list[int]:
    """List primes by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def vp(a: int, p: int) -> int:
    """Count the factors of p in a."""
    if a <= 0:
        raise ValueError("positive argument required")
    r = 0
    while a % p == 0:
        a //= p
        r += 1
    return r


################################################################
def legendre(n: int, p: int) -> int:
    """Compute the valuation of n factorial."""
    a = 0
    while n:
        n //= p
        a += n
    return a


################################################################
def ceildiv(a: int, b: int) -> int:
    """Round a positive rational quotient upward."""
    return -(-a // b)


################################################################
def core_log(a: int, b: int) -> tuple[int, int]:
    # 0 <= a/b <= 1/3. Sixteen atanh terms; scaled remainder < 1.
    """Enclose the scaled logarithm by a finite sum."""
    require(0 <= 3 * a <= b and b > 0, "atanh range")
    require(2 * SCALE * 9 < 33 * 8 * 3**33, "remainder bound")
    lo = sum(2 * SCALE * a**i // (b**i * i) for i in range(1, 32, 2))
    return lo, lo + 17


################################################################
@lru_cache(None)
def log_bounds(x: int) -> tuple[int, int]:
    """Combine the core interval with powers of two."""
    require(x >= 1, "log domain")
    j = x.bit_length() - 1
    t = 1 << j
    a, b = core_log(x - t, x + t)
    lower, u = core_log(1, 3)
    return a + j * lower, b + j * u


################################################################
def series_log(a: int, b: int) -> tuple[int, int]:
    # -log(1-a/b) with 0<=a/b<=1/2, 60 terms, independent of atanh.
    """Enclose the logarithm by the reference series."""
    require(0 <= 2 * a <= b and b > 0, "geometric log range")
    require(2 * SCALE < 61 * 2**61, "geometric remainder bound")
    lo = sum(SCALE * a**i // (b**i * i) for i in range(1, 61))
    return lo, lo + 61


################################################################
@lru_cache(None)
def log_bounds_reference(x: int) -> tuple[int, int]:
    """Apply range reduction to the reference series."""
    j = x.bit_length() - 1
    t = 1 << j
    a, b = series_log(x - t, x)
    lower, u = series_log(1, 2)
    return a + j * lower, b + j * u


################################################################
def constant_certificate(bounds: Callable[[int], tuple[int, int]]) -> dict[str, object]:
    # beta'(1) is bounded below by the even alternating partial sum.
    """Check the cutoff using a supplied interval function."""
    deriv = 0
    for j in range(1, 2001):
        x = 2 * j + 1
        lo, hi = bounds(x)
        deriv += lo // x if j % 2 else -ceildiv(hi, x)
    require(deriv > 0, "positive derivative lower bound")
    ratio = 14 * deriv // 11  # beta(1)=pi/4<11/14
    prime_sum = sum(2 * bounds(p)[0] // (p * p - 1) for p in primes(1000) if p % 4 == 3)
    margin = ratio + prime_sum - bounds(2)[1]
    require(margin > 0, "c > log 4 not certified")
    return {
        "scale": SCALE,
        "terms_beta_derivative": 2000,
        "prime_cutoff": 1000,
        "beta_derivative_lower": deriv,
        "beta_log_derivative_lower": ratio,
        "prime_sum_lower": prime_sum,
        "log2_upper": bounds(2)[1],
        "c_minus_log4_lower": margin,
    }


################################################################
def predicted(p: int, a: int, k: int) -> tuple[int, int, int]:
    """Predict local root counts by sign."""
    b = vp(k, p)
    if p != 2:
        d = gcd(k, p - 1)
        total = d * (p - 1) * p**b if a >= b + 1 else 0
        if k % 2:
            return (total, 0, 0)
        d0 = gcd(k // 2, p - 1)
        plus = d0 * (p - 1) * p**b if a >= b + 1 else 0
        minus = plus if (p - 1) // d0 % 2 == 0 else 0
        require(total == plus + minus, "sign sum")
        return total, plus, minus
    if k % 2:
        return (1, 0, 0)
    if a < b + 2:
        return (0, 0, 0)
    total = 2 ** (b + 1)
    return (total, total // 2, total // 2) if b == 1 else (total, total, 0)


################################################################
def local_census() -> dict[str, object]:
    """Compare local formulas with complete residue counts."""
    rows = probes = nonzero = 0
    checksum = 0
    for p in primes(19):
        for a in range(1, 6):
            mod = p ** (a + 1)
            if mod > 40000:
                continue
            units = [x for x in range(1, mod) if x % p]
            for k in range(1, 49):
                total = plus = minus = 0
                for x in units:
                    r = pow(x, k, mod)
                    if (r - 1) % (mod // p) or r == 1:
                        continue
                    total += 1
                    if k % 2 == 0:
                        if p == 2:
                            sign = pow(x, k // 2, 4) == 1
                        else:
                            sign = pow(x, k // 2, p) == 1
                        if sign:
                            plus += 1
                        else:
                            minus += 1
                expected = predicted(p, a, k)
                require(
                    (total, plus, minus) == expected,
                    (p, a, k, (total, plus, minus), expected),
                )
                rows += 1
                probes += len(units)
                nonzero += bool(total)
                checksum = (
                    checksum * 1000003 + total + 65537 * plus + 104729 * minus
                ) % ((1 << 61) - 1)
    return {
        "local_cases": rows,
        "unit_probes": probes,
        "nonempty_cases": nonzero,
        "ordered_count_checksum_mod_2_61_minus_1": checksum,
    }


################################################################
def mass_census() -> dict[str, object]:
    # Two constructions: incremental factorization of n versus Legendre.
    """Measure forced divisor mass against each factorial."""
    ps = primes(2000)
    f = 1
    a = dict.fromkeys(ps, 0)
    failures4: list[int] = []
    failures8: list[int] = []
    failures3 = []
    first4_over_4n = None
    last4_not_over_4n = None
    # Compare exact products for all n=4..2000. No claim beyond the finite domain.
    min_n = None
    min_num = min_den = None
    for n in range(2, 2001):
        f *= n
        x = n
        for p in ps:
            if p * p > x:
                break
            while x % p == 0:
                x //= p
                a[p] += 1
        if x > 1:
            a[x] += 1
        if n < 4:
            continue
        d3 = prod(p ** a[p] for p in ps if p % 3 != 1 and a[p]) // 3
        d3_ref = prod(p ** legendre(n, p) for p in ps if p <= n and p % 3 != 1) // 3
        require(d3 == d3_ref, (n, 3))
        if d3 * d3 <= f:
            failures3.append(n)
        for s in (4, 8):
            d = 2 ** (a[2] - 1) * prod(
                p ** a[p] for p in ps if p > 2 and p % s != 1 and a[p]
            )
            d2 = 2 ** (legendre(n, 2) - 1) * prod(
                p ** legendre(n, p) for p in ps if 2 < p <= n and p % s != 1
            )
            require(d == d2 and f == factorial(n), (n, s))
            if d * d <= f:
                (failures4 if s == 4 else failures8).append(n)
            if s == 4:
                if d * d <= f * 4**n:
                    last4_not_over_4n = n
                elif first4_over_4n is None:
                    first4_over_4n = n
                if min_num is None or d * d * min_den < min_num * f:
                    min_n, min_num, min_den = n, d * d, f
    assert min_num is not None
    assert min_den is not None
    g = gcd(min_num, min_den)
    return {
        "n_min": 4,
        "n_max": 2000,
        "d3_square_le_factorial": failures3,
        "d4_square_le_factorial": failures4,
        "d8_square_le_factorial": failures8,
        "first_d4_square_gt_4_pow_n_factorial": first4_over_4n,
        "last_d4_square_le_4_pow_n_factorial": last4_not_over_4n,
        "min_d4_square_over_factorial_n": min_n,
        "min_ratio": [min_num // g, min_den // g],
    }


################################################################
def minimum_census() -> dict[str, object]:
    """Test the minimal multiplier by direct enumeration."""
    rows = 0
    brute_rows = 0
    smallest = {}
    for n in range(4, 13):
        ps = primes(n)
        f = factorial(n)
        moduli = [p ** legendre(n, p) for p in ps]
        for k in range(2, 25):
            residues = [0]
            m = 1
            for mod in moduli:
                roots = [x for x in range(mod) if pow(x, k, mod) == 1]
                inv = pow(m, -1, mod)
                residues = [
                    r + m * ((s - r) * inv % mod) for r in residues for s in roots
                ]
                m *= mod
            require(m == f and all(pow(x, k, f) == 1 for x in residues), (n, k, "CRT"))
            x = min(r if r >= 2 else r + f for r in residues)
            if n <= 7:
                brute = next(y for y in range(2, f + 2) if pow(y, k, f) == 1)
                require(x == brute, (n, k, "minimum"))
                brute_rows += 1
            q = (x**k - 1) // f
            for prime in primes(k):
                if prime == 2 or k % prime:
                    continue
                d = prod(p ** legendre(n, p) for p in ps if p % prime != 1) // (
                    prime if prime <= n else 1
                )
                y = x ** (k // prime)
                require((y - 1) % d == 0 and q * f > d**prime, (n, k, prime, "odd"))
            for s in (4, 8):
                if k % s:
                    continue
                d = 2 ** (legendre(n, 2) - 1) * prod(
                    p ** legendre(n, p) for p in ps if p != 2 and p % s != 1
                )
                y = x ** (k // s)
                require(
                    (y ** (s // 2) - 1) % d == 0 and q * f > d * d, (n, k, s, "dyadic")
                )
            if k % 8 == 0:
                d = 2 ** (legendre(n, 2) - 2) * prod(
                    p ** legendre(n, p) for p in ps if p % 4 == 3
                )
                y = x ** (k // 8)
                require((y * y - 1) % d == 0 and q * f > d**4, (n, k, "strong eighth"))
            if k >= 3:
                require(q > 1, (n, k, "higher-power equality"))
            if n in (4, 5, 7, 10, 12) and k in (2, 3, 4, 6, 8):
                smallest[f"{n},{k}"] = {"least_base": x, "multiplier": str(q)}
            rows += 1
    return {
        "crt_cases": rows,
        "independent_global_brute_cases": brute_rows,
        "selected_minima": smallest,
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Emit all finite multiplier checks."""
    print(
        json.dumps(
            {
                "constant_atanh": constant_certificate(log_bounds),
                "constant_geometric": constant_certificate(log_bounds_reference),
                "local": local_census(),
                "mass": mass_census(),
                "minimum": minimum_census(),
            },
            sort_keys=True,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
