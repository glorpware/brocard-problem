"""Exact terminal-band ratio/residue counts and CRT gap-map checks."""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from bisect import bisect_left, bisect_right
from collections import defaultdict
from hashlib import sha256
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# --- Configuration --- #
INDICES = (64, 100, 160, 200, 256, 320)
MODULI = (8, 9, 25, 35, 64, 81)
CRT_MODULI = (2, 3, 4, 8, 9, 12, 16, 25, 27, 35, 64, 81)


# --- Helpers --- #


################################################################
def sieve(n: int) -> list[int]:
    """List primes through n using the sieve of Eratosthenes."""
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\0" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


################################################################
def trial(n: int) -> list[int]:
    """List primes through n by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def subsets(blocks: list[int]) -> list[int]:
    """List every product obtained by selecting a subset of blocks."""
    products = [1]
    for b in blocks:
        products += [b * a for a in products]
    return products


################################################################
def recursive(blocks: list[int]) -> list[int]:
    """Enumerate subset products recursively for the independent count."""
    if not blocks:
        return [1]
    return [x for y in recursive(blocks[1:]) for x in (y, blocks[0] * y)]


################################################################
def groups(products: list[int], q: int) -> dict[int, list[int]]:
    """Sort products into lists indexed by their residue modulo q."""
    out: dict[int, list[int]] = defaultdict(list)
    for a in products:
        out[a % q].append(a)
    for values in out.values():
        values.sort()
    return dict(out)


################################################################
def units(q: int) -> list[int]:
    """List the positive reduced residues in increasing order."""
    return [r for r in range(1, q) if gcd(r, q) == 1]


################################################################
def bisect_counts(
    left: list[int], right: list[int], q: int, lo: int, hi: int
) -> list[int]:
    """Count band products by residue using binary search."""
    rg = groups(right, q)
    count = [0] * q
    for a in left:
        low, high = (lo + a - 1) // a, hi // a
        if low > high:
            continue
        ar = a % q
        for r, values in rg.items():
            count[ar * r % q] += bisect_right(values, high) - bisect_left(values, low)
    return [count[r] for r in units(q)]


################################################################
def pair_le(left: list[int], right: list[int], bound: int) -> int:
    """Count pairs from two sorted lists whose product is at most bound."""
    j, count = len(right), 0
    for a in left:
        limit = bound // a
        while j and right[j - 1] > limit:
            j -= 1
        count += j
    return count


################################################################
def pointer_counts(
    left: list[int], right: list[int], q: int, lo: int, hi: int
) -> list[int]:
    """Count band products by residue using monotone pointers."""
    lg, rg = groups(left, q), groups(right, q)
    count = [0] * q
    for a, xs in lg.items():
        for b, ys in rg.items():
            count[a * b % q] += pair_le(xs, ys, hi) - pair_le(xs, ys, lo - 1)
    return [count[r] for r in units(q)]


################################################################
def direct_counts(blocks: list[int], k: int) -> dict[str, list[int]]:
    """Tabulate the ratio-window residues by exhaustive subset enumeration."""
    P = prod(blocks)
    out = {q: [0] * q for q in MODULI}
    for v in recursive(blocks):
        u = P // v
        if (u << k) <= v <= (u << (k + 1)):
            for q in MODULI:
                out[q][v % q] += 1
    return {str(q): [out[q][r] for r in units(q)] for q in MODULI}


################################################################
def band_rows() -> list[dict[str, object]]:
    """Cross-check the residue counts for each terminal band and ratio window."""
    rows: list[dict[str, object]] = []
    for n in INDICES:
        M = n // 2
        b = [p for p in sieve(n) if M < p <= 2 * M]
        c = [p for p in trial(2 * M) if p > M]
        if b != c:
            raise ArithmeticError("prime generators disagree")
        P, m = prod(b), len(b)
        left, right = subsets(b[: m // 2]), subsets(b[m // 2 :])
        alt_left, alt_right = recursive(c[::2]), recursive(c[1::2])
        for k in (0, n // 4):
            # Exact closed window 2^k <= v/u <= 2^(k+1), uv=P.
            lo, hi = isqrt((P << k) - 1) + 1, isqrt(P << (k + 1))
            counts: dict[str, list[int]] = {}
            for q in MODULI:
                if gcd(P, q) != 1:
                    raise ArithmeticError("band not a unit modulo q")
                a = bisect_counts(left, right, q, lo, hi)
                z = pointer_counts(alt_left, alt_right, q, lo, hi)
                if a != z:
                    raise ArithmeticError(f"count disagreement: {(n, k, q)}")
                counts[str(q)] = a
            if n <= 200 and counts != direct_counts(c, k):
                raise ArithmeticError("full enumeration disagrees")
            totals = {sum(v) for v in counts.values()}
            if len(totals) != 1:
                raise ArithmeticError("modulus-dependent total")
            rows.append(
                {
                    "n": n,
                    "band_primes": m,
                    "ratio_log2_lower": k,
                    "total": totals.pop(),
                    "counts": counts,
                }
            )
        print(f"band {n}: {m} primes", flush=True)
    return rows


################################################################
def prime_powers(q: int) -> list[tuple[int, int]]:
    """Factor q into coprime prime-power blocks with their base primes."""
    out = []
    for p in trial(q):
        if q % p == 0:
            power = 1
            while q % p == 0:
                q //= p
                power *= p
            out.append((p, power))
    if q != 1:
        raise ArithmeticError("incomplete factorization")
    return out


################################################################
def crt_checks() -> dict[str, int]:
    """Verify gap-map bijectivity and the inverse identities on actual splits."""
    checks, pairs, maps = 0, 0, 0
    for n in range(4, 51):
        N = factorial(n) // 4
        blocks = []
        for p in trial(n):
            t, b = N, 1
            while t % p == 0:
                t //= p
                b *= p
            blocks.append((p, b))
        if prod(b for _, b in blocks) != N:
            raise ArithmeticError("factorization failed")
        values = recursive([b for _, b in blocks])
        for q in CRT_MODULI:
            if N % q:
                continue
            qp = prime_powers(q)
            full = prod(b for p, b in blocks if q % p == 0)
            rest = N // full
            for V0 in subsets([b for p, b in blocks if q % p == 0]):
                U0 = full // V0
                gs = set()
                for W in units(q):
                    g = (V0 * W - U0 * rest * pow(W, -1, q)) % q
                    if gcd(g, q) != 1:
                        raise ArithmeticError("gap not a unit")
                    gs.add(g)
                    for p, power in qp:
                        target = (
                            g * pow(V0, -1, power)
                            if U0 % p == 0
                            else -U0 * rest * pow(g, -1, power)
                        ) % power
                        if W % power != target:
                            raise ArithmeticError("CRT inverse identity failed")
                    maps += 1
                if len(gs) != len(units(q)):
                    raise ArithmeticError("CRT map not bijective")
            for v in values:
                u = N // v
                V0 = gcd(v, full)
                U0, W = full // V0, v // V0
                g = (v - u) % q
                if g != (V0 * W - U0 * rest * pow(W, -1, q)) % q or gcd(g, q) != 1:
                    raise ArithmeticError("actual gap/map disagreement")
                checks += 1
            pairs += 1
    return {
        "n_min": 4,
        "n_max": 50,
        "index_modulus_pairs": pairs,
        "actual_split_modulus_checks": checks,
        "abstract_unit_map_checks": maps,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the terminal-band counts and CRT checks to the requested file."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = band_rows()
    canonical = json.dumps(rows, sort_keys=True, separators=(",", ":"))
    report = {
        "schema": "i4-joint-residue-v1",
        "moduli": list(MODULI),
        "residue_order": "increasing units of modulus",
        "ratio_window": "closed [2^k,2^(k+1)]",
        "rows_sha256": sha256(canonical.encode()).hexdigest(),
        "crt_moduli": list(CRT_MODULI),
        "crt": crt_checks(),
        "rows": rows,
    }
    args.output.write_text(
        json.dumps(report, separators=(",", ":")) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
