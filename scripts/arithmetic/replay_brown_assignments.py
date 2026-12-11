"""Independent finite diagnostics; no Brown search extension or proof claim.

This preserves the independently executed CRT/discriminant reconstruction.
It does not import the producer script. Run with Python assertions enabled.
"""

# --- Imports --- #
import json
from hashlib import sha256
from math import gcd, isqrt

# --- Helpers --- #


################################################################
# Use integer linear factors to stay independent of rational valuations.
def order(z: int, p: int) -> int:
    """Measure divisibility by testing successive powers of p."""
    assert z != 0
    e = 0
    power = p
    while z % power == 0:
        e += 1
        power *= p
    return e


# --- Assignment and margin checks --- #
report: dict[str, object] = {
    "method": "independent CRT and discriminant construction; exact integer arithmetic"
}

# Construct roots through unitary divisors and CRT, without factoring a modulus
# or selecting roots by testing x(x+1) modulo the modulus.
pair_total = root_instances = residue_total = 0
pair_digest = sha256()
modulus_counts = []
failures = []
for M in range(2, 129):
    roots = {}
    residues = set()
    for d in range(1, M + 1):
        if M % d:
            continue
        e = M // d
        if gcd(d, e) != 1:
            continue
        r = 0 if e == 1 else (d * ((-pow(d, -1, e)) % e)) % M
        assert r not in residues
        residues.add(r)
        for k in range(-((64 + r) // M), (64 - r) // M + 1):
            x = r + k * M
            if x in (-1, 0):
                continue
            assert -64 <= x <= 64
            assert x * (x + 1) > 0
            assert gcd(M, x) == d
            assert gcd(M, x + 1) == e
            assert x not in roots
            roots[x] = (d, e)
    # An additional gcd selector checks equality of the constructed root set.
    gcd_selected = {
        x for x in range(-64, 65) if x not in (-1, 0) and gcd(M, x) * gcd(M, x + 1) == M
    }
    assert set(roots) == gcd_selected
    ordered = sorted(roots)
    count = 0
    for ix, u in enumerate(ordered):
        du, eu = roots[u]
        for v in ordered[ix + 1 :]:
            if u + v + 1 == 0:  # exactly the equal-product involution
                continue
            dv, ev = roots[v]
            same = gcd(du, dv) * gcd(eu, ev)
            crossed = gcd(du, ev) * gcd(eu, dv)
            if not (
                same == gcd(M, u - v)
                and crossed == gcd(M, u + v + 1)
                and same * crossed == M
            ):
                failures.append((M, u, v))
            assert u != v
            assert u + v + 1 != 0
            pair_digest.update(f"{M},{u},{v}\n".encode())
            count += 1
    modulus_counts.append((M, count))
    pair_total += count
    root_instances += len(roots)
    residue_total += len(residues)
report["assignments"] = {
    "moduli": 127,
    "range": [-64, 64],
    "root_instances": root_instances,
    "CRT_residue_instances": residue_total,
    "pairs": pair_total,
    "failures": failures,
    "pair_sha256": pair_digest.hexdigest(),
    "count_vector_sha256": sha256(
        json.dumps(modulus_counts, separators=(",", ":")).encode()
    ).hexdigest(),
}

# Find (a,b) from integral ratios using the quadratic discriminant, rather
# than scanning the combinations of the two positive-root ranges.
ratios = []
signed_checks = 0
square_failures = []
for a in range(1, 200):
    A = a * (a + 1)
    for R in range(2, 40200 // A + 1):
        discriminant = 1 + 4 * R * A
        s = isqrt(discriminant)
        if s * s != discriminant:
            continue
        assert s % 2 == 1
        b = (s - 1) // 2
        if not a < b <= 200:
            continue
        ratios.append((a, b, R))
        cap = R * (a + 1) + b
        for u in (a, -a - 1):
            for v in (b, -b - 1):
                d = gcd(u, v)
                z = R * u - v
                if not (
                    z != 0
                    and z == v * v - R * u * u
                    and z % (d * d) == 0
                    and d * d <= abs(z) <= cap
                ):
                    square_failures.append((a, b, R, u, v))
                signed_checks += 1
assert len(ratios) == len(set(ratios))
assert gcd(-3, -6) ** 2 == abs(5 * (-3) - (-6)) == 9
report["square_gcd"] = {
    "positive_root_range": [1, 200],
    "ratios": len(ratios),
    "signed_pairs": signed_checks,
    "failures": square_failures,
    "ratio_sha256": sha256(
        json.dumps(ratios, separators=(",", ":")).encode()
    ).hexdigest(),
}

# Accumulate the exponent of 2 in each integer factor of n!, rather than
# summing floors of n/2^k as the supplied script does.
v2_factorial = cases = 0
first_min = None
first_at = []
second_min = None
margin_failures = []
for n in range(1, 100001):
    v2_factorial += (n & -n).bit_length() - 1
    if n < 64:
        continue
    first = 4 * (v2_factorial - 2) - 3 * n
    second = 3 * n - 80  # 20 * (n/4 - n/10 - 4)
    if first_min is None or first < first_min:
        first_min, first_at = first, [n]
    elif first == first_min:
        first_at.append(n)
    second_min = second if second_min is None else min(second_min, second)
    if first < 0 or second < 0 or v2_factorial != n - bin(n).count("1"):
        margin_failures.append(n)
    cases += 1
report["margins"] = {
    "range": [64, 100000],
    "cases": cases,
    "failures": margin_failures,
    "first_integer_margin_min": first_min,
    "first_min_at": first_at,
    "second_cleared_margin_min": second_min,
}


# --- Local polynomial checks --- #
high = {}
local_failures = []
local_samples = {}
for p in (2, 3, 5, 7):
    bad = order(30, p)
    hits = []
    for x in range(-500, 501):
        A, B = 2 * x - 1, 3 * x + 1
        va, vb = order(A, p), order(B, p)
        depth = 2 * va + vb
        assert depth == order(A * A * B, p)
        if depth <= 6 * bad:
            continue
        root_half = p != 2 and 2 * (va - order(2, p) + 4 * bad) >= depth
        root_third = p != 3 and vb - order(3, p) + 4 * bad >= depth
        if not (root_half or root_third):
            local_failures.append((p, x, depth))
        hits.append(x)
    high[p] = len(hits)
    local_samples[p] = hits if p != 7 else [hits[0], hits[-1]]

# Explicit residue constructions for the two root-count diagnostics.
pure_cases = unit_cases = 0
for p in (2, 3, 5, 7):
    for e in range(1, 7):
        M = p**e
        residue_roots = set(range(0, M, p ** ((e + 1) // 2)))
        assert len(residue_roots) == p ** (e // 2)
        assert residue_roots == {x for x in range(M) if pow(x, 2, M) == 0}
        pure_cases += 1
for e in range(3, 13):
    M = 2**e
    residue_roots = {1, M - 1, 1 + M // 2, M // 2 - 1}
    assert len(residue_roots) == 4
    assert residue_roots == {x for x in range(M) if pow(x, 2, M) == 1}
    unit_cases += 1
report["polynomial"] = {
    "x_range": [-500, 500],
    "primes": [2, 3, 5, 7],
    "high_cases": high,
    "failures": local_failures,
    "hit_samples": local_samples,
    "pure_square_congruences": pure_cases,
    "dyadic_unit_cases": unit_cases,
}
report["scope"] = "finite diagnostics only; no Brown search extension"
assert not failures
assert not square_failures
assert not margin_failures
assert not local_failures
print(json.dumps(report, sort_keys=True, indent=2))
