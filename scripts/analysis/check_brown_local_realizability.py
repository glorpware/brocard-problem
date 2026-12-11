#!/usr/bin/env python3
"""Finite diagnostics for the rational local-realizability theorem.
No external dependencies. Exact integer arithmetic, not a proof of Hasse.
"""

# --- Imports --- #
import hashlib
import json
from itertools import product
from math import factorial, isqrt, prod

# --- Helpers --- #


################################################################
def primes(limit: int) -> list[int]:
    """List primes up to the inclusive limit by trial division."""
    return [
        p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


################################################################
def valuation(x: int, p: int) -> int:
    """Count factors of p in a positive integer."""
    assert x > 0
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


################################################################
def symbol(x: int, p: int) -> int:
    """Evaluate the quadratic character using reciprocity."""
    a = x % p
    z = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if p % 8 in (3, 5):
                z = -z
        a, p = p, a
        if a % 4 == p % 4 == 3:
            z = -z
        a %= p
    return z if p == 1 else 0


################################################################
def root_lifts(F: int, p: int, k: int) -> tuple[list[int], int]:
    """Return all roots of F + 1 modulo p**k and the final modulus."""
    mod = p
    roots = [r for r in range(p) if (r * r - F - 1) % p == 0]
    for _ in range(1, k):
        roots = [
            r + t * mod
            for r in roots
            for t in range(p)
            if ((r + t * mod) ** 2 - F - 1) % (mod * p) == 0
        ]
        mod *= p
    return roots, mod


################################################################
def same_class(x: int, d: int, p: int) -> bool:
    """Check whether x and d represent the same local square class."""
    vx, vd = valuation(x, p), valuation(d, p)
    if (vx - vd) % 2:
        return False
    unit: int = x // p**vx * (d // p**vd)
    return unit % 8 == 1 if p == 2 else pow(unit % p, (p - 1) // 2, p) == 1


################################################################
def local_classes(F: int, p: int, e: int) -> list[tuple[int, int]]:
    """Recover the two half-neighbors for each lifted root."""
    k = e + 6 if p == 2 else e + 3
    rr, mod = root_lifts(F, p, k)
    pairs = []
    for m in rr:
        if p == 2:
            assert m % 2
            a, b = (m - 1) // 2, (m + 1) // 2
            a %= mod // 2
            b %= mod // 2
        else:
            inv = pow(2, -1, mod)
            a = (m - 1) * inv % mod
            b = (m + 1) * inv % mod
        assert a > 0
        assert b > 0
        assert valuation(a, p) + valuation(b, p) == e
        pairs.append((a, b))
    return pairs


################################################################
def internal_formula(d: int, D: int, p: int) -> bool:
    """Predict local realizability for the split D = d times c."""
    c = D // d
    if p == 2:
        do = d // 2 if d % 2 == 0 else d
        co = c // 2 if c % 2 == 0 else c
        if D % 2 == 0:
            return co % 8 == 7 if d % 2 == 0 else do % 8 == 1
        return do % 8 == 1 or co % 8 == 7
    if d % p == 0:
        return symbol(-c, p) == 1
    if c % p == 0:
        return symbol(d, p) == 1
    return symbol(d, p) == 1 or symbol(-c, p) == 1


################################################################
def run() -> dict[str, object]:
    """Compare local predictions with explicit lifts for n from 8 to 50."""
    ps = primes(100)
    counts = {
        "indices": 0,
        "allocations": 0,
        "internal_checks": 0,
        "external_checks": 0,
        "internal_survivors": 0,
        "nontrivial_survivors": 0,
        "eligible_external_rows": 0,
        "ineligible_positive_rows": 0,
    }
    nontrivial = []
    digest = hashlib.sha256()
    for n in range(8, 51):
        F = factorial(n)
        T = F // 4
        vals = {p: valuation(T, p) for p in ps if p <= n}
        ds = [p for p, e in vals.items() if e % 2]
        D = prod(ds)
        loc = {p: local_classes(F, p, e) for p, e in vals.items()}
        ext = {}
        for q in ps:
            if q <= n or symbol(F + 1, q) != 1:
                continue
            pairs = local_classes(F, q, 0)
            labels = {
                symbol(2 * (m + 1), q) for m in range(q) if (m * m - F - 1) % q == 0
            }
            assert len(labels) == (1 if symbol(-F, q) == 1 else 2)
            ext[q] = (pairs, labels)
            counts[
                "eligible_external_rows"
                if len(labels) == 1
                else "ineligible_positive_rows"
            ] += 1
        counts["indices"] += 1
        for bits in product((0, 1), repeat=len(ds)):
            d = prod(p for p, b in zip(ds, bits, strict=False) if b)
            c = D // d
            ok = True
            counts["allocations"] += 1
            for p, pairs in loc.items():
                observed = any(
                    same_class(a, c, p) and same_class(b, d, p) for a, b in pairs
                )
                predicted = internal_formula(d, D, p)
                assert observed == predicted, (n, d, p, observed, predicted)
                ok &= observed
                counts["internal_checks"] += 1
            if ok:
                counts["internal_survivors"] += 1
                if d != 1:
                    counts["nontrivial_survivors"] += 1
                    nontrivial.append([n, d])
            for q, (pairs, labels) in ext.items():
                observed = any(
                    same_class(a, c, q) and same_class(b, d, q) for a, b in pairs
                )
                predicted = symbol(d, q) in labels
                assert observed == predicted, (n, d, q)
                counts["external_checks"] += 1
            digest.update(f"{n},{d},{int(ok)}\n".encode())
    return {
        "status": "PASS",
        "n_range": [8, 50],
        "external_prime_cap": 100,
        "counts": counts,
        "nontrivial": nontrivial,
        "allocation_sha256": digest.hexdigest(),
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
