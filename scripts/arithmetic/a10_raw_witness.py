"""Independent exact scans of raw local square obstructions for c-1,c+1."""

# --- Imports --- #
import argparse
import hashlib
import json
from collections import Counter
from math import isqrt
from pathlib import Path

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def prime_trial(cap: int) -> list[int]:
    """List primes through the cap by trial division."""
    return [p for p in range(2, cap + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


################################################################
def prime_sieve(cap: int) -> list[int]:
    """List primes through the cap by sieving multiples."""
    flags = bytearray(b"\x01") * (cap + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(cap) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((cap - p * p) // p + 1)
    return [p for p in range(2, cap + 1) if flags[p]]


################################################################
def local_square(x: int, p: int) -> bool:
    """Test whether a nonzero integer is a square in the p-adic field."""
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v % 2 == 0 and (x % 8 == 1 if p == 2 else pow(x % p, (p - 1) // 2, p) == 1)


################################################################
def method_a(limit: int, cap: int) -> tuple[dict[int, int], dict[int, int]]:
    """Find the first raw and ordinary prime witnesses by testing each shift."""
    ps = prime_trial(cap)
    raw: dict[int, int] = {}
    ordinary: dict[int, int] = {}
    for c in range(2, limit + 1):
        if any(isqrt(x) ** 2 == x for x in (c - 1, c + 1)):
            continue
        for p in ps:
            if not local_square(c - 1, p) and not local_square(c + 1, p):
                raw[c] = p
                break
        for p in ps[1:]:
            if all(pow(x % p, (p - 1) // 2, p) == p - 1 for x in (c - 1, c + 1)):
                ordinary[c] = p
                break
    return raw, ordinary


################################################################
def method_b(limit: int, cap: int) -> tuple[dict[int, int], dict[int, int]]:
    """Find the same witnesses by marking progressions of local square classes."""
    # Generate all local square classes as disjoint arithmetic progressions.
    # At p=2, y=1 mod 8 after removing an even valuation; at odd p
    # generate nonzero square residues directly. No Euler power test.
    special = {j * j + e for j in range(1, isqrt(limit + 1) + 1) for e in (-1, 1)}
    pending = set(range(2, limit + 1)) - special
    pure_pending = pending.copy()
    raw: dict[int, int] = {}
    ordinary: dict[int, int] = {}
    for p in prime_sieve(cap):
        mod = 8 if p == 2 else p
        residues = {1} if p == 2 else {j * j % p for j in range(1, p)}
        sq = bytearray(limit + 2)
        power = 1
        while power <= limit + 1:
            step = power * mod
            for r in residues:
                start = power * r
                if start <= limit + 1:
                    sq[start::step] = b"\x01" * ((limit + 1 - start) // step + 1)
            power *= p * p
        bad = {c for c in pending if not sq[c - 1] and not sq[c + 1]}
        raw.update((c, p) for c in bad)
        pending -= bad
        if p > 2:
            residues.add(0)
            bad = {
                c
                for c in pure_pending
                if (c - 1) % p not in residues and (c + 1) % p not in residues
            }
            ordinary.update((c, p) for c in bad)
            pure_pending -= bad
        if not pending and not pure_pending:
            break
    return raw, ordinary


# --- Computation --- #


################################################################
def run(limit: int, cap: int) -> dict[str, object]:
    """Compare witness scans and check their discriminant bounds."""
    a, b = method_a(limit, cap)
    aa, bb = method_b(limit, cap)
    assert (a, b) == (aa, bb)
    special = {j * j + e for j in range(1, isqrt(limit + 1) + 1) for e in (-1, 1)}
    special = {c for c in special if 2 <= c <= limit}
    assert len(a) == limit - 1 - len(special) == len(b)
    # Compute squarefree parts independently of witness algorithms.
    sf = list(range(limit + 2))
    for p in prime_sieve(isqrt(limit + 1)):
        k = p * p
        for x in range(k, limit + 2, k):
            while sf[x] % k == 0:
                sf[x] //= k
    maximum = max(a.values())
    max_pure = max(b.values())
    counts: Counter[str] = Counter()
    digest = hashlib.sha256()
    largest_ratio = (0, 1, 0)
    for c, p in sorted(a.items()):
        d = sf[c - 1] * sf[c + 1]
        if d % 4 == 0:
            d //= 4
        delta = d if d % 4 == 1 else 4 * d
        assert p <= max(2, isqrt(delta) // 2)
        assert p < c - 1
        # More useful alternative: dyadic, small singular, or pure prime
        # bounded by Minkowski. The first raw witness itself need not
        # obey the small-singular bound, so explicitly search that branch.
        if p == 2:
            category = "dyadic"
        elif b[c] <= isqrt(delta) // 2:
            category = "pure_minkowski"
        else:
            witnesses = [
                q
                for q in prime_trial(isqrt(c + 1))
                if q > 2
                and (c * c - 1) % q == 0
                and not local_square(c - 1, q)
                and not local_square(c + 1, q)
            ]
            assert witnesses
            category = "small_singular_only"
        counts[category] += 1
        digest.update(f"{c},{p},{b[c]},{delta},{category}\n".encode())
        if p * largest_ratio[1] > largest_ratio[0] * max(2, isqrt(delta) // 2):
            largest_ratio = (p, max(2, isqrt(delta) // 2), c)
    return {
        "through": limit,
        "prime_cap": cap,
        "special": len(special),
        "nonspecial": len(a),
        "raw_max": maximum,
        "raw_max_first_c": min(c for c, p in a.items() if p == maximum),
        "pure_max": max_pure,
        "pure_max_first_c": min(c for c, p in b.items() if p == max_pure),
        "strictly_earlier_raw": sum(a[c] < b[c] for c in a),
        "categories": dict(counts),
        "max_ratio_p_bound_c": largest_ratio,
        "row_sha256": digest.hexdigest(),
        "disagreements": 0,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the raw witness counts, extrema, and digest."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--through", type=int, default=300000)
    parser.add_argument("--prime-cap", type=int, default=512)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = run(args.through, args.prime_cap)
    args.output.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    print(json.dumps(data, sort_keys=True))


if __name__ == "__main__":
    main()
