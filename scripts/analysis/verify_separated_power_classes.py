#!/usr/bin/env python3
"""Finite exact tests of the separated Runge argument (standard library)."""

# --- Imports --- #
import json
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd, isqrt, prod

# --- Helpers --- #


################################################################
def series(alpha: Q, A: int, k: int) -> list[Q]:
    """Expand (1 + z/A) raised to the power alpha through degree k."""
    out = [Q(1)]
    for j in range(1, k + 1):
        out.append(out[-1] * (alpha - j + 1) / (A * j))
    return out


################################################################
def convolution(A: tuple[int, ...], e: tuple[int, ...], r: int, k: int) -> list[Q]:
    """Convolve truncated binomial series to expand their product."""
    out = [Q(1)] + [Q(0)] * k
    for a, h in zip(A, e, strict=True):
        c = series(Q(h, r), a, k)
        out = [
            sum((out[i] * c[j - i] for i in range(j + 1)), Q(0)) for j in range(k + 1)
        ]
    return out


################################################################
def differential(A: tuple[int, ...], e: tuple[int, ...], r: int, k: int) -> list[Q]:
    """Reconstruct the coefficients from the logarithmic derivative."""
    logd = [
        sum(Q(h * (-1) ** j, r * a ** (j + 1)) for a, h in zip(A, e, strict=True))
        for j in range(k)
    ]
    out = [Q(1)]
    for j in range(1, k + 1):
        out.append(sum((logd[h] * out[j - 1 - h] for h in range(j)), Q(0)) / j)
    return out


