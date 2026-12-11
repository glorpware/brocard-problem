#!/usr/bin/env python3
"""Exact finite checks for the simultaneous power-class Runge obstruction.

No third-party packages. Tests Laurent coefficients by two independent
constructions; checks integer perfect powers at the explicit cutoff;
certifies squareclass-rank lower bounds without factoring n!+1.
Run from any directory: python verify_power_classes.py
"""

# --- Imports --- #
import json
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, prod

# --- Helpers --- #


################################################################
def mul(a: list[Q], b: list[Q], k: int) -> list[Q]:
    """Multiply series modulo terms of degree greater than k."""
    out = [Q(0)] * (k + 1)
    for i, x in enumerate(a[: k + 1]):
        for j, y in enumerate(b[: k + 1 - i]):
            out[i + j] += x * y
    return out


################################################################
def binomial_series(A: int, e: int, r: int, k: int) -> list[Q]:
    """Compute coefficients of (1 + t/A) raised to the power e/r."""
    out = [Q(1)]
    for j in range(1, k + 1):
        out.append(out[-1] * (Q(e, r) - j + 1) / (A * j))
    return out


################################################################
def expansion(A: tuple[int, ...], e: tuple[int, ...], r: int, k: int) -> list[Q]:
    """Expand the product of fractional binomial powers through degree k."""
    b = [Q(1)]
    for a, h in zip(A, e, strict=True):
        b = mul(b, binomial_series(a, h, r, k), k)
    return b


################################################################
def power_recursion(A: tuple[int, ...], e: tuple[int, ...], r: int, k: int) -> list[Q]:
    """Solve for each coefficient by raising the series to power r."""
    c = [Q(1)]
    for a, h in zip(A, e, strict=True):
        for _ in range(h):
            nxt = [Q(0)] * (len(c) + 1)
            for i, x in enumerate(c):
                nxt[i] += x
                nxt[i + 1] += x / a
            c = nxt
    b = [Q(1)]
    for j in range(1, k + 1):
        # [t^j] b^r is r*b_j plus the coefficient with b_j=0.
        acc = [Q(1)]
        for _ in range(r):
            nxt = [Q(0)] * (min(j, len(acc) + len(b) - 2) + 1)
            for i, x in enumerate(acc):
                for h, y in enumerate(b):
                    if i + h <= j:
                        nxt[i + h] += x * y
            acc = nxt
        target = c[j] if j < len(c) else Q(0)
        b.append((target - (acc[j] if j < len(acc) else 0)) / r)
    return b


