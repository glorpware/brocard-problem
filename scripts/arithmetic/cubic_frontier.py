#!/usr/bin/env python3
"""Exact Wilson-window scan. A: segmented sieve, backward Wilson recurrence,
Tonelli-Shanks and Euler cubic test. B: compositeness witnesses / recursive
Lucas prime proofs, direct complementary factorials, polynomial quotient-ring
root test. SymPy factorint is used only to propose factors; every factor is
certified recursively. Each output row contains the first cubic and square
rejection offset, or zero. Run without Python -O (assertions are checks).
"""

# --- Imports --- #
import argparse
import bisect
import hashlib
import json
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

# --- Configuration --- #
START = 10**15 + 10001
COUNT = 100000
H = 2048


# --- Arithmetic checks --- #
################################################################
def sieve(lo: int, hi: int) -> list[int]:
    """All primes in closed interval, by exact segmented Eratosthenes."""
    lim = isqrt(hi)
    s = bytearray(b"\x01") * (lim + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, isqrt(lim) + 1):
        if s[p]:
            s[p * p :: p] = b"\x00" * ((lim - p * p) // p + 1)
    seg = bytearray(b"\x01") * (hi - lo + 1)
    for p in range(2, lim + 1):
        if s[p]:
            a = max(p * p, ((lo + p - 1) // p) * p) - lo
            if a < len(seg):
                seg[a::p] = b"\x00" * ((len(seg) - 1 - a) // p + 1)
    for n in range(lo, min(hi, 1) + 1):
        seg[n - lo] = 0
    return [lo + i for i, b in enumerate(seg) if b]


################################################################
def sqrt_mod(a: int, p: int) -> int | None:
    """Find a square root modulo p if one exists."""
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    c = pow(z, q, p)
    t = pow(a, q, p)
    r = pow(a, (q + 1) // 2, p)
    m = s
    while t != 1:
        i = 1
        u = t * t % p
        while u != 1:
            u = u * u % p
            i += 1
        assert i < m
        b = pow(c, 1 << (m - i - 1), p)
        r = r * b % p
        c = b * b % p
        t = t * c % p
        m = i
    assert r * r % p == a
    return r


################################################################
def test_a(c: int, p: int) -> tuple[bool, bool]:
    """Return (cubic fails, ordinary square fails)."""
    d = (1 + c) % p
    if pow(d, (p - 1) // 2, p) == p - 1:
        return True, True
    if p % 3 == 2:
        return False, False
    r = sqrt_mod(d, p)
    assert r is not None
    x = (1 + r) * ((p + 1) // 2) % p
    y = (1 - r) * ((p + 1) // 2) % p
    return not any(v == 0 or pow(v, (p - 1) // 3, p) == 1 for v in (x, y)), False


################################################################
def mr_pass(n: int, a: int) -> bool:
    """A failure is an exact compositeness proof, not a prime test."""
    if n == a:
        return True
    if n % a == 0:
        return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


################################################################
@lru_cache(None)
def lucas_prove(p: int) -> None:
    """Lucas certificate via exact verified factorization of p-1."""
    from sympy import factorint

    if p == 2:
        return
    assert p > 2
    assert p % 2 == 1
    fac = {int(q): int(e) for q, e in factorint(p - 1).items()}
    product = 1
    for q, e in fac.items():
        assert 2 <= q < p
        assert e > 0
        lucas_prove(q)
        product *= q**e
    assert product == p - 1
    for a in range(2, min(p, 1000)):
        if pow(a, p - 1, p) == 1 and all(
            gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q in fac
        ):
            return
    raise AssertionError(f"no Lucas certificate for {p}")


################################################################
def primes_b(lo: int, hi: int) -> list[int]:
    """Certify the primes in the second scan."""
    out = []
    for p in range(max(2, lo), hi + 1):
        if p == 2:
            out.append(p)
            continue
        if p % 2 == 0:
            continue
        if not all(mr_pass(p, a) for a in (2, 3, 5, 7, 11)):
            continue
        lucas_prove(p)
        out.append(p)
    return out


################################################################
def quotient_power(k: int, p: int, b: int) -> tuple[int, int]:
    """Y^k mod Y^2-Y-b; pair denotes constant and linear coefficient."""

    ################################################################
    def mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        """Multiply two residue pairs."""
        a, u = x
        c, v = y
        uv = u * v
        return ((a * c + b * uv) % p, (a * v + u * c + uv) % p)

    res = (1, 0)
    base = (0, 1)
    while k:
        if k & 1:
            res = mul(res, base)
        base = mul(base, base)
        k //= 2
    return res


################################################################
def common_root(a: int, u: int, p: int, b: int) -> bool:
    """Does a+uY share a root with Y^2-Y-b over an algebraic closure?
    Call only when that linear remainder comes from a polynomial split over F_p.
    """
    a %= p
    u %= p
    if u == 0:
        return a == 0
    # Evaluate quadratic at -a/u, with denominators cleared.
    return (a * a + a * u - b * u * u) % p == 0


################################################################
def test_b(c: int, p: int) -> tuple[bool, bool]:
    """No square roots, no explicit cube tests of the quadratic roots."""
    b = c * pow(4, -1, p) % p
    a, u = quotient_power(p, p, b)
    square = common_root(a, u - 1, p, b)
    if not square:
        return True, True
    if p % 3 == 2:
        return False, False
    # c is nonzero for Wilson offsets, hence Y=0 cannot solve the quadratic.
    assert b
    a, u = quotient_power((p - 1) // 3, p, b)
    return not common_root(a - 1, u, p, b), False


################################################################
def scan_a(start: int, count: int, h: int) -> tuple[list[int], list[int], list[int]]:
    """Find first offsets using modular square roots."""
    end = start + count - 1
    ps = sieve(start + 1, end + h)
    first_c = [0] * count
    first_s = [0] * count
    fac = 1
    for j in range(1, h):
        fac *= j
    for p in ps:
        c = pow(fac, -1, p) * (-1 if h % 2 else 1) % p
        for d in range(h, 0, -1):
            i = p - d - start
            if 0 <= i < count and not (first_c[i] and first_s[i]):
                cf, sf = test_a(c, p)
                if cf and not first_c[i]:
                    first_c[i] = d
                if sf and not first_s[i]:
                    first_s[i] = d
            c = (-c * (d - 1)) % p
    return ps, first_c, first_s


################################################################
def scan_b(start: int, count: int, h: int) -> tuple[list[int], list[int], list[int]]:
    """Find first offsets in the quotient ring."""
    end = start + count - 1
    ps = primes_b(start + 1, end + h)
    fac = [1]
    for j in range(1, h):
        fac.append(fac[-1] * j)
    first_c = []
    first_s = []
    for n in range(start, end + 1):
        i = bisect.bisect_right(ps, n)
        c0 = s0 = 0
        while i < len(ps) and ps[i] <= n + h:
            p = ps[i]
            d = p - n
            i += 1
            c = pow(fac[d - 1], -1, p) * (-1 if d % 2 else 1) % p
            cf, sf = test_b(c, p)
            if cf and not c0:
                c0 = d
            if sf and not s0:
                s0 = d
            if c0 and s0:
                break
        first_c.append(c0)
        first_s.append(s0)
    return ps, first_c, first_s


################################################################
def summarize(
    start: int, count: int, h: int, ps: list[int], cs: list[int], ss: list[int]
) -> tuple[dict[str, object], str]:
    """Count verified first-witness offsets and retain ties at each positive maximum."""
    assert len(cs) == len(ss) == count
    pairs = list(zip(cs, ss, strict=True))
    assert all(not square or 0 < cubic <= square for cubic, square in pairs)
    lines = "".join(
        f"{start + i},{cubic},{square}\n" for i, (cubic, square) in enumerate(pairs)
    )
    # Fix: zero denotes a missing witness. Compute each maximum once so
    # collecting tied indices takes linear time even for the full frontier.
    max_cubic, max_square = max(cs), max(ss)
    stats = {}
    for window in sorted({32, 64, 128, 256, 512, 1024, h}):
        if window > h:
            continue
        cubic_count = sum(0 < offset <= window for offset in cs)
        square_count = sum(0 < offset <= window for offset in ss)
        stats[str(window)] = {
            "cubic": cubic_count,
            "square": square_count,
            "cubic_only": cubic_count - square_count,
        }
    prime_bytes = "".join(f"{p}\n" for p in ps).encode()
    return {
        "start": start,
        "count": count,
        "max_window": h,
        "prime_count": len(ps),
        "prime_sha256": hashlib.sha256(prime_bytes).hexdigest(),
        "row_sha256": hashlib.sha256(lines.encode()).hexdigest(),
        "statistics": stats,
        "cubic_unexcluded": [start + i for i, c in enumerate(cs) if not c],
        "square_unexcluded": [start + i for i, s in enumerate(ss) if not s],
        "max_cubic_offset": max_cubic,
        "max_square_offset": max_square,
        "max_cubic_indices": [
            start + i for i, c in enumerate(cs) if c and c == max_cubic
        ],
        "max_square_indices": [
            start + i for i, s in enumerate(ss) if s and s == max_square
        ],
    }, lines


# --- Entry point --- #
################################################################
def main() -> None:
    """Run one scan and optionally save its rows."""
    pa = argparse.ArgumentParser(description=__doc__)
    pa.add_argument("method", choices=("a", "b"))
    pa.add_argument("--start", type=int, default=START)
    pa.add_argument("--count", type=int, default=COUNT)
    pa.add_argument("--window", type=int, default=H)
    pa.add_argument("--rows", type=Path)
    args = pa.parse_args()
    assert args.start > args.window >= 1
    assert args.count > 0
    ps, cs, ss = (scan_a if args.method == "a" else scan_b)(
        args.start, args.count, args.window
    )
    out, lines = summarize(args.start, args.count, args.window, ps, cs, ss)
    if args.rows:
        args.rows.write_text(lines)
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
