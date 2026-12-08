"""Exact certificates for A6.24--A6.27. Standard library only."""

import argparse
from array import array
from fractions import Fraction as Q
from math import factorial, isqrt, prod

SCALE = 64
SMALL = 1023


def sieve(limit: int) -> list[int]:
    """List primes up to the inclusive limit using the sieve of Eratosthenes."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def trial_primes(limit: int) -> list[int]:
    """List primes up to the inclusive limit by independent trial division."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


def log_interval(z: Q, terms: int = 12) -> tuple[Q, Q]:
    """Enclose twice the inverse hyperbolic tangent of z for 0 ≤ z < 1."""
    low = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q())
    return low, low + 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))


def log_bounds(p: int) -> tuple[Q, Q]:
    """Enclose the natural logarithm of a positive integer."""
    k = p.bit_length() - 1
    lo2, hi2 = log_interval(Q(1, 3))
    lo, hi = log_interval(Q(p - 2**k, p + 2**k))
    return k * lo2 + lo, k * hi2 + hi


def weight(p: int) -> int:
    """Return the integer part of SCALE times the base-two logarithm of p."""
    power: int = p**SCALE
    return power.bit_length() - 1


def support(p: int, modulus: int, exceptional: int = 0) -> bool:
    """Test whether p belongs to either residue class or is exceptional."""
    return p == exceptional or p % modulus in (1, modulus - 1)


def constants() -> None:
    """Certify the prefix and scalar bounds by exact rational arithmetic."""
    ps, replay = sieve(1024), trial_primes(1024)
    assert ps == replay
    lo2, hi2 = log_bounds(2)
    assert Q(69, 100) < lo2
    assert hi2 < Q(694, 1000)
    for q, exceptional, cap in [
        (5, 5, Q(3)),
        (7, 7, Q(3)),
        (11, 11, Q(3)),
        (13, 13, Q(3)),
        (9, 3, Q(7, 3)),
        (8, 0, Q(23, 10)),
    ]:
        a = sum(
            (
                Q(weight(p) + 1, SCALE) * Q(694, 1000) / (p - 1)
                for p in ps
                if support(p, q, exceptional)
            ),
            Q(),
        )
        b = sum(
            (log_bounds(p)[1] / (p - 1) for p in replay if support(p, q, exceptional)),
            Q(),
        )
        assert a < cap, (q, a, b)
        assert b < cap, (q, a, b)
        print("prefix", q, "<", cap, "(two rational bounds)")
    m = Q(1024, 1023)
    beta = Q(518, 125)
    assert m * Q(201, 400) <= Q(51, 100)
    assert m * Q(201, 600) <= Q(34, 100)
    assert m * 2 * beta / 32 <= Q(27, 100)
    assert Q(4, 5) * (6 - 1) > Q(51, 100) * 6 + Q(72, 100)
    assert Q(2, 3) * (6 - 1) > Q(7, 3) + Q(34, 100) * (6 - 5) + Q(27, 100)
    assert Q(4, 5) > Q(51, 100)
    assert Q(2, 3) > Q(34, 100)
    assert Q(8 * 17**2, 17**2 - 1) <= Q(41, 5)
    assert 4 * 17 + Q(41, 5) * (11 - 3) < (17 - 2) * (11 - 1)
    assert Q(41, 5) < 17 - 2
    assert 11 - 1 > 4
    assert Q(23, 10) < 5 * Q(69, 100) - Q(11, 10)
    assert 3 * beta / 32 + Q(1, 50) < Q(41, 100)
    assert 3 * beta / 32 + Q(1, 50) + Q(48, 1000) / 13 < Q(42, 100)
    assert Q(68, 100) - Q(48, 1000) > Q(63, 100)
    assert Q(1, 4) - Q(48, 1000) > Q(48, 1000)
    print("scalar bounds passed")


def valuation(n: int, p: int) -> int:
    """Return the exponent of the prime p in the factorial of n."""
    e = 0
    while n:
        n //= p
        e += n
    return e


def chebyshev(t: int, d: int) -> int:
    """Evaluate the degree-d Chebyshev polynomial of the first kind at t."""
    a, b = 1, t
    for _ in range(1, d):
        a, b = b, 2 * t * b - a
    return a if d == 0 else b


def has_trace(m: int, d: int) -> bool:
    """Test whether m is a degree-d Chebyshev value at an integer t ≥ 2."""
    lo, hi = 2, m + 1
    while lo < hi:
        t = (lo + hi) // 2
        if chebyshev(t, d) < m:
            lo = t + 1
        else:
            hi = t
    return chebyshev(lo, d) == m