################################################################
def iroot(n: int, r: int) -> int:
    """Compute a floor rth root by integer Newton iteration."""
    if n < 2:
        return n
    if r == 2:
        return isqrt(n)
    x = 1 << ((n.bit_length() + r - 1) // r)
    while True:
        y = ((r - 1) * x + n // x ** (r - 1)) // r
        if y >= x:
            assert x**r <= n < (x + 1) ** r
            return x
        x = y


################################################################
def ispower(n: int, r: int) -> bool:
    """Check for a perfect rth power by raising the integer root."""
    power: int = iroot(n, r) ** r
    return power == n


################################################################
def coeff_checks() -> dict[str, object]:
    """Cross-check series coefficients and test products at the cutoff."""
    checks = 0
    at_cutoff = 0
    by_r = {}
    max_bits = 0
    for r in (2, 3, 4):
        count = 0
        powers = 0
        for L in (6, 12, 24, 36):
            ds = [d for d in range(1, L + 1) if L % d == 0]
            for t in (2, 3, 4):
                for A in combinations(ds, t):
                    # Cover all exponent patterns in this finite grid.
                    for e in product(range(1, r), repeat=t):
                        k = sum(e)
                        if k % r:
                            continue
                        s = k // r
                        b = expansion(A, e, r, k + 1)
                        c = power_recursion(A, e, r, k + 1)
                        assert b == c, (A, e, r, b, c)
                        for j, z in enumerate(b):
                            assert (z * (r * r * L) ** j).denominator == 1
                            assert abs(z) <= comb(k + j - 1, k - 1)
                        ell = next(j for j in range(s + 1, k + 1) if b[j])
                        assert abs(b[ell]) >= Q(1, (r * r * L) ** ell)
                        checks += 1
                        count += 1
                        lead = prod(a**h for a, h in zip(A, e, strict=True))
                        if not ispower(lead, r):
                            continue
                        F = 4 * (4 * r * r * L) ** k + 1
                        P = prod((1 + F * a) ** h for a, h in zip(A, e, strict=True))
                        assert not ispower(P, r), (A, e, r, F)
                        at_cutoff += 1
                        powers += 1
                        max_bits = max(max_bits, P.bit_length())
        by_r[str(r)] = {
            "coefficient_cases": count,
            "leading_power_cases_at_cutoff": powers,
        }
    # Necessity of size and distinct-root hypotheses (general lemma).
    assert ispower(8 * 288, 2)
    assert ispower(9 * 289, 2)
    for F in (1, 100, 10**20):
        assert ispower(F * F, 2)
        assert ispower((1 + F) ** 2, 2)
    return {
        "coefficient_cases": checks,
        "cutoff_cases": at_cutoff,
        "by_r": by_r,
        "largest_cutoff_product_bits": max_bits,
        "controls": {
            "size_failure": {"F": 8, "A": [1, 36], "unshifted": 2304, "shifted": 2601},
            "distinctness_failure": "A=(1,1), e=(1,1), r=2 works for every F",
        },
    }


################################################################
def odd_factors_trial(n: int) -> set[int]:
    """Find primes of odd multiplicity by trial division."""
    out: set[int] = set()
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out.symmetric_difference_update({p})
        p += 1 if p == 2 else 2
    if n > 1:
        out.add(n)
    return out


################################################################
def odd_factors_sieve(n: int, spf: list[int]) -> set[int]:
    """Find primes of odd multiplicity using the smallest-factor table."""
    out: set[int] = set()
    while n > 1:
        p = spf[n]
        out.symmetric_difference_update({p})
        n //= p
    return out


################################################################
def gf2_rank_bits(rows: list[set[int]]) -> int:
    """Compute binary rank using prime incidence bit masks."""
    primes = sorted(set().union(*rows))
    pos = {p: i for i, p in enumerate(primes)}
    piv = {}
    for row in rows:
        x = sum(1 << pos[p] for p in row)
        while x:
            h = x.bit_length() - 1
            if h not in piv:
                piv[h] = x
                break
            x ^= piv[h]
    return len(piv)


################################################################
def gf2_rank_sets(rows: list[set[int]]) -> int:
    """Compute binary rank on the transposed incidence matrix."""
    primes = sorted(set().union(*rows))
    a = [{i for i, row in enumerate(rows) if p in row} for p in primes]
    rank = 0
    for col in range(len(rows)):
        pivot = next((i for i in range(rank, len(a)) if col in a[i]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for i in range(rank + 1, len(a)):
            if col in a[i]:
                a[i] ^= a[rank]
        rank += 1
    return rank


################################################################
def rank_checks() -> dict[str, object]:
    """Compare rank methods and check the factorial bounds on the grid."""
    windows = [(100, 8), (1000, 25), (10000, 80), (100000, 250)]
    bound = max(N + H for N, H in windows)
    spf = list(range(bound + 1))
    for p in range(2, isqrt(bound) + 1):
        if spf[p] == p:
            for v in range(p * p, bound + 1, p):
                if spf[v] == v:
                    spf[v] = p
    records = []
    for N, H in windows:
        rows = [odd_factors_trial(v) for v in range(N + 1, N + H + 1)]
        assert rows == [odd_factors_sieve(v, spf) for v in range(N + 1, N + H + 1)]
        rank = gf2_rank_bits(rows)
        assert rank == gf2_rank_sets(rows)
        piH = sum(spf[p] == p for p in range(2, H + 1))
        smooth = 0
        for v in range(N + 1, N + H + 1):
            y = v
            good = True
            while y > 1:
                p = spf[y]
                good &= p <= H
                y //= p
            smooth += good
        assert H - rank >= smooth - piH
        L = prod(range(N + 1, N + H + 1))
        F = factorial(N)
        cutoff = 4 * (16 * L) ** (H + 1)
        assert cutoff < F, (N, H)
        # Joint class theorem gives H-rank for the rank of the shifted
        # classes. This does not factor any shifted factorials.
        records.append(
            {
                "N": N,
                "H": H,
                "increment_rank": rank,
                "shifted_rank_lower_bound": H - rank,
                "H_smooth_increments": smooth,
                "pi_H": piH,
                "smooth_count_lower_bound": max(0, smooth - piH),
                "factorial_bit_length": F.bit_length(),
                "cutoff_bit_length": cutoff.bit_length(),
            }
        )
    # Exact family endpoint check over a bounded grid. The written proof
    # is uniform for all D>=1,a>=32; these are finite diagnostics only.
    family = 0
    for D in (1, 2, 3, 5, 10, 37):
        for a in range(32, 41):
            u = D * a * a
            v = D * (a + 1) ** 2
            N = u - 1
            H = v - u + 1
            assert u >= 15 * H
            assert v <= 2 * u
            assert v * v * 8 <= u**3
            L = prod(range(u, v + 1))
            F = factorial(N)
            assert F > 4 * (16 * L) ** 4
            assert ispower(u * v, 2)
            family += 1
    return {"windows": records, "family_checks": family}


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "schema": "D3-simultaneous-power-classes-v1",
                "scope": (
                    "Finite exact arithmetic only; general results require "
                    "the written proof."
                ),
                "coefficients": coeff_checks(),
                "ranks": rank_checks(),
            },
            indent=2,
            sort_keys=True,
        )
    )
