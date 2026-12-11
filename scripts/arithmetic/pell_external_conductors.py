"""Exact external-conductor tests: two Pell/rank methods and reduced forms.

Run without -O: assertions are part of the evidence. Standard library only.
"""

# --- Imports --- #
import argparse
import json
from functools import lru_cache
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from typing import TypedDict

# --- Types --- #

type Pair = tuple[int, int]


################################################################
class ConductorReport(TypedDict):
    """Local rank profiles and the independent reduced-form counts."""

    range: list[int]
    prime_cap: int
    counts: dict[str, int]
    rows: list[dict[str, object]]
    class_counts: dict[str, list[int]]


# --- Helpers --- #


################################################################
def primes(n: int) -> list[int]:
    """List primes through the inclusive bound by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def val(a: int, p: int) -> int:
    """Count the factors of p in the nonzero input."""
    assert a > 0
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


################################################################
def leg(a: int, p: int) -> int:
    """Compute the Legendre symbol by Euler's criterion."""
    z = pow(a % p, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


################################################################
@lru_cache(None)
def fundamental(D: int) -> Pair:
    """Full integer convergents, stopping at the first positive norm one."""
    r = isqrt(D)
    m, d, a = 0, 1, r
    x0, x1, y0, y1 = 0, 1, 1, 0
    while True:
        x0, x1 = x1, a * x1 + x0
        y0, y1 = y1, a * y1 + y0
        m = d * a - m
        d = (D - m * m) // d
        a = (r + m) // d
        if d == 1 and x1 * x1 - D * y1 * y1 == 1:
            return x1, y1


################################################################
def mul(u: Pair, v: Pair, D: int, M: int) -> Pair:
    """Multiply Pell coordinates modulo M."""
    return ((u[0] * v[0] + D * u[1] * v[1]) % M, (u[0] * v[1] + u[1] * v[0]) % M)


################################################################
def power(u: Pair, k: int, D: int, M: int) -> Pair:
    """Raise a Pell unit to a power by modular repeated squaring."""
    a = (1, 0)
    while k:
        if k & 1:
            a = mul(a, u, D, M)
        k //= 2
        u = mul(u, u, D, M)
    return a


################################################################
def rank(u: Pair, D: int, p: int) -> int:
    """Return the least power with vanishing second coordinate modulo p."""
    a = (1, 0)
    for i in range(1, p + 2):
        a = mul(a, u, D, p)
        if a[1] == 0:
            return i
    raise ArithmeticError("rank bound failed")


################################################################
def modular_fundamental(D: int, modulus: int) -> Pair:
    """Method B: one complete CF period modulo modulus, then square if odd."""
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    x0, x1, y0, y1 = 0, 1, 1, 0
    length = 0
    while True:
        x0, x1 = x1, (a * x1 + x0) % modulus
        y0, y1 = y1, (a * y1 + y0) % modulus
        length += 1
        m = d * a - m
        numerator = D - m * m
        assert numerator % d == 0
        d = numerator // d
        a = (a0 + m) // d
        if a == 2 * a0:
            assert d == 1
            assert m == a0
            break
    assert (x1 * x1 - D * y1 * y1 - (-1 if length % 2 else 1)) % modulus == 0
    return mul((x1, y1), (x1, y1), D, modulus) if length % 2 else (x1, y1)


################################################################
def strip_order(u: Pair, D: int, modulus: int, multiple: int) -> int:
    """Method B: verify a scalar return, then strip all prime factors."""
    assert power(u, multiple, D, modulus)[1] == 0
    trial, remaining = 2, multiple
    factors = []
    while trial * trial <= remaining:
        if remaining % trial == 0:
            factors.append(trial)
            while remaining % trial == 0:
                remaining //= trial
        trial += 1
    if remaining > 1:
        factors.append(remaining)
    for p in factors:
        while multiple % p == 0 and power(u, multiple // p, D, modulus)[1] == 0:
            multiple //= p
    assert power(u, multiple, D, modulus)[1] == 0
    assert all(
        power(u, multiple // p, D, modulus)[1] != 0
        for p in factors
        if multiple % p == 0
    )
    return multiple


################################################################
def squareclass(a: int, support: list[int]) -> int:
    """Extract the squarefree representative on the given support."""
    C = 1
    for p in support:
        v = val(a, p)
        a //= p**v
        if v % 2:
            C *= p
    assert isqrt(a) ** 2 == a
    return C


################################################################
def rank_basis(n: int, D: int, Q: list[int]) -> tuple[list[int], list[int]]:
    """Select external primes giving independent quadratic character rows."""
    S = [p for p in primes(n) if (2 * D) % p == 0]
    basis: dict[int, int] = {}
    chosen = []
    for q in Q:
        if q <= n or leg(-D, q) != 1:
            continue
        row = sum((leg(p, q) == -1) << i for i, p in enumerate(S))
        while row:
            j = row.bit_length() - 1
            if j in basis:
                row ^= basis[j]
            else:
                basis[j] = row
                chosen.append(q)
                break
        if len(chosen) == len(S):
            break
    assert len(chosen) == len(S)
    return S, chosen


################################################################
@lru_cache(None)
def class_count(D: int, f: int) -> Pair:
    """Count narrow classes from all reduced forms; no unit/regulator input."""
    M = D * f * f
    root = isqrt(M)
    succ = {}
    for b in range(1, root + 1):
        c = M - b * b
        for d in range(1, isqrt(c) + 1):
            if c % d:
                continue
            for a in {d, c // d}:
                if (a + b) ** 2 <= M or (a > b and (a - b) ** 2 >= M):
                    continue
                if gcd(a, 2 * b, c // a) != 1:
                    continue
                z = a * ((b + root) // a) - b
                assert (M - z * z) % a == 0
                succ[a, b] = ((M - z * z) // a, z)
    assert succ
    assert set(succ) == set(succ.values())
    unseen, H = set(succ), 0
    while unseen:
        x = next(iter(unseen))
        state, k = x, 0
        while state in unseen:
            unseen.remove(state)
            state = succ[state]
            k += 1
        assert state == x
        H += 2 if k % 2 == 0 else 1
    return H, len(succ)


################################################################
def run() -> ConductorReport:
    """Compare two rank methods and verify selected class numbers."""
    Q = primes(1000)
    rows, class_records = [], {}
    counts = {
        "external_profiles": 0,
        "informative": 0,
        "uninformative": 0,
        "base_plus": 0,
        "base_minus": 0,
        "target_plus": 0,
        "target_minus": 0,
    }
    for n in range(4, 56):
        F = factorial(n)
        N = F // 4
        P = primes(n)
        E = {p: val(F, p) for p in P}
        D = prod(p for p in P if E[p] % 2)
        s = isqrt(F // D)
        assert D * s * s == F
        u = fundamental(D)
        modulus = 4 * s * F * prod(q for q in Q if q > n)
        v = modular_fundamental(D, modulus)
        assert tuple(a % modulus for a in u) == v
        h = h2 = 1
        for p, w in ((p, E[p] // 2) for p in P if E[p] >= 2):
            r = rank(u, D, p)
            t = r
            while power(u, t, D, p**w)[1]:
                t *= p
            h = lcm(h, t)
            h2 = lcm(h2, strip_order(v, D, p**w, p**w * (p * p - 1)))
        assert h == h2
        X, Y = power(u, h, D, 4 * s * F)
        assert Y % s == 0
        compatible = gcd(Y // s, F) == 1
        C = prod(
            p for p in P if D % p == 0 and (X % 4 == 3 if p == 2 else X % p == p - 1)
        )
        S, basis = rank_basis(n, D, Q)
        C0 = squareclass(2 * (u[0] + 1), S)
        assert (C0 if h % 2 else 1) == C
        candidates = [1]
        for p in S:
            candidates += [p * a for a in candidates]
        witness = None
        for q in Q:
            if q <= n:
                continue
            chi = leg(D, q)
            r = rank(u, D, q)
            M = (q - chi) // 2
            assert M % r == 0
            assert r == strip_order(v, D, q, M)
            R = (q - chi) // r
            Rt = R * gcd(r, h)
            A, B = power(u, h, D, q)
            assert (B == 0) == (Rt == q - chi)
            if B == 0 and witness is None:
                witness = q
            counts["external_profiles"] += 1
            if (q - chi) % 4 == 0:
                counts["informative"] += 1
                assert (R % 4 == 0) == (leg(C0, q) == 1)
                assert (Rt % 4 == 0) == (leg(C, q) == 1)
                if u[1] % q == 0:
                    counts["base_plus" if u[0] % q == 1 else "base_minus"] += 1
                if B == 0:
                    counts["target_plus" if A == 1 else "target_minus"] += 1
            else:
                counts["uninformative"] += 1
                assert R % 4 == Rt % 4 == 2
            if q in basis:
                candidates = [a for a in candidates if (leg(a, q) == 1) == (R % 4 == 0)]
            if n <= 16 and (q in basis or q == witness):
                H0, z0 = class_count(D, 1)
                Hq, zq = class_count(D, q)
                assert Hq * r == H0 * (q - chi)
                class_records[f"{D}:1"] = [H0, z0]
                class_records[f"{D}:{q}"] = [Hq, zq]
        assert candidates == [C0]
        Uo = prod(p ** val(N, p) for p in P if D % p == 0 and C % p != 0)
        Vo = prod(p ** val(N, p) for p in P if C % p == 0)
        bad = Uo * (Uo + 1) > N or Vo * (Vo - 1) > N
        rows.append(
            {
                "n": n,
                "D": D,
                "h": h,
                "base_class": C0,
                "target_class": C,
                "compatible": compatible,
                "basis": basis,
                "external_witness": witness,
                "odd_block_overflow": bad,
            }
        )
    return {
        "range": [4, 55],
        "prime_cap": 1000,
        "counts": counts,
        "rows": rows,
        "class_counts": class_records,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(result["counts"])
    print("unique independently enumerated orders:", len(result["class_counts"]))
