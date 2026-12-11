#!/usr/bin/env python3
"""Exact diagnostics for capped unitary factorial splits; not a new Brown search."""

# --- Imports --- #
import json
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, prod

# --- Types --- #

type Pair = tuple[int, int]
type Residues = list[tuple[int, int, int]]
type Candidate = tuple[str, Pair | None]

# --- Helpers --- #


################################################################
def require(ok: object, msg: object) -> None:
    """Stop at the first failed arithmetic check."""
    if not ok:
        raise ArithmeticError(msg)


################################################################
def cap(n: int, delta: int) -> int:
    """Compute the parity-dependent exponent cutoff."""
    # floor((6/5)*sqrt(n)) or floor((3/5)*sqrt(n))
    return isqrt((6 if delta == 0 else 3) ** 2 * n) // 5


################################################################
def sieve(limit: int) -> list[int]:
    """Sieve all primes through the inclusive bound."""
    s = bytearray(b"\x01") * (limit + 1)
    s[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if s[p]:
            s[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if s[p]]


################################################################
def legendre(n: int, p: int) -> int:
    """Compute the exponent of p in n!."""
    v = 0
    while n:
        n //= p
        v += n
    return v


################################################################
def trial_factor(n: int) -> dict[int, int]:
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
def centered(x: int, m: int) -> int:
    """Return the centered residue, keeping a positive midpoint."""
    r = x % m
    return r - m if 2 * r > m else r


################################################################
def profile_a(n: int, delta: int, ps: list[int]) -> tuple[int, int, int, int, Residues]:
    """Build the capacity profile from Legendre valuations."""
    k = cap(n, delta)
    blocks = {p: p ** (legendre(n, p) - (2 if p == 2 else 0)) for p in ps if p <= n}
    eligible = {
        p: b
        for p, b in blocks.items()
        if (p == 2 and delta == 1) or (p != 2 and legendre(n, p) <= k)
    }
    A = prod(b for p, b in blocks.items() if p not in eligible)
    E = prod(eligible.values())
    N = A * E
    Z = isqrt(2 * E // A)
    residues: Residues = [
        (p, blocks[p], centered(E, blocks[p]))
        for p in (3, 5)
        if p in blocks and p not in eligible
    ]
    return N, A, E, Z, residues


################################################################
def profile_b(
    n: int, delta: int, exponents: dict[int, int], N: int
) -> tuple[int, int, Residues, list[Pair]]:
    """Reconstruct the profile from accumulated prime exponents."""
    k = cap(n, delta)
    # Incrementally trial-factor integers, not Legendre or the sieve.
    eligible = [
        (p, e)
        for p, e in exponents.items()
        if (p == 2 and delta == 1) or (p != 2 and e <= k)
    ]
    forced = [(p, e) for p, e in exponents.items() if (p, e) not in eligible]
    A = prod(p**e for p, e in forced)
    Z = isqrt(2 * N) // A
    residues = []
    for p in (3, 5):
        if (p, exponents.get(p, 0)) not in forced:
            continue
        G = p ** exponents[p]
        v = 1
        for q, e in eligible:
            v = v * pow(q, e, G) % G
        # G is odd; use a different centered representative formula.
        r = (v + G // 2) % G - G // 2
        residues.append((p, G, r))
    return A, Z, residues, eligible


################################################################
def candidate_a(
    N: int, A: int, E: int, Z: int, residues: Residues, H: int
) -> Candidate:
    """Recover the omitted cofactor by a gcd and check the gap."""
    if 2 * H * H > N:
        return ("height-domain", None)
    if Z == 0:
        return ("capacity", None)
    rs = [r for p, G, r in residues if G > 2 * H * Z]
    if not rs:
        return ("uncovered", None)
    if len(set(rs)) > 1:
        return ("disagreement", None)
    r = rs[0]
    if not 0 < abs(r) <= H * Z:
        return ("residue-size", None)
    z = gcd(abs(r), N)
    if not 0 < z <= Z or z % 2 == 0 or E % z or gcd(z, E // z) != 1:
        return ("cofactor", None)
    g = r // z
    if gcd(abs(g), N) != 1:
        return ("cofactor", None)
    if not 0 < abs(g) <= H:
        return ("gap-budget", None)
    if A * z * z + r != E:
        return ("identity", None)
    return ("accepted", (z, g))


################################################################
def candidate_b(
    N: int, A: int, Z: int, residues: Residues, eligible: list[Pair], H: int
) -> Candidate:
    """Recover the cofactor by trial division and verify the split."""
    if N < 2 * H**2:
        return ("height-domain", None)
    if A * A > 2 * N:
        return ("capacity", None)
    covered = [(G, r) for p, G, r in residues if 2 * H * Z < G]
    if len(covered) == 0:
        return ("uncovered", None)
    if len(covered) == 2 and covered[0][1] != covered[1][1]:
        return ("disagreement", None)
    r = covered[0][1]
    if r == 0 or r * r > (H * Z) ** 2:
        return ("residue-size", None)
    # Independently extract the entire n-smooth part of |r|.  Any forced
    # prime divisor or partial eligible block contradicts the required gcd.
    t = abs(r)
    z = 1
    for p, e in eligible:
        power = 1
        while t % p == 0:
            t //= p
            power *= p
        z *= power
        if power not in (1, p**e):
            return ("cofactor", None)
    # Forced factors cannot divide r=E-Az^2; centered residues need not
    # actually be such an r, so check the missing forced part explicitly.
    if gcd(t, A) != 1 or z % 2 == 0 or z > Z:
        return ("cofactor", None)
    g = t if r > 0 else -t
    if abs(g) > H:
        return ("gap-budget", None)
    v = A * z
    if v * (v + g) != N or v + g <= 0:
        return ("identity", None)
    return ("accepted", (z, g))


################################################################
def brute(
    N: int, A: int, E: int, delta: int, H: int, blocks: dict[int, int]
) -> list[Pair]:
    """Enumerate all eligible block selections within the gap bound."""
    # Independent exhaustive enumeration of selected eligible blocks.
    allowed = [b for p, b in blocks.items() if E % b == 0 and p != 2]
    us = [blocks[2] if delta else 1]
    for b in allowed:
        us += [u * b for u in us]
    out = []
    for u in us:
        v = N // u
        if 0 < abs(u - v) <= H:
            out.append((E // u, u - v))
    return out


################################################################
def log_interval(x: Q) -> tuple[Q, Q]:
    """Bound the logarithm by a rational series after binary reduction."""

    # Exact rational atanh series after binary reduction.  No floats.
    ################################################################
    def small(t: Q) -> tuple[Q, Q]:
        """Apply the atanh series and bound the omitted tail."""
        z = (t - 1) / (t + 1)
        q = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(24)), Q(0))
        return q, q + 2 * z**49 / (49 * (1 - z * z))

    r = 0
    while x > 2:
        x /= 2
        r += 1
    lo, hi = small(x)
    l2, h2 = small(Q(2))
    return lo + r * l2, hi + r * h2


################################################################
def scalar_checks() -> dict[str, str]:
    """Check the rational margins used in the gap estimates."""
    L2, U2 = log_interval(Q(2))
    L3, U3 = log_interval(Q(3))
    L5, U5 = log_interval(Q(5))
    L10, U10 = log_interval(Q(10))
    _, U12 = log_interval(Q(6, 5))
    require(Q(69, 100) < L2 and Q(693148, 10**6) > U2, "log 2")
    require(Q(1098612, 10**6) < L3 and U3 < 2, "log 3")
    require(Q(1609437, 10**6) < L5 and U5 < 2, "log 5")
    require(Q(2303, 1000) > U10 and L2 + 9 * L10 > 21 and U2 + 9 * U10 < 22, "log n0")
    require(Q(182322, 10**6) > U12, "log 6/5")
    require(44000**2 < 2 * 10**9, "sqrt endpoint")
    require(Q(44000) / (Q(6, 5) + Q(1, 44000)) > 34000, "prime sum domain")
    upper = (
        Q(182322, 10**6)
        + Q(782, 10000)
        + Q(693148, 5 * 10**6)
        + Q(1, 600)
        + Q(5, 3 * 44000)
        + Q(15, 2 * 10**9)
    )
    lower = Q(1609437, 4 * 10**6) - Q(24, 2 * 10**9)
    require(upper < Q(401, 1000) and lower > Q(4023, 10000), "explicit margin")
    require(Q(1098612, 2 * 10**6) - Q(24, 2 * 10**9) > lower, "3-block margin")
    # Extra exact margins for the explicit 17/10 pair separation.
    z_upper = upper - Q(693148, 5 * 10**6)
    require(z_upper < Q(263, 1000), "omitted cofactor mass")
    require(Q(1) / (Q(6, 5) + Q(1, 44000)) > Q(4, 5), "lower band")
    require(
        Q(131, 100) ** 2 > Q(17, 10) and Q(5, 3) * Q(131, 100) + Q(1, 44000) < Q(11, 5),
        "upper band",
    )
    require(Q(11, 4) + Q(7, 4 * 35199) < Q(2751, 1000), "band ratio")
    _, Uband = log_interval(Q(2751, 1000))
    require(Uband < Q(1013, 1000), "band log")
    band_upper = Q(102, 100) * (1 + Q(1013, 1000) + Q(1, 35199)) - Q(98, 100)
    require(band_upper < Q(108, 100), "band mass")
    switch_upper = Q(108, 100) + Q(694, 1000) + Q(263, 1000) * Q(27, 10)
    require(switch_upper < Q(2485, 1000), "switch mass")
    _, U17 = log_interval(Q(17, 10))
    require(Q(531, 1000) > U17, "log 17/10")
    pair_margin = (
        Q(3, 20) * 21
        - 1
        - Q(2485, 1000)
        - Q(17, 20) * (Q(531, 1000) - 1)
        - Q(16, 2 * 10**9)
    )
    require(pair_margin > 0, "pair margin")
    return {
        "upper": str(upper),
        "lower": str(lower),
        "positive_margin": str(lower - upper),
        "z_upper": str(z_upper),
        "band_upper": str(band_upper),
        "switch_upper": str(switch_upper),
        "pair_margin": str(pair_margin),
    }


################################################################
def run(limit: int = 2000) -> dict[str, object]:
    """Compare both candidate tests and audit small cases exhaustively."""
    ps = sieve(limit)
    counts: dict[str, Counter[str]] = {
        f"{d}:{h}": Counter() for d in (0, 1) for h in ("unit", "wide")
    }
    cover: dict[str, Counter[str]] = {key: Counter() for key in counts}
    digest = sha256()
    exps = {2: -2}
    N = 1
    brute_cases = 0
    accepted = []
    sign_controls = []
    uncovered: dict[str, list[int]] = {key: [] for key in counts}
    brute_hits = []
    true_dual_coverage = dict.fromkeys(counts, 0)
    for n in range(2, limit + 1):
        N *= n
        for p, e in trial_factor(n).items():
            exps[p] = exps.get(p, 0) + e
        if n < 4:
            continue
        NN = N // 4
        for delta in (0, 1):
            M, A, E, Z, res = profile_a(n, delta, ps)
            B, Zb, resb, eligible = profile_b(n, delta, exps, NN)
            require((M, A, Z, res) == (NN, B, Zb, resb), ("profile mismatch", n, delta))
            for name, H in [("unit", 1), ("wide", 1 << (n // 5))]:
                key = f"{delta}:{name}"
                a = candidate_a(M, A, E, Z, res, H)
                b = candidate_b(NN, B, Zb, resb, eligible, H)
                require(a == b, ("method disagreement", n, delta, H, a, b))
                counts[key][a[0]] += 1
                sufficient = [(p, G, r) for p, G, r in res if G > 2 * H * Z]
                cover[key][str(len(sufficient))] += 1
                if a[0] == "uncovered":
                    uncovered[key].append(n)
                if Z and len(sufficient) == 2 and 2 * H * H <= M:
                    true_dual_coverage[key] += 1
                if Z and len(sufficient) == 2:
                    r1, r2 = [r for p, G, r in sufficient]
                    if r1 == -r2 and r1 != 0:
                        sign_controls.append((n, delta, name, r1, r2))
                if a[0] == "accepted":
                    accepted.append((n, delta, name, a[1]))
                if n <= 53:
                    blocks = {p: p**e for p, e in exps.items()}
                    exact = brute(M, A, E, delta, H, blocks)
                    if exact:
                        brute_hits.append((n, delta, name, a[0], exact))
                    if a[0] == "accepted":
                        require(exact == [a[1]], ("brute survivor", n, delta, name))
                    elif a[0] not in ("uncovered", "height-domain"):
                        require(not exact, ("brute false rejection", n, delta, name))
                    brute_cases += 1
                digest.update(repr((n, delta, name, Z, res, a)).encode() + b"\n")
    # Exact agreement identity, all orientations of the three known solutions.
    from itertools import combinations, product

    roots = [(4, 2, 3), (5, 5, 6), (7, 35, 36)]
    matched_cases = 0
    for (_n, first, second), (_m, c, d) in combinations(roots, 2):
        N = first * second
        blocks = {p: p**e for p, e in trial_factor(N).items()}
        for (u, v), (s, t) in product(
            ((first, second), (second, first)), ((c, d), (d, c))
        ):
            matched = prod(B for B in blocks.values() if (u % B == 0) == (s % B == 0))
            require(matched == gcd(u, s) * gcd(v, t), "agreement product")
            difference = u - (u - v) * (s - t) * s
            require(difference != 0 and difference % matched == 0, "signed agreement")
            matched_cases += 1
    # Generic (not factorial) controls; both moduli dominate 2HZ.
    controls = []
    for A, E, H, expected in [
        (143, 155, 1, "disagreement"),
        (143, 287, 1, "identity"),
        (143, 1284, 1, "accepted"),
        (143, 1290, 1, "accepted"),
        (143, 574, 1, "cofactor"),
        (121 * 169, 121 * 169 * 9 + 21, 7, "accepted"),
    ]:
        N = A * E
        Z = isqrt(2 * E // A)
        moduli = (11, 13) if A == 143 else (121, 169)
        res = [(p, G, centered(E, G)) for p, G in zip((11, 13), moduli, strict=False)]
        require(all(G > 2 * H * Z for p, G, r in res), "control coverage")
        a = candidate_a(N, A, E, Z, res, H)
        b = candidate_b(N, A, Z, res, list(trial_factor(E).items()), H)
        require(a == b and a[0] == expected, ("control", A, E, a, b))
        controls.append([A, E, H, Z, res, a])
    return {
        "limit": limit,
        "scalar": scalar_checks(),
        "outcomes": counts,
        "moduli_count": cover,
        "true_dual_coverage": true_dual_coverage,
        "uncovered": uncovered,
        "brute_cases": brute_cases,
        "brute_hits": brute_hits,
        "matched_cases": matched_cases,
        "accepted": accepted,
        "opposite_signed_equal_fold": sign_controls,
        "generic_controls": controls,
        "sha256": digest.hexdigest(),
    }


if __name__ == "__main__":
    import sys

    print(
        json.dumps(
            run(int(sys.argv[1]) if len(sys.argv) > 1 else 2000),
            indent=2,
            sort_keys=True,
        )
    )
