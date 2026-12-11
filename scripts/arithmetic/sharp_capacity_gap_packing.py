#!/usr/bin/env python3
"""Exact finite controls for variable-gap coprime-factor packing; no floats."""

# --- Imports --- #
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod

# --- Helpers --- #


################################################################
def require(ok: object, label: object) -> None:
    """Stop at the first failed arithmetic check."""
    if not ok:
        raise ArithmeticError(label)


################################################################
def primes(n: int) -> list[int]:
    """List primes through the inclusive bound by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def blocks_legendre(n: int) -> dict[int, int]:
    """Recover the prime-power blocks of n!/4 by Legendre's formula."""
    out = {}
    for p in primes(n):
        q, e = n, 0
        while q:
            q //= p
            e += q
        out[p] = p ** (e - (2 if p == 2 else 0))
    return out


################################################################
def factor(n: int) -> dict[int, int]:
    """Factor the integer by trial division, recording multiplicities."""
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


################################################################
def subset_products(bs: list[int]) -> list[int]:
    """Enumerate all subset products including the empty product."""
    out = [1]
    for b in bs:
        out += [b * x for x in out]
    return out


################################################################
def all_pairs(bs: dict[int, int]) -> list[tuple[int, int]]:
    """Orient every unitary factor pair with the even member first."""
    N = prod(bs.values())
    return [
        (u, N // u)
        for t in subset_products([b for p, b in bs.items() if p != 2])
        for u in [t * bs[2]]
    ]


################################################################
def exact_wide_scan(limit: int = 63) -> dict[str, object]:
    """Compare exhaustive and meet-in-the-middle gap searches."""
    exps = {2: -2}
    F = 1
    examined, mitm_candidates = 0, 0
    hits, profile = [], []
    for n in range(2, limit + 1):
        F *= n
        for p, e in factor(n).items():
            exps[p] = exps.get(p, 0) + e
        if n < 4:
            continue
        N, H = F // 4, 1 << (n // 5)
        a = blocks_legendre(n)
        b = {p: p**e for p, e in exps.items()}
        require(a == b and prod(a.values()) == N, ("block mismatch", n))
        # A: enumerate all even-selected factors, i.e. every unordered split.
        first = []
        count = 0
        for u, v in all_pairs(a):
            count += 1
            if abs(u - v) <= H:
                first.append(tuple(sorted((u, v))))
        require(count == 1 << (len(a) - 1), ("subset count", n))
        examined += count
        # B: find odd-selected factors in a conservative root bracket by MITM.
        # Independent factor accumulation, split differently, and exact gap test.
        odds = [v for p, v in sorted(b.items(), reverse=True) if p != 2]
        left = subset_products(odds[::2])
        right = sorted(subset_products(odds[1::2]))
        h = isqrt(N)
        lo, hi = max(1, h - H), h + H + 1
        second = []
        for left_product in left:
            i = bisect_left(right, (lo + left_product - 1) // left_product)
            j = bisect_right(right, hi // left_product)
            for r in right[i:j]:
                mitm_candidates += 1
                u = left_product * r
                v = N // u
                require(
                    N % u == 0 and gcd(u, v) == 1 and u % 2 == 1,
                    ("MITM invalid", n, u, v),
                )
                if abs(u - v) <= H:
                    second.append(tuple(sorted((u, v))))
        require(sorted(first) == sorted(second), ("wide scan mismatch", n))
        hits += [[n, u, v, v - u] for u, v in sorted(first)]
        profile.append([n, count, len(first)])
    return {
        "limit": limit,
        "enumerated_unordered_splits": examined,
        "mitm_bracket_candidates": mitm_candidates,
        "hits": hits,
        "profile": profile,
    }


################################################################
def check_determinants(limit: int = 22) -> dict[str, object]:
    """Test the determinant bound for every orientation of each pair."""
    # All unordered pairs at these n; compare all four orientation choices.
    rows = [
        (n, u, v) for n in range(4, limit + 1) for u, v in all_pairs(blocks_legendre(n))
    ]
    blocks = {n: blocks_legendre(n) for n in range(4, limit + 1)}
    counts: Counter[str] = Counter()
    shortcut = None
    for (n, u, v), (m, s, t) in combinations(rows, 2):
        for (u1, v1), (u2, v2) in product(((u, v), (v, u)), ((s, t), (t, s))):
            d = u1 * v2 - u2 * v1
            g1, g2 = v1 - u1, v2 - u2
            M = prod(q for q in blocks[n].values() if (u1 % q == 0) == (u2 % q == 0))
            M2 = gcd(u1, u2) * gcd(v1, v2)
            require(
                d != 0 and d == g2 * u1 - g1 * u2 and M == M2 and d % M == 0,
                ("determinant", n, m, u1, v1, u2, v2),
            )
            require(abs(d) <= abs(g2) * u1 + abs(g1) * u2, "triangle")
            counts["oriented_comparisons"] += 1
            counts["same_index" if n == m else "distinct_index"] += 1
            if g1 != g2:
                counts["unequal_signed_gaps"] += 1
            if g1 * g2 < 0:
                counts["opposite_gap_signs"] += 1
            if shortcut is None and (u1 - u2) % M:
                shortcut = [n, u1, v1, m, u2, v2, M, d, u1 - u2]
    require(shortcut is not None, "missing counterexample to unscaled difference")
    require(2 * 6 - 4 * 3 == 0 and gcd(4, 6) != 1, "nonprimitive zero control")
    return {
        "limit": limit,
        "rows": len(rows),
        "counts": dict(counts),
        "unscaled_difference_counterexample": shortcut,
        "nonprimitive_zero_determinant": [[2, 3], [4, 6]],
    }


################################################################
def check_packing(limit: int = 22) -> dict[str, dict[str, int]]:
    """Check prefix packing on factorial windows and synthetic signs."""
    counts: Counter[str] = Counter()
    for a in range(4, limit + 1):
        bs = blocks_legendre(a)
        N = prod(bs.values())
        for b in range(a, min(a + 3, limit) + 1):
            T = factorial(b) // 4
            rows = [
                (n, u, v)
                for n in range(a, b + 1)
                for u, v in all_pairs(blocks_legendre(n))
            ]
            for H in sorted({1, 1 << (a // 5), isqrt(N)}):
                require(H * H <= N, "height domain")
                selected = [(n, u, v) for n, u, v in rows if abs(u - v) <= H]
                K = len(selected)
                B = 16 * H * H * T
                counts["windows"] += 1
                counts["selected_rows"] += K
                for (_n, u, v), (_m, s, t) in combinations(selected, 2):
                    M = prod(q for q in bs.values() if (u % q == 0) == (s % q == 0))
                    d = u * t - v * s
                    require(
                        d != 0 and d % M == 0 and M * M <= d * d <= B,
                        "window determinant",
                    )
                    counts["window_pair_checks"] += 1
                for y in bs:
                    pp = [q for p, q in bs.items() if p <= y]
                    P = prod(pp)
                    groups = Counter(
                        tuple(u % q == 0 for q in pp) for _, u, v in selected
                    )
                    for L in groups.values():
                        counts["prefix_classes"] += 1
                        if L >= 2:
                            require(
                                P**L * N ** (L - 2) <= B ** (L - 1), "integer packing"
                            )
                            counts["multirow_classes"] += 1
                        if P * N > B:
                            counts["strict_margin_classes"] += 1
                            if L >= 2:
                                counts["strict_multirow_classes"] += 1
    # Synthetic weighted sign arrays test the exact norm inequality with the
    # smallest possible pairwise bound, independent of factorial height.
    qs = [32, 9, 5, 7, 11]
    N = prod(qs)
    arr = [(1, 1, *tail) for tail in product((-1, 1), repeat=3)]
    synth: Counter[str] = Counter()
    for L in range(2, len(arr) + 1):
        for system in combinations(arr, L):
            B = max(
                prod(q for q, x, y in zip(qs, r, s, strict=False) if x == y) ** 2
                for r, s in combinations(system, 2)
            )
            P = qs[0] * qs[1]
            require(P**L * N ** (L - 2) <= B ** (L - 1), "synthetic packing")
            synth["systems"] += 1
            if P * N > B:
                synth["strict_margin"] += 1
            if P**L * N ** (L - 2) == B ** (L - 1):
                synth["equality"] += 1
    return {"factorial": dict(counts), "synthetic": dict(synth)}


################################################################
def false_survivors() -> dict[str, object]:
    """Construct residue controls that fail the final gap identity."""
    # Arbitrary-depth controls, not factorials. Force every prime below q.
    rows = []
    for q in (7, 11, 13, 17, 19):
        for r in (1, 2, 4, 8, 16):
            t = (q - 1) * r
            bs = [p**t for p in primes(q - 1)]
            A = prod(bs)
            z = q**r
            u = A * (z + 1) + 1
            v = A * z
            E = u * z
            N = A * E
            H = 1 << (t // 5)
            Z = isqrt(2 * E // A)
            require(
                gcd(A, E) == gcd(u, v) == gcd(z, u) == 1, "false survivor coprimality"
            )
            require(
                u % 2 == 1 and all(E % p for p in primes(q - 1)),
                "false survivor roughness",
            )
            require(2 * H * H <= N and z <= Z and 2 * z > Z, "false survivor height")
            require(
                all(G > 2 * H * Z and z == E % G for G in bs),
                "forced residue agreement",
            )
            require(
                gcd(z, N) == z and E % z == 0 and A * z * z + z != E,
                "false survivor final identity",
            )
            require(
                u - v == A + 1 > H and z * (u - v) < 2 * v,
                "near balance with large gap",
            )
            rows.append([q, r, t, z.bit_length(), A.bit_length(), H.bit_length()])
    return {"controls": len(rows), "profiles": rows}


################################################################
def run() -> dict[str, object]:
    """Collect the gap, determinant and packing controls."""
    return {
        "wide_scan": exact_wide_scan(),
        "determinants": check_determinants(),
        "packing": check_packing(),
        "false_survivors": false_survivors(),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