def small_checks() -> None:
    """Compare capacity survivors with direct square and trace checks."""
    ps = sieve(SMALL)
    primes = set(ps)
    counts = {4: 0, 9: 0, "q>=5": 0}
    survivors = []
    direct = []
    checked = 0
    for n in range(4, SMALL + 1):
        f = factorial(n)
        blocks = [(p, valuation(n, p)) for p in ps if p <= n]
        qmax = n if n < 36 else n.bit_length() - 1
        degrees = [4, 9] + [q for q in sorted(primes) if 5 <= q <= qmax]
        m = isqrt(f + 1)
        for d in degrees:
            checked += 1
            if d == 4:
                b = prod(p**e for p, e in blocks if e % 2 == 0 and support(p, 8))
                passes = 4 * b * b > f
            elif d == 9:
                b = prod(p**e for p, e in blocks if support(p, 9, 3))
                passes = b**3 > f * f
            else:
                a = prod(p**e for p, e in blocks if not support(p, d, d))
                passes = a**d <= f
            if passes:
                counts[d if d in (4, 9) else "q>=5"] += 1
                survivors.append((n, d))
            if m * m == f + 1 and has_trace(m, d):
                direct.append((n, d))
    residual = [
        (n, d)
        for n, d in survivors
        if (m := isqrt(factorial(n) + 1)) ** 2 == factorial(n) + 1 and has_trace(m, d)
    ]
    assert residual == direct == []
    print(
        "small index-degree pairs",
        checked,
        "capacity survivors",
        counts,
        survivors,
        "exact hits",
        direct,
    )


def cubic_a_exponent(p: int, e: int) -> int:
    """Return the forced exponent of p in the cubic factor A."""
    # The e3<3 impossible cases are excluded separately. For e3 even and >=4,
    # A has valuation e3-2; for e3 odd and >=3 it has at least one factor 3.
    if p == 2:
        return e
    if p == 3:
        return 0 if e < 3 else (1 if e % 2 else e - 2)
    return e if e % 2 else 0


def cubic_pointwise(limit: int) -> list[int]:
    """Find candidates by updating the factorial factorization at each index."""
    spf = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for k in range(p * p, limit + 1, p):
                if spf[k] == k:
                    spf[k] = p
    exp = array("I", [0]) * (limit + 1)
    weights = {p: weight(p) for p in range(2, limit + 1) if spf[p] == p}
    margin = 4 * SCALE
    candidates = []
    for n in range(2, limit + 1):
        k = n
        while k > 1:
            p = spf[k]
            e = 0
            while k % p == 0:
                k //= p
                e += 1
            old = exp[p]
            new = old + e
            exp[p] = new
            w = weights[p]
            margin += 3 * (
                cubic_a_exponent(p, new) - cubic_a_exponent(p, old)
            ) * w - e * (w + 1)
        if n >= 4 and exp[3] >= 3 and margin < 0:
            candidates.append(n)
    return candidates


def cubic_plateaus(limit: int) -> list[int]:
    """Find candidates by accumulating changes at valuation plateaus."""
    # On kp <= n < (k+1)p, e_p(n!) = k + e_p(k!).
    delta = array("q", [0]) * (limit + 1)
    for p in sieve(limit):
        w = weight(p)
        previous = 0
        for k in range(1, limit // p + 1):
            e = k + valuation(k, p)
            if p == 2:
                a = e
            elif p == 3:
                a = (1 if e % 2 else e - 2) if e >= 3 else 0
            else:
                a = e * (e % 2)
            contribution = 3 * a * w - e * (w + 1)
            delta[k * p] += contribution - previous
            previous = contribution
    margin = 4 * SCALE
    candidates = []
    for n in range(2, limit + 1):
        margin += delta[n]
        if n >= 4 and valuation(n, 3) >= 3 and margin < 0:
            candidates.append(n)
    return candidates


def cubic_residual(n: int) -> bool:
    """Test the cubic factor equation by integer bisection."""
    # Monotone polynomial in A, independently of Pell roots and square tests.
    f = factorial(n)
    lo, hi = 0, 1 << ((f.bit_length() + 2) // 3)
    while lo < hi:
        a = (lo + hi) // 2
        if a * (4 * a + 3) ** 2 < f:
            lo = a + 1
        else:
            hi = a
    return lo * (4 * lo + 3) ** 2 == f and isqrt(lo + 1) ** 2 == lo + 1 and lo >= 3


def main() -> None:
    """Certify the constants, compare both scans, and test the survivors."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if not 4 <= args.limit <= 10_000_000:
        parser.error("limit must be between 4 and 10000000")
    constants()
    small_checks()
    a = cubic_pointwise(args.limit)
    b = cubic_plateaus(args.limit)
    assert a == b
    print("cubic capacity range 4..", args.limit, "survivors", len(a), a)
    one = [n for n in a if cubic_residual(n)]
    two = [
        n
        for n in a
        if (m := isqrt(factorial(n) + 1)) ** 2 == factorial(n) + 1 and has_trace(m, 3)
    ]
    assert one == two == []
    print("cubic exact residual hits", one)


if __name__ == "__main__":
    main()