################################################################
def root(n: int, r: int) -> int:
    """Find the largest integer whose rth power is at most n."""
    if r == 2:
        return isqrt(n)
    lo, hi = 0, 1 << ((n.bit_length() + r - 1) // r)
    while lo + 1 < hi:
        m = (lo + hi) // 2
        if m**r <= n:
            lo = m
        else:
            hi = m
    return hi if hi**r <= n else lo


################################################################
def check_coefficients() -> dict[str, object]:
    """Check coefficient bounds and exact bracketing powers."""
    results = {}
    identities = 0
    endpoint = 0
    cancelled = 0
    for r in (2, 3, 4, 5, 6):
        counts = [0, 0, 0]
        for t in (2, 3, 4):
            # Geometric chains, rth-power chains, and genuine factorial ratios.
            ladders = [
                tuple(q**j for j in range(t))
                for q in (8 * r + 1, 8 * r + 2, (8 * r + 1) ** r)
            ]
            for N in (8 * r, 8 * r + 3, 64):
                ladders.append(tuple(prod(range(N + 1, N + j + 1)) for j in range(t)))
                ladders.append(
                    tuple(prod(range(N + 1, N + 2 * j + 1)) for j in range(t))
                )
            for A in sorted(set(ladders)):
                L = A[-1]
                assert all(L % a == 0 for a in A)
                assert A[0] == 1
                assert all(A[i + 1] >= (8 * r + 1) * A[i] for i in range(t - 1))
                for e in product(range(1, r), repeat=t):
                    k = sum(e)
                    if k % r:
                        continue
                    s = k // r
                    J = s + 5
                    b = convolution(A, e, r, J)
                    c = series(Q(e[0], r), 1, J)
                    assert b == differential(A, e, r, J)
                    for j in range(1, J + 1):
                        assert abs(b[j] - c[j]) < abs(c[j]) / 3
                        assert (-1) ** (j - 1) * b[j] > 0
                        assert ((r * r * L) ** j * b[j]).denominator == 1
                        if j >= 2:
                            assert abs(b[j]) < 2 * abs(b[j - 1])
                            assert abs(b[j]) < Q(1, 6)
                    counts[0] += 1
                    identities += J + 1
                    lead = prod(a**h for a, h in zip(A, e, strict=True))
                    a = root(lead, r)
                    if a**r != lead:
                        continue
                    D = (r * r * L) ** s
                    assert D % a == 0
                    assert L**s % a == 0
                    F = max(3, (D + 5) // 6)
                    q = a * sum(b[j] * F ** (s - j) for j in range(s + 1))
                    assert (D * q / a).denominator == 1
                    P = prod((1 + F * v) ** h for v, h in zip(A, e, strict=True))
                    step = Q(a, D)
                    # Exact comparisons against rational bracketing powers.
                    assert q - step > 0
                    if s % 2 == 0:
                        assert q**r < P < (q + step) ** r
                    else:
                        assert (q - step) ** r < P < q**r
                    assert root(P, r) ** r != P
                    counts[1] += 1
                    endpoint += 1
                    if a > 1:
                        counts[2] += 1
                        cancelled += 1
        results[str(r)] = {
            "coefficient_cases": counts[0],
            "endpoint_cases": counts[1],
            "nontrivial_cancellations": counts[2],
        }
    # Distinct integer divisors, even a square leading product, do not
    # force the first omitted coefficient to be nonzero. The reciprocal
    # roots 8,6,3,1 over 24 split into two equal-sum pairs.
    A = (3, 4, 8, 24)
    assert prod(A) == 48**2
    assert all(24 % a == 0 for a in A)
    b = convolution(A, (1, 1, 1, 1), 2, 4)
    assert b[3] == 0
    assert b[4] != 0
    return {
        "by_r": results,
        "coefficient_identities": identities,
        "endpoint_cases": endpoint,
        "nontrivial_cancellations": cancelled,
        "zero_first_omitted_control": [str(b[3]), str(b[4])],
    }


################################################################
def rank_bits(rows: list[int]) -> int:
    """Compute binary rank by eliminating bit masks."""
    piv = {}
    for a in rows:
        while a:
            h = a.bit_length() - 1
            if h not in piv:
                piv[h] = a
                break
            a ^= piv[h]
    return len(piv)


################################################################
def rank_sets(rows: list[set[int]]) -> int:
    """Compute binary rank by symmetric differences of prime sets."""
    piv = {}
    for row in rows:
        a = set(row)
        while a:
            h = max(a)
            if h not in piv:
                piv[h] = a
                break
            a ^= piv[h]
    return len(piv)


################################################################
def factor_parity(n: int) -> set[int]:
    """Extract the prime factors occurring to odd powers."""
    out: set[int] = set()
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out ^= {p}
        p += 1
    if n > 1:
        out.add(n)
    return out


################################################################
def window(N: int, H: int) -> dict[str, int]:
    """Cross-check the increment rank and compare cutoff conditions."""
    L = prod(range(N + 1, N + H + 1))
    F = factorial(N)
    assert 6 * F >= (4 * L) ** ((H + 1) // 2)
    old = F > 4 * (16 * L) ** (H + 1)
    rows = [factor_parity(v) for v in range(N + 1, N + H + 1)]
    labels = {p: i for i, p in enumerate(sorted(set().union(*rows)))}
    r = rank_sets(rows)
    assert r == rank_bits([sum(1 << labels[p] for p in row) for row in rows])
    return {
        "N": N,
        "H": H,
        "increment_rank": r,
        "shifted_rank_lower_bound": H - r,
        "old_condition": old,
    }


################################################################
def check_family() -> dict[str, object]:
    """Test family endpoints and the rational logarithm bounds."""
    new = 0
    old = 0
    for D in (1, 2, 3, 5, 10, 37):
        for a in range(7, 21):
            u = D * a * a
            v = D * (a + 1) ** 2
            L = prod(range(u, v + 1))
            F = factorial(u - 1)
            assert 6 * F >= (4 * L) ** 2
            assert (D * a * (a + 1)) ** 2 == u * v
            new += 1
        for a in range(32, 41):
            u = D * a * a
            v = D * (a + 1) ** 2
            L = prod(range(u, v + 1))
            F = factorial(u - 1)
            assert F > 4 * (16 * L) ** 4
            old += 1
    # Rational logarithm anchors used in the proof for all a>=7.
    assert 5 * Q(56, 81) + Q(17, 49) > Q(15, 4)
    assert Q(19, 49) * Q(15, 4) - 1 - Q(450, 2401) > 0
    assert 16 * Q(15, 4) - 49 - Q(480, 49) == Q(59, 49)
    controls = []
    for D in (1, 2, 3):
        u = 36 * D
        v = 49 * D
        controls.append(6 * factorial(u - 1) >= (4 * prod(range(u, v + 1))) ** 2)
    assert controls == [False, False, True]
    return {
        "new_family_cases": new,
        "prior_family_cases": old,
        "a6_cutoff_D1_D2_D3": controls,
    }


################################################################
def check_barrier() -> dict[str, object]:
    """Test rank dependencies and construct coprime control values."""
    v = [1, 1, 3, 5, 7, 9]
    t = len(v)
    allowed = 0
    rejected = 0
    minimum = t
    for mask in range(1 << t):
        S = [i for i in range(t) if mask >> i & 1]
        independent = rank_bits([v[i] for i in S]) == len(S)
        w = [0 if i in S else 1 << i for i in range(t)]
        actual = rank_bits([v[i] | (w[i] << 4) for i in range(t)]) == t
        assert actual == independent
        if independent:
            allowed += 1
            minimum = min(minimum, rank_bits(w))
        else:
            rejected += 1
    assert minimum == t - rank_bits(v)
    # Explicit congruent, pairwise-coprime synthetic numbers; no factoring.
    T = 60
    values = []
    P = 1
    for r in (2, 3, 5):
        v0 = (T * P + 1) ** r
        assert root(v0, r) ** r == v0
        assert v0 % T == 1
        assert gcd(v0, P) == 1
        P *= v0
        x = T * P
        v1 = x**r + 1
        assert x**r < v1 < (x + 1) ** r
        assert v1 % T == 1
        assert gcd(v1, P) == 1
        P *= v1
        values.append([r, v0.bit_length(), v1.bit_length()])
    return {
        "subset_cases": 1 << t,
        "allowed_square_sets": allowed,
        "rejected_square_sets": rejected,
        "minimum_shifted_rank": minimum,
        "synthetic_value_bit_lengths": values,
    }


if __name__ == "__main__":
    print(
        json.dumps(
            {
                "schema": "D3-separated-power-classes-v1",
                "coefficients": check_coefficients(),
                "windows": [
                    window(N, H)
                    for N, H in ((100, 12), (1000, 40), (10000, 130), (100000, 420))
                ],
                "family": check_family(),
                "barrier": check_barrier(),
                "scope": (
                    "Finite exact tests only; general proof and sharpness "
                    "argument are written."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )
