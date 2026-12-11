"""Exact finite diagnostics for final projective packing; not an asymptotic proof."""

# --- Imports --- #
import json
import random
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, prod

# --- Helpers --- #


################################################################
def require(ok: bool) -> None:
    """Raise if a diagnostic inequality fails, even under optimization."""
    if not ok:
        raise ArithmeticError("diagnostic inequality failed")


################################################################
def v(x: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    require(x != 0)
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


################################################################
def bin_id(h: int, e: int, d: int, B: int) -> int:
    """Return the depth bin, saturating at the last bin."""
    return min(B - 1, (B * d * h) // e)


################################################################
def bounds(
    rows: list[tuple[int, int]], mult: list[int], e: int, c: Q, B: int
) -> tuple[Q, Q, Q | None]:
    """Compare pair and layer sums and check both applicable bounds."""
    # rows: (label, common-divisor valuation); c may be rational.
    d, K = sum(mult), len(rows)
    hsum = sum(h for _, h in rows)
    w = [max(Q(0), e - c - d * h) for _, h in rows]
    local = 2 * (K - 1) * hsum
    pair_depth = sum(
        2 * min(w[i], w[j]) / mult[r]
        for i, (r, _) in enumerate(rows)
        for j in range(i + 1, K)
        if r == rows[j][0]
    )
    # Independent evaluation of the same layer sum, using breakpoints.
    layer = Q(0)
    last = Q(0)
    for u in sorted(set(w)):
        counts = [0] * len(mult)
        for (r, _), depth in zip(rows, w, strict=False):
            if depth >= u:
                counts[r] += 1
        layer += (u - last) * sum(
            Q(k * (k - 1), m) for k, m in zip(counts, mult, strict=False)
        )
        last = u
    require(pair_depth == layer)
    generic = Q(e * K * K, d) - e * K - Q(2, d) * c * K * K - 2 * hsum
    require(local + layer >= generic)
    aligned = None
    if K and len({(r, bin_id(h, e, d, B)) for r, h in rows}) == 1:
        a = min(Q(1, max(mult)), Q(2, d)) - Q(1, d * B)
        # Every pair itself must satisfy the aligned lower bound.
        for i, j in combinations(range(K), 2):
            r, h = rows[i]
            _, k = rows[j]
            require(h + k + min(w[i], w[j]) / mult[r] >= a * e - c)
        aligned = (a * e - c) * K * (K - 1)
        require(local + layer >= aligned)
    return local + layer, generic, aligned


################################################################
def square_local(A: int, p: int, e: int) -> bool:
    """Test square membership modulo a prime power via the unit part."""
    q = p**e
    if A % q == 0:
        return True
    k = v(A, p)
    if k % 2:
        return False
    unit: int = A // p**k
    if p == 2:
        modulus: int = 2 ** min(3, e - k)
        return unit % modulus == 1
    return pow(unit % p, (p - 1) // 2, p) == 1


################################################################
# Reuse one set of thresholded directions for both generic and aligned tests.
def run() -> dict[str, object]:
    """Check projective bounds on synthetic rows and split forms."""
    rng = random.Random(20261211)
    synthetic = aligned_synthetic = 0
    # Fractional losses imitate ramification, without claiming to test a number field.
    for _ in range(5000):
        mult = [rng.randint(1, 5) for _ in range(rng.randint(2, 5))]
        e = rng.randint(1, 100)
        c = Q(rng.randint(0, 40), rng.randint(1, 6))
        B = rng.randint(2, 16)
        K = rng.randint(1, 20)
        rows = [(rng.randrange(len(mult)), rng.randint(0, 2 * e)) for _ in range(K)]
        bounds(rows, mult, e, c, B)
        synthetic += 1
        groups = defaultdict(list)
        for r, h in rows:
            groups[r, bin_id(h, e, sum(mult), B)].append((r, h))
        for group in groups.values():
            require(bounds(group, mult, e, c, B)[2] is not None)
            aligned_synthetic += 1
    forms = [
        (1, [(1, -1, 1), (1, 1, 1)]),
        (6, [(2, -1, 2), (3, 1, 1)]),
        (-10, [(2, 3, 1), (3, 2, 2), (5, -1, 1)]),
        (1, [(1, 0, 3), (2, 1, 1)]),
    ]
    actual_pairs = actual_generic = actual_aligned = 0
    for content, fs in forms:
        mult = [m for _, _, m in fs]
        d = sum(mult)
        pts = [
            (x, t, content * prod((a * x + b * t) ** m for a, b, m in fs))
            for x in range(-10, 11)
            for t in range(1, 11)
        ]
        pts = [row for row in pts if row[2]]
        for p in (2, 3, 5, 7, 11):
            c = Q(
                v(content, p)
                + d
                * max(
                    v(a * f - b * g, p) for (a, b, _), (g, f, _) in combinations(fs, 2)
                )
            )
            for e in range(1, 7):
                # Keep one row per direction, including nonprimitive rows.
                unique = {}
                for x, t, z in pts:
                    if v(z, p) >= e:
                        unique[Q(x, t)] = (x, t, z)
                data = []
                for x, t, _ in unique.values():
                    g = gcd(x, t)
                    h = v(g, p)
                    levels = [v(a * (x // g) + b * (t // g), p) for a, b, _ in fs]
                    r = max(range(len(fs)), key=levels.__getitem__)
                    data.append((x, t, r, h))
                if not data:
                    continue
                for B in (3, 7):
                    rows = [(r, h) for _, _, r, h in data]
                    low, _, _ = bounds(rows, mult, e, c, B)
                    observed = 0
                    for (x, t, r, h), (y, u, s, k) in combinations(data, 2):
                        det = x * u - y * t
                        require(det != 0)
                        depth = v(det, p)
                        pair_low = Q(h + k)
                        if r == s:
                            pair_low += (
                                min(max(Q(0), e - c - d * h), max(Q(0), e - c - d * k))
                                / mult[r]
                            )
                        require(depth >= pair_low)
                        observed += 2 * depth
                        actual_pairs += 1
                    require(observed >= low)
                    actual_generic += 1
                    point_groups = defaultdict(list)
                    for x, t, r, h in data:
                        point_groups[r, bin_id(h, e, d, B)].append((x, t, r, h))
                    for point_group in point_groups.values():
                        observed = sum(
                            2 * v(x * u - y * t, p)
                            for (x, t, _, _), (y, u, _, _) in combinations(
                                point_group, 2
                            )
                        )
                        _, _, aligned = bounds(
                            [(r, h) for _, _, r, h in point_group], mult, e, c, B
                        )
                        require(aligned is not None and observed >= aligned)
                        actual_aligned += 1
    local_residue_cases = masked_witness_cases = 0
    for p in (2, 3, 5, 7, 11):
        e = 1
        while p**e <= 4096:
            q = p**e
            residues = {x * x % q for x in range(q)}
            for A in range(q):
                require(square_local(A, p, e) == (A in residues))
                local_residue_cases += 1
            for d in range(-40, 41):
                if not d or gcd(d, p) != 1:
                    continue
                nonres = d % 8 == 5 if p == 2 else pow(d % p, (p - 1) // 2, p) == p - 1
                if not nonres:
                    continue
                for t in range(1, 21):
                    A = d * t * t
                    if e >= v(A, p) + 3:
                        require(A % q not in residues)
                        masked_witness_cases += 1
            e += 1
    return {
        "synthetic_groups": synthetic,
        "synthetic_aligned_groups": aligned_synthetic,
        "actual_pair_checks": actual_pairs,
        "actual_generic_groups": actual_generic,
        "actual_aligned_groups": actual_aligned,
        "local_residue_cases": local_residue_cases,
        "masked_witness_cases": masked_witness_cases,
        "seed": 20261211,
        "scope": (
            "finite split-form, synthetic rational-loss and modular-square tests only"
        ),
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
