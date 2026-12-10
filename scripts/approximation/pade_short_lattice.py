"""Exact saturated Taylor kernel and weighted lattice reduction experiment."""

# --- Imports --- #
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations

from pade_module_basis import basis, combine, discrepancy, jets, key, verify

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
Vector = list[int]


# --- Helpers --- #


################################################################
def dot(a: Vector, b: Vector) -> int:
    """Integer dot product."""
    return sum(x * y for x, y in zip(a, b, strict=True))


################################################################
def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Extended Euclidean algorithm with nonnegative gcd."""
    r, s = abs(a), abs(b)
    u, v = 1, 0
    x, y = 0, 1
    while s:
        q = r // s
        r, s = s, r - q * s
        u, v = v, u - q * v
        x, y = y, x - q * y
    return r, u if a >= 0 else -u, x if b >= 0 else -x


################################################################
def gram_schmidt(rows: list[Vector]) -> tuple[list[list[Fraction]], list[Fraction]]:
    """Exact Gram-Schmidt via the integer Gram matrix."""
    n = len(rows)
    mu = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    norm = [Fraction(0) for _ in range(n)]
    for i in range(n):
        for j in range(i):
            mu[i][j] = (
                Fraction(dot(rows[i], rows[j]))
                - sum(mu[i][k] * mu[j][k] * norm[k] for k in range(j))
            ) / norm[j]
        norm[i] = Fraction(dot(rows[i], rows[i])) - sum(
            mu[i][k] ** 2 * norm[k] for k in range(i)
        )
        assert norm[i] > 0
    return mu, norm


################################################################
def lll(rows: list[Vector]) -> list[Vector]:
    """Exact delta=3/4 LLL, updating Gram-Schmidt under adjacent swaps."""
    rows = sorted((r[:] for r in rows), key=lambda r: dot(r, r))
    if len(rows) < 2:
        return rows
    mu, norm = gram_schmidt(rows)
    k = 1
    half = Fraction(1, 2)
    delta = Fraction(3, 4)
    while k < len(rows):
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > half:
                x = mu[k][j] + half
                q = x.numerator // x.denominator
                rows[k] = [a - q * b for a, b in zip(rows[k], rows[j], strict=True)]
                for i in range(j):
                    mu[k][i] -= q * mu[j][i]
                mu[k][j] -= q
        if norm[k] >= (delta - mu[k][k - 1] ** 2) * norm[k - 1]:
            k += 1
            continue
        old = mu[k][k - 1]
        new_norm = norm[k] + old**2 * norm[k - 1]
        new_mu = old * norm[k - 1] / new_norm
        norm[k] = norm[k] * norm[k - 1] / new_norm
        norm[k - 1] = new_norm
        rows[k], rows[k - 1] = rows[k - 1], rows[k]
        for j in range(k - 1):
            mu[k][j], mu[k - 1][j] = mu[k - 1][j], mu[k][j]
        mu[k][k - 1] = new_mu
        for i in range(k + 1, len(rows)):
            h = mu[i][k]
            mu[i][k] = mu[i][k - 1] - old * h
            mu[i][k - 1] = h + new_mu * mu[i][k]
        k = max(1, k - 1)
    check, g = gram_schmidt(rows)
    assert check == mu
    assert g == norm
    assert all(abs(mu[i][j]) <= half for i in range(len(rows)) for j in range(i))
    assert all(
        norm[i] >= (delta - mu[i][i - 1] ** 2) * norm[i - 1]
        for i in range(1, len(rows))
    )
    return rows


################################################################
def saturated_kernel(A: list[Vector], weights: Vector, t: int, d: int) -> list[Vector]:
    """Intersect the complete integer lattice with each exact linear equation."""
    u = len(weights)
    # The first block is the constant series; the first d+1 equations
    # determine its coefficients uniquely over the integers.
    assert u == t * (d + 1)
    V = []
    for j in range(d + 1, u):
        v = [0] * u
        v[j] = weights[j]
        for k in range(d + 1):
            v[k] = -A[k][j] * weights[k]
        V.append(v)
    V = lll(V)
    for a in A[d + 1 :]:
        c = [sum(x // w * y for x, w, y in zip(v, weights, a, strict=True)) for v in V]
        if not any(c):
            continue
        i = next(i for i, x in enumerate(c) if x)
        V[0], V[i] = V[i], V[0]
        c[0], c[i] = c[i], c[0]
        for j in range(1, len(V)):
            if not c[j]:
                continue
            first, second = V[0], V[j]
            g, x, y = bezout(c[0], c[j])
            assert x * c[0] + y * c[j] == g
            V[0] = [x * h + y * k for h, k in zip(first, second, strict=True)]
            V[j] = [
                -(c[j] // g) * h + (c[0] // g) * k
                for h, k in zip(first, second, strict=True)
            ]
            c[0], c[j] = g, 0
        V = lll(V[1:])
    for v in V:
        assert all(x % w == 0 for x, w in zip(v, weights, strict=True))
    return [[x // w for x, w in zip(v, weights, strict=True)] for v in V]


################################################################
def as_row(v: Vector, t: int, d: int) -> list[list[int]]:
    """Convert a coefficient vector into a polynomial row."""
    out = []
    for i in range(t):
        p = v[i * (d + 1) : (i + 1) * (d + 1)]
        while len(p) > 1 and not p[-1]:
            p.pop()
        out.append(p)
    return out


################################################################
def reduce_module(rows: list[list[list[int]]]) -> list[list[list[int]]]:
    """Reduce a finite generating family over Q[w] by leading-position cancellation."""
    rows = [[p[:] for p in row] for row in rows]
    while True:
        rows = [row for row in rows if any(c for p in row for c in p)]
        seen: dict[int, int] = {}
        conflict = None
        for i, row in enumerate(rows):
            _, pos = key(row)
            if pos in seen:
                conflict = seen[pos], i, pos
                break
            seen[pos] = i
        if conflict is None:
            return rows
        a, b, pos = conflict
        if key(rows[a])[0] > key(rows[b])[0]:
            a, b = b, a
        deg = key(rows[b])[0] - key(rows[a])[0]
        u = rows[a][pos][-1]
        v = rows[b][pos][-1]
        shifted = [[0] * deg + p if any(p) else [0] for p in rows[a]]
        try:
            rows[b] = combine(rows[b], shifted, u, v)
        except AssertionError:
            # combine rejects the zero row; the exact equality is checked here.
            assert all(
                u * (p[k] if k < len(p) else 0) == v * (q[k] if k < len(q) else 0)
                for p, q in zip(rows[b], shifted, strict=True)
                for k in range(max(len(p), len(q)))
            )
            rows[b] = [[0] for _ in rows[b]]


################################################################
def rational_rank(rows: list[Vector]) -> int:
    """Independent rational row-rank test without using LLL."""
    if not rows:
        return 0
    a = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][j]
        a[r] = [x / p for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][j]:
                k = a[i][j]
                a[i] = [x - k * y for x, y in zip(a[i], a[r], strict=True)]
        r += 1
        if r == len(a):
            break
    return r


################################################################
def _intercept(v: Vector, T: int, d: int) -> Fraction:
    """Measure the largest weighted coefficient across polynomial blocks."""
    return max(Fraction(abs(c), T ** (j % (d + 1))) for j, c in enumerate(v))


# --- Computation --- #


################################################################
def run() -> dict[str, object]:
    """Check short-family generation on a small, predetermined grid."""
    records = []
    grid = [
        ((0, *js), d)
        for t in (3, 4, 5)
        for js in combinations(range(1, 10, 2), t - 1)
        for d in (4, 6)
    ]
    for indices, d in grid:
        t = len(indices)
        b = indices[-1]
        T = 8 * b
        m = {3: 5 * d // 2, 4: 11 * d // 4, 5: 3 * d}[t]
        u = t * (d + 1)
        js = [jets(j, m) for j in indices]
        A = [
            [a[v - k] if k <= v else 0 for a in js for k in range(d + 1)]
            for v in range(m)
        ]
        weights = [T ** (d - j % (d + 1)) for j in range(u)]
        V = saturated_kernel(A, weights, t, d)
        assert all(dot(a, v) == 0 for a in A for v in V)
        assert len(V) == u - m
        C = t * (d + 1) * 2**b + 1
        delta = u - m
        box = Fraction(C**m) * Fraction(T) ** (m * (m - 1) // 2 - t * d * (d + 1) // 2)

        short_vectors = [v for v in V if _intercept(v, T, d) ** delta <= box]
        short = [as_row(v, t, d) for v in short_vectors]
        independent_jets = [jets(j, m, True) for j in indices]
        assert all(
            discrepancy(row, independent_jets, k) == 0
            for row in short
            for k in range(m)
        )
        reduced = reduce_module(short)
        rank = len(reduced)
        degree_sum = sum(key(row)[0] for row in reduced)
        full = rank == t and degree_sum == m
        if full:
            verify(indices, m, reduced)
        # Independent sufficient certificate: the short vectors span the whole
        # degree-bounded Taylor kernel, which contains a canonical full module basis.
        canonical = basis(indices, m)
        independent_full = (
            rational_rank(A) == m
            and rational_rank(short_vectors) == u - m
            and max(key(row)[0] for row in canonical) <= d
        )
        if independent_full:
            verify(indices, m, canonical)
            assert full
        records.append(
            {
                "indices": indices,
                "degree_cap": d,
                "order": m,
                "kernel_dimension": len(V),
                "short_vectors": len(short),
                "module_rank": rank,
                "module_degree_sum": degree_sum,
                "generates_full_module": full,
                "independent_full_kernel_certificate": independent_full,
                "max_coefficient_bits": max(abs(c).bit_length() for v in V for c in v),
            }
        )
    return {
        "configurations": len(records),
        "full_module_within_one_vector_threshold": sum(
            bool(rec["generates_full_module"]) for rec in records
        ),
        "independent_full_kernel_certificates": sum(
            bool(rec["independent_full_kernel_certificate"]) for rec in records
        ),
        "records": records,
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
