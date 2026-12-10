"""Exact scaled Taylor matrices, signed minors and primitive kernel vectors."""

# --- Imports --- #
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def mul(a: list[int], b: list[int]) -> list[int]:
    """Multiply integer polynomials in ascending coefficient order."""
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


################################################################
def series(index: int, order: int, ode: bool = False) -> list[int]:
    """Construct f_J(4z) by binomial convolution or its differential equation."""
    a = [1] + [0] * (order - 1)
    if not ode:
        for j in range(1, index + 1):
            a = mul(a, [comb(2 * k, k) * j**k for k in range(order)])[:order]
        return a
    q = [1]
    for j in range(1, index + 1):
        q = mul(q, [1, -4 * j])
    for n in range(1, order):
        u = -sum((2 * n - k) * q[k] * a[n - k] for k in range(1, min(n, index) + 1))
        a[n], rem = divmod(u, 2 * n)
        assert rem == 0
    return a


################################################################
def matrix(
    indices: tuple[int, ...], d: int, m: int, ode: bool = False
) -> list[list[int]]:
    """Return the first m Taylor rows of the scaled polynomial blocks."""
    g = [series(index, m, ode) for index in indices]
    return [
        [a[v - k] if k <= v else 0 for a in g for k in range(d + 1)] for v in range(m)
    ]


################################################################
def determinant(rows: list[list[int]]) -> int:
    """Compute an exact determinant by fraction-free Bareiss elimination."""
    a = [row[:] for row in rows]
    n = len(a)
    sign, prev = 1, 1
    for k in range(n - 1):
        i = next((i for i in range(k, n) if a[i][k]), None)
        if i is None:
            return 0
        if i != k:
            a[k], a[i] = a[i], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[i][j] * p - a[i][k] * a[k][j], prev)
                assert rem == 0
            a[i][k] = 0
        prev = p
    return sign * a[-1][-1]


################################################################
def primitive(v: list[int]) -> list[int]:
    """Remove content and choose a positive first nonzero entry."""
    g = gcd(*v)
    assert g
    v = [x // g for x in v]
    return v if next(x for x in v if x) > 0 else [-x for x in v]


################################################################
def rational_kernel(rows: list[list[int]]) -> list[int]:
    """Independently recover the primitive one-dimensional kernel by RREF."""
    a = [[Fraction(x) for x in row] for row in rows]
    m, n = len(a), len(a[0])
    pivots: list[int] = []
    for j in range(n):
        r = len(pivots)
        i = next((i for i in range(r, m) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        h = a[r][j]
        a[r] = [x / h for x in a[r]]
        for i in range(m):
            if i != r and a[i][j]:
                h = a[i][j]
                a[i] = [x - h * y for x, y in zip(a[i], a[r], strict=True)]
        pivots.append(j)
        if len(pivots) == m:
            break
    assert len(pivots) == m
    free = next(j for j in range(n) if j not in pivots)
    v = [Fraction(0)] * n
    v[free] = Fraction(1)
    for i, j in enumerate(pivots):
        v[j] = -a[i][free]
    denominator = lcm(*(x.denominator for x in v))
    return primitive([int(x * denominator) for x in v])


################################################################
def rank_mod(rows: list[list[int]], p: int) -> int:
    """Compute rank independently over the prime field F_p."""
    a = [[x % p for x in row] for row in rows]
    m, n = len(a), len(a[0])
    r = 0
    for j in range(n):
        i = next((i for i in range(r, m) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        inverse = pow(a[r][j], -1, p)
        a[r] = [x * inverse % p for x in a[r]]
        for i in range(r + 1, m):
            if a[i][j]:
                h = a[i][j]
                a[i] = [(x - h * y) % p for x, y in zip(a[i], a[r], strict=True)]
        r += 1
        if r == m:
            break
    return r


################################################################
def primes(n: int) -> list[int]:
    """Return all primes at most n by trial division."""
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


################################################################
def outside(v: int, cap: int) -> bool:
    """Test whether a nonzero integer has a prime divisor exceeding cap."""
    v = abs(v)
    assert v
    for p in primes(cap):
        while v % p == 0:
            v //= p
    return v > 1


# --- Computation --- #


################################################################
def run() -> dict[str, object]:
    """Execute the complete finite grid and all independent cross-checks."""
    configs = rank_checks = rank_drops = outside_b = outside_mb = 0
    max_content_bits = max_height_bits = 0
    example: dict[str, object] | None = None
    for first, last in combinations(range(1, 12, 2), 2):
        for d in range(9):
            m = 3 * d + 2
            c = matrix((0, first, last), d, m)
            assert c == matrix((0, first, last), d, m, True)
            v = [
                (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in c])
                for j in range(m + 1)
            ]
            content = gcd(*v)
            w = primitive(v)
            assert w == rational_kernel(c)
            assert all(
                sum(x * y for x, y in zip(row, w, strict=True)) == 0 for row in c
            )
            original = primitive([x * 4 ** (d - j % (d + 1)) for j, x in enumerate(w)])
            leads = [original[(i + 1) * (d + 1) - 1] for i in range(3)]
            assert all(leads)
            outside_b += any(outside(x, last) for x in leads)
            outside_mb += any(outside(x, m + last) for x in leads)
            max_content_bits = max(max_content_bits, content.bit_length())
            max_height_bits = max(
                max_height_bits, max(abs(x).bit_length() for x in original)
            )
            for p in primes(31):
                rank = rank_mod(c, p)
                assert (rank < m) == (content % p == 0)
                rank_checks += 1
                rank_drops += rank < m
            if (first, last, d) == (1, 3, 2):
                assert leads == [58761, -334256, 781984]
                assert 6529 in primes(6529)
                assert leads[0] % 6529 == 0
                example = {
                    "A": first,
                    "B": last,
                    "d": d,
                    "primitive_original": original,
                    "scaled_minor_content": str(content),
                    "large_prime": 6529,
                }
            configs += 1
    for d in range(1, 10001):
        m = 3 * d
        delta = 2 * d + 5
        assert 2 * delta > m
        assert 2 * d * delta + 5 * d * (d + 1) > m * (m - 1)
    return {
        "configurations": configs,
        "odd_indices_max": 11,
        "degree_max": 8,
        "all_maximal_rank": True,
        "all_exact_component_degrees": True,
        "modular_rank_checks": rank_checks,
        "rank_drops": rank_drops,
        "some_leading_prime_above_B": outside_b,
        "some_leading_prime_above_m_plus_B": outside_mb,
        "maximum_scaled_minor_content_bits": max_content_bits,
        "maximum_original_coefficient_bits": max_height_bits,
        "box_scalar_checks": 10000,
        "example": example,
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
