"""Primitive integer bases of factorial-product Padé modules (exact arithmetic)."""

# --- Imports --- #
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
Poly = list[int]
Row = list[Poly]


# --- Helpers --- #


################################################################
def mul(a: Poly, b: Poly) -> Poly:
    """Multiply polynomials in ascending coefficient order."""
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


################################################################
def trim(a: Poly) -> Poly:
    """Remove trailing zeros, keeping one zero if needed."""
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


################################################################
def jets(index: int, length: int, ode: bool = False) -> Poly:
    """Construct f_J(4w) jets by convolution or its differential equation."""
    a = [1] + [0] * (length - 1)
    if not ode:
        for j in range(1, index + 1):
            a = mul(a, [comb(2 * k, k) * j**k for k in range(length)])[:length]
        return a
    q = [1]
    for j in range(1, index + 1):
        q = mul(q, [1, -4 * j])
    for n in range(1, length):
        u = -sum((2 * n - k) * q[k] * a[n - k] for k in range(1, min(n, index) + 1))
        a[n], rem = divmod(u, 2 * n)
        assert rem == 0
    return a


################################################################
def key(row: Row) -> tuple[int, int]:
    """Return the degree and largest leading position of a nonzero row."""
    return max((len(p) - 1, i) for i, p in enumerate(row) if any(p))


################################################################
def discrepancy(row: Row, js: list[Poly], k: int) -> int:
    """Return coefficient k of the dot product with the series."""
    return sum(
        c * a[k - v]
        for p, a in zip(row, js, strict=True)
        for v, c in enumerate(p)
        if v <= k
    )


################################################################
def combine(a: Row, b: Row, u: int, v: int) -> Row:
    """Return the primitive part of u*a-v*b."""
    row = []
    for p, q in zip(a, b, strict=True):
        out = [0] * max(len(p), len(q))
        for k, c in enumerate(p):
            out[k] += u * c
        for k, c in enumerate(q):
            out[k] -= v * c
        row.append(trim(out))
    g = gcd(*(c for p in row for c in p))
    assert g
    if next(c for p in row for c in p if c) < 0:
        g = -g
    return [[c // g for c in p] for p in row]


################################################################
def basis(indices: tuple[int, ...], order: int) -> list[Row]:
    """Build a weak-Popov basis by primitive discrepancy updates."""
    t = len(indices)
    js = [jets(j, order) for j in indices]
    rows = [[[int(i == j)] for j in range(t)] for i in range(t)]
    for k in range(order):
        ds = [discrepancy(v, js, k) for v in rows]
        pivot = min((i for i in range(t) if ds[i]), key=lambda i: key(rows[i]))
        old = rows[pivot]
        for i in range(t):
            if i != pivot and ds[i]:
                rows[i] = combine(rows[i], old, ds[pivot], ds[i])
        rows[pivot] = [[0, *p] if any(p) else [0] for p in old]
        assert len({key(row)[1] for row in rows}) == t
        assert sum(key(row)[0] for row in rows) == k + 1
    return rows


################################################################
def horner(p: Poly, x: int) -> int:
    """Evaluate a polynomial exactly."""
    out = 0
    for c in reversed(p):
        out = out * x + c
    return out


################################################################
def determinant(a: list[list[int]]) -> int:
    """Compute an exact determinant by rational elimination."""
    rows = [[Fraction(x) for x in row] for row in a]
    n = len(rows)
    det = Fraction(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            det = -det
        p = rows[k][k]
        det *= p
        for i in range(k + 1, n):
            q = rows[i][k] / p
            for j in range(k + 1, n):
                rows[i][j] -= q * rows[k][j]
            rows[i][k] = Fraction(0)
    assert det.denominator == 1
    return int(det)


# --- Verification --- #


################################################################
def verify(indices: tuple[int, ...], order: int, rows: list[Row]) -> None:
    """Check every Taylor constraint and the determinant polynomial identity."""
    js = [jets(j, order, True) for j in indices]
    assert len({key(row)[1] for row in rows}) == len(indices)
    assert sum(key(row)[0] for row in rows) == order
    assert all(discrepancy(row, js, k) == 0 for row in rows for k in range(order))
    c = determinant([[horner(p, 1) for p in row] for row in rows])
    assert c
    for x in range(-order // 2, -order // 2 + order + 1):
        assert (
            determinant([[horner(p, x) for p in row] for row in rows]) == c * x**order
        )


# --- Computation --- #


################################################################
def run() -> dict[str, object]:
    """Test a complete small grid of 3-, 4- and 5-function bases."""
    records = []
    within_degree_cap = 0
    for t in (3, 4, 5):
        for js in combinations(range(1, 10, 2), t - 1):
            indices = (0, *js)
            b = js[-1]
            T = 8 * b
            for d in (4, 8, 12, 16):
                m = {3: 5 * d // 2, 4: 11 * d // 4, 5: 3 * d}[t]
                rows = basis(indices, m)
                verify(indices, m, rows)
                deg = max(key(row)[0] for row in rows)
                intercept = max(
                    Fraction(abs(c), T**k)
                    for row in rows
                    for p in row
                    for k, c in enumerate(p)
                )
                C = t * (d + 1) * 2**b + 1
                deficit = t * (d + 1) - m
                exponent = m * (m - 1) // 2 - t * d * (d + 1) // 2
                box = Fraction(C**m) * Fraction(T) ** exponent
                within = intercept**deficit <= box
                within_degree_cap += deg <= d
                records.append(
                    {
                        "indices": indices,
                        "degree_cap": d,
                        "order": m,
                        "degrees": [key(row)[0] for row in rows],
                        "max_degree": deg,
                        "max_coefficient_bits": max(
                            abs(c).bit_length() for row in rows for p in row for c in p
                        ),
                        "weighted_intercept_num_bits": intercept.numerator.bit_length(),
                        "weighted_intercept_den_bits": (
                            intercept.denominator.bit_length()
                        ),
                        "within_one_vector_real_threshold": within,
                    }
                )
    return {
        "configurations": len(records),
        "all_determinants_verified": True,
        "all_ode_constraints_verified": True,
        "within_one_vector_real_threshold": sum(
            bool(rec["within_one_vector_real_threshold"]) for rec in records
        ),
        "within_degree_cap": within_degree_cap,
        "records": records,
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
