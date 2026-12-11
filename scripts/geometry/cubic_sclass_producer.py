#!/usr/bin/env python3
"""One-sided parity certificates for pure cubic factorial S-class groups.

Uses Minkowski's bound <=2*a*b and only primitive linear elements x+y*t,
t**3=a*b**2. No class number, GRH, or factorial-square test is used.
See E7-pure-cubic-sclass.md for the presentation and coverage proof.
"""

# --- Imports --- #
import argparse
import json
from math import gcd, isqrt


# --- Arithmetic checks --- #
################################################################
def primes(limit: int) -> list[int]:
    """Sieve the primes through the norm bound."""
    s = bytearray(b"\x01") * (limit + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if s[p]:
            s[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if s[p]]


################################################################
def kernel(n: int) -> tuple[int, int]:
    """Separate factorial exponents modulo three."""
    a = b = 1
    for p in primes(n):
        q = n
        e = 0
        while q:
            q //= p
            e += q
        if e % 3 == 1:
            a *= p
        if e % 3 == 2:
            b *= p
    return a, b


################################################################
def produce(n: int, cap: int = 1500, ycap: int = 32) -> dict[str, object]:
    """Construct independent parity relations for index n."""
    a, b = kernel(n)
    d = a * b * b
    B = 2 * a * b
    ps = primes(B)
    # Generator labels are (p,r), r^3=d mod p. All inert primes are
    # principal; for splitting type 1+2 the quadratic prime is the inverse
    # of its linear prime. Primes over p<=n are killed.
    cols = [(p, r) for p in ps if p > n for r in range(p) if pow(r, 3, p) == d % p]
    pos = {q: i for i, q in enumerate(cols)}
    byp: dict[int, list[int]] = {}
    for p, r in cols:
        byp.setdefault(p, []).append(r)
    pivots: dict[int, int] = {}
    used: list[list[int | str]] = []

    ################################################################
    def add(row: int, relation: list[int | str]) -> None:
        """Retain the relation if it increases binary rank."""
        while row:
            k = row.bit_length() - 1
            if k in pivots:
                row ^= pivots[k]
            else:
                pivots[k] = row
                used.append(relation)
                return

    for p, rs in byp.items():
        if len(rs) == 3:
            add(sum(1 << pos[p, r] for r in rs), ["rational_prime", p])
    checked = 0
    # Visit small |x| first, alternating signs; gcd test excludes imprimitive
    # elements that can vanish at multiple primes over the same p.
    for y in range(1, ycap + 1):
        if len(pivots) == len(cols):
            break
        for k in range(1, cap + 1):
            if len(pivots) == len(cols):
                break
            for x in (k, -k):
                if gcd(x, y) != 1:
                    continue
                checked += 1
                norm = abs(x**3 + d * y**3)
                rnorm = norm
                fac = []
                for p in ps:
                    if p * p > rnorm:
                        break
                    if rnorm % p:
                        continue
                    e = 0
                    while rnorm % p == 0:
                        rnorm //= p
                        e += 1
                    fac.append((p, e))
                if rnorm > 1:
                    if rnorm > B:
                        continue
                    fac.append((rnorm, 1))
                row = 0
                for p, e in fac:
                    if p <= n or e % 2 == 0:
                        continue
                    r = (-x * pow(y, -1, p)) % p
                    row ^= 1 << pos[p, r]
                add(row, ["linear", x, y])
    return {
        "n": n,
        "a": a,
        "b": b,
        "d": d,
        "B": B,
        "columns": len(cols),
        "rank": len(pivots),
        "checked_linear_elements": checked,
        "x_cap": cap,
        "y_cap": ycap,
        "full_rank": len(pivots) == len(cols),
        "relations": used,
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Emit certificates within the bounded search range."""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--first", type=int, default=8)
    p.add_argument("--last", type=int, default=12)
    p.add_argument("--x-cap", type=int, default=1500)
    p.add_argument("--y-cap", type=int, default=32)
    a = p.parse_args()
    if not (
        8 <= a.first <= a.last <= 12 and 1 <= a.x_cap <= 1500 and 1 <= a.y_cap <= 32
    ):
        raise ValueError("bounded certificate scope")
    rows = [produce(n, a.x_cap, a.y_cap) for n in range(a.first, a.last + 1)]
    print(
        json.dumps(
            {
                "scope": "Full rank implies odd S-class number; deficient "
                "rank is inconclusive, "
                "not a class group computation.",
                "rows": rows,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
