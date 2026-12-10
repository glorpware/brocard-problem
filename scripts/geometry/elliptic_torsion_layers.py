"""Finite checks for the E6 dyadic layers and torsion-resolved valuations.

Run from scripts/geometry: python3 elliptic_torsion_layers.py > certificate.json
Requires only the standard library and the preceding E6 elliptic_depth_scan.py.
This verifies finite arithmetic, not Darmon--Merel, Siegel, or the asymptotics.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from math import gcd, isqrt
from typing import overload

import elliptic_depth_scan as ed

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
ModPoint = tuple[int, int] | None
RationalPoint = tuple[Fraction, Fraction] | None
Point = ModPoint | RationalPoint
LocalRow = tuple[int, int, int, str | None]


# --- Helpers --- #


################################################################
@overload
def add(left: RationalPoint, right: RationalPoint, p: None = None) -> RationalPoint: ...


################################################################
@overload
def add(left: ModPoint, right: ModPoint, p: int) -> ModPoint: ...


################################################################
def add(left: Point, right: Point, p: int | None = None) -> Point:
    """Independent affine chord-and-tangent addition over Q or F_p."""
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if p is None:
        if x == u and y == -v:
            return None
        t = Fraction(3 * x * x - 36, 2 * y) if left == right else Fraction(v - y, u - x)
        z = t * t - x - u
        return z, t * (x - z) - y
    if not (
        isinstance(x, int)
        and isinstance(y, int)
        and isinstance(u, int)
        and isinstance(v, int)
    ):
        raise TypeError("finite-field coordinates must be integers")
    if x == u and (y + v) % p == 0:
        return None
    a, b = (3 * x * x - 36, 2 * y) if left == right else (v - y, u - x)
    slope = a * pow(b, -1, p) % p
    new_x = (slope * slope - x - u) % p
    return new_x, (slope * (x - new_x) - y) % p


################################################################
def mul(q: ModPoint, r: int, p: int) -> ModPoint:
    """Multiply a point modulo p by a nonnegative integer."""
    ans = None
    while r:
        if r & 1:
            ans = add(ans, q, p)
        r //= 2
        if r:
            q = add(q, q, p)
    return ans


################################################################
def affine_rank(q: ModPoint, p: int) -> int:
    """Least positive order by BSGS, without CM count or factor stripping."""
    bound = (p + 1 + isqrt(4 * p)) // 4
    w = isqrt(bound) + 1
    table: dict[ModPoint, int] = {None: 0}
    t = None
    for i in range(1, w):
        t = add(t, q, p)
        if t is None:
            return i
        assert t not in table
        table[t] = i
    step = add(t, q, p)
    t = step
    for j in range(1, (bound + w - 1) // w + 1):
        if t in table:
            r = j * w - table[t]
            assert 0 < r <= bound
            return r
        t = add(t, step, p)
    raise ArithmeticError(f"no rank at {p}")


################################################################
def local_table(bound: int) -> tuple[list[LocalRow], list[LocalRow]]:
    """Compute the local rank, initial depth, torsion component and orbit norms."""
    ps = ed.primes(bound)
    odd = ed.split_representations(bound, set(ps))
    out: list[LocalRow] = []
    norms: list[LocalRow] = []
    for p in ps:
        if p in (2, 3):
            out.append((p, 1 if p == 2 else 3, 1, None))
            continue
        q = (25 * pow(4, -1, p) % p, -35 * pow(8, -1, p) % p)
        rho = affine_rank(q, p)
        lam, m = ed.depth(p, odd)
        assert m % rho == 0
        assert m < p
        assert rho == (2 if p in (5, 7) else ed.rank(p, m))
        slot = None
        if rho % 2 == 0:
            half = mul(q, rho // 2, p)
            assert half is not None
            x, y = half
            assert y == 0
            slot = {0: "a", 6 % p: "c", -6 % p: "d"}[x]
            if p >= 11:
                xx, zz = ed.x_ladder(rho // 2, p, p)
                assert zz
                assert (xx - x * zz) % p == 0
        assert slot != "a" or p % 4 == 1
        if p % 4 == 1:
            # Count the Z[i]-orbit directly by its quotient by <Q>.
            nonsquare = next(z for z in range(2, p) if pow(z, (p - 1) // 2, p) == p - 1)
            i = pow(nonsquare, (p - 1) // 4, p)
            assert i * i % p == p - 1
            iq = (-q[0] % p, i * q[1] % p)
            subgroup: set[ModPoint] = {None}
            t: ModPoint = q
            while t is not None:
                assert t not in subgroup
                subgroup.add(t)
                t = add(t, q, p)
            assert len(subgroup) == rho
            t = iq
            g = 1
            while t not in subgroup:
                t = add(t, iq, p)
                g += 1
                assert g <= rho
            norm = rho * g
            assert rho % g == 0
            assert norm < p
            if slot == "a":
                assert rho % 2 == 0
                assert (rho // 2) % g == 0
            norms.append((p, rho, norm, slot))
        out.append((p, rho, lam, slot))
    return out, norms


################################################################
def vp(a: int, p: int) -> int:
    """Return the p-adic valuation of a nonzero component."""
    return ed.valuation(a, p)


################################################################
def predicted(r: int, row: LocalRow) -> dict[str, int]:
    """Predict the four component valuations at a given multiple of Q."""
    p, rho, lam, slot = row
    val = dict.fromkeys("abcd", 0)
    if p == 2:
        val["b"] = 1 + vp(r, 2)
    elif p == 3:
        val["b"] = vp(r, 3)
    elif r % rho == 0:
        val["b"] = lam + vp(r // rho, p)
    elif (2 * r) % rho == 0:
        assert slot is not None
        val[slot] = lam + vp(2 * r // rho, p)
    return val


################################################################
def check_rational(
    rows: list[LocalRow], limit: int, prime_bound: int
) -> dict[str, int]:
    """Compare local predictions and torsion identities with rational multiples."""
    q = (Fraction(25, 4), Fraction(-35, 8))
    t = None
    tuples = {}
    comparisons = translations = doubles = 0
    for r in range(1, limit + 1):
        t = add(t, q)
        assert t is not None
        x, y = t
        a, b = isqrt(x.numerator), isqrt(x.denominator)
        c, d = isqrt(a * a - 6 * b * b), isqrt(a * a + 6 * b * b)
        assert Fraction(a * a, b * b) == x
        assert c * c == a * a - 6 * b * b
        assert d * d == a * a + 6 * b * b
        assert abs(y) == Fraction(a * c * d, b**3)
        vals = dict(zip("abcd", (a, b, c, d), strict=True))
        assert all(
            gcd(u, v) == 1
            for i, u in enumerate(vals.values())
            for v in list(vals.values())[i + 1 :]
        )
        assert gcd(a * c * d, 6) == 1
        tuples[r] = (a, b, c, d)
        for row in rows:
            if row[0] > prime_bound:
                break
            assert predicted(r, row) == {s: vp(z, row[0]) for s, z in vals.items()}
            comparisons += 4
        for e, want in [
            (0, Fraction(-36 * b * b, a * a)),
            (6, Fraction(6 * d * d, c * c)),
            (-6, Fraction(-6 * c * c, d * d)),
        ]:
            u = add(t, (Fraction(e), Fraction(0)))
            assert u is not None
            assert u[0] == want
            translations += 1
    for r in range(1, limit // 2 + 1):
        a, b, c, d = tuples[r]
        assert tuples[2 * r][1] == 2 * a * b * c * d
        doubles += 1
    return {
        "component_valuation_comparisons": comparisons,
        "torsion_translations": translations,
        "doubling_checks": doubles,
        "rational_index_bound": limit,
        "rational_prime_bound": prime_bound,
    }


################################################################
def layer_bounds(n: int) -> tuple[int, int]:
    """Return the guaranteed layer count and its base-two kernel exponent."""
    if n < 4:
        raise ValueError("requires n>=4")
    s = n - n.bit_count() - 1
    h = n.bit_length() - 2
    assert s > h
    layers = s - h
    exponent = layers * (s + h + 3) // 2
    if n <= 1000:
        assert exponent == sum(i + 1 for i in range(h + 1, s + 1))
    return layers, exponent


# --- Computation --- #


################################################################
def run(
    bound: int = 10000, limit: int = 64, prime_bound: int = 1000
) -> dict[str, object]:
    """Cross-check finite-field and rational data and summarize the layer bounds."""
    assert bound >= prime_bound >= 7
    rows, norms = local_table(bound)
    stats = check_rational(rows, limit, prime_bound)
    counts = {
        s: sum(row[3] == s for row in rows if row[0] >= 5)
        for s in ["a", "c", "d", None]
    }
    table_hash = hashlib.sha256(
        json.dumps(rows, separators=(",", ":")).encode()
    ).hexdigest()
    for n in range(4, 100001):
        layer_bounds(n)
    examples = {
        str(n): dict(
            zip(
                ("minimum_layer_count", "base_two_kernel_exponent"),
                layer_bounds(n),
                strict=True,
            )
        )
        for n in (4, 5, 6, 7, 8, 10, 20, 100, 1000, 10000, 100000)
    }
    return {
        "prime_bound": bound,
        "good_prime_rank_comparisons": len(rows) - 2,
        "torsion_classes": {str(s): v for s, v in counts.items()},
        "local_table_sha256": table_hash,
        "split_orbit_norm_checks": len(norms),
        "split_norm_table_sha256": hashlib.sha256(
            json.dumps(norms, separators=(",", ":")).encode()
        ).hexdigest(),
        "split_norm_table_encoding": (
            "compact JSON rows [p,rho,norm,component], increasing p"
        ),
        "local_table_encoding": (
            "compact JSON rows [p,rho,lambda,component], increasing p"
        ),
        "rational_checks": stats,
        "factorial_index_bound_checked": 100000,
        "factorial_layer_examples": examples,
    }


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=10000)
    parser.add_argument("--indices", type=int, default=64)
    parser.add_argument("--rational-primes", type=int, default=1000)
    a = parser.parse_args()
    print(json.dumps(run(a.bound, a.indices, a.rational_primes), indent=2))
