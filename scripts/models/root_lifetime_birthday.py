"""Restricted eight-list search for small factorial CRT roots.

Approximation is used only for discovery; every certificate is verified exactly.
Failure to find a witness is not evidence of absence. Run without -O.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import heapq
import json
from bisect import bisect_left, bisect_right
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path
from random import Random
from typing import Any

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

Q = 1 << 128
# --- Types --- #
Rows = list[tuple[int, int]]


# --- Helpers --- #


################################################################
def prime_blocks(n: int) -> Rows:
    """Return (prime, full prime-power block) for n!/4."""
    blocks = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        q, e = n, 0
        while q:
            q //= p
            e += q
        blocks.append((p, p ** (e - (2 if p == 2 else 0))))
    return blocks


################################################################
def half_list(weights: list[int], start: int) -> Rows:
    """All masked subset sums of a block of fixed-point weights."""
    rows = [(0, 0)]
    for i, w in enumerate(weights, start):
        bit = 1 << i
        rows += [((v + w) % Q, mask | bit) for v, mask in rows]
    return rows


################################################################
def circular_pairs(a: Rows, b: Rows, width: int, cap: int) -> Rows:
    """Keep sums within width of zero on the fixed-point circle."""
    b.sort()
    vals = [v for v, _ in b]
    out = []
    for x, mask in a:
        center = (-x) % Q
        lo, hi = center - width, center + width
        ranges = [(max(0, lo), min(Q - 1, hi))]
        if lo < 0:
            ranges.append((Q + lo, Q - 1))
        if hi >= Q:
            ranges.append((0, hi - Q))
        for left, right in ranges:
            for j in range(bisect_left(vals, left), bisect_right(vals, right)):
                y, other = b[j]
                s = (x + y) % Q
                out.append((s if s <= Q // 2 else s - Q, mask | other))
                if len(out) > cap:
                    raise ValueError("pair cap exceeded")
    return out


################################################################
def linear_pairs(a: Rows, b: Rows, width: int, cap: int) -> Rows:
    """Keep sums in a symmetric interval about zero."""
    b.sort()
    vals = [v for v, _ in b]
    out = []
    for x, mask in a:
        for j in range(bisect_left(vals, -x - width), bisect_right(vals, -x + width)):
            y, other = b[j]
            out.append((x + y, mask | other))
            if len(out) > cap:
                raise ValueError("pair cap exceeded")
    return out


################################################################
def final_candidates(a: Rows, b: Rows, count: int = 16) -> Rows:
    """Return closest approximate sums, without claiming a global minimum."""
    b.sort()
    vals = [v for v, _ in b]
    heap: Rows = []
    for x, mask in a:
        j = bisect_left(vals, -x)
        for k in range(max(0, j - 2), min(j + 3, len(b))):
            y, other = b[k]
            m = mask | other
            if not m:
                continue
            entry = (-abs(x + y), m)
            if len(heap) < count:
                heapq.heappush(heap, entry)
            elif entry > heap[0]:
                heapq.heapreplace(heap, entry)
    return sorted(heap, reverse=True)


# --- Verification --- #


################################################################
def verify(n: int, chosen: list[int]) -> dict[str, Any]:
    """Reconstruct the root twice, then check exact target and death."""
    blocks = prime_blocks(n)
    m = factorial(n) // 4
    assert prod(b for _, b in blocks) == m
    assert len(chosen) == len(set(chosen))
    assert set(chosen) <= {p for p, _ in blocks}
    selected = [b for p, b in blocks if p in chosen]
    u = prod(selected)
    v = m // u
    assert 1 < u < m
    assert u * v == m
    x = v * ((-pow(v, -1, u)) % u)
    other = sum(-(m // b) * pow(m // b, -1, b) for b in selected) % m
    assert x == other
    assert x % v == 0
    assert (x + 1) % u == 0
    x = min(x, m - 1 - x)
    assert 0 < x < m
    z = x * (x + 1)
    assert z % m == 0
    target_index, target = n, m
    while target <= z:
        target_index += 1
        target *= target_index
    h, anchor = 4, 6
    while anchor**2 < target:
        h += 1
        anchor *= h
    assert (factorial(h - 1) // 4) ** 2 < target <= anchor**2
    assert h <= n
    assert x < anchor
    assert z < target
    s, quotient = n, z // m
    while quotient % (s + 1) == 0:
        s += 1
        quotient //= s
    death = s + 1
    assert death <= target_index
    assert z % (factorial(death - 1) // 4) == 0
    assert z % (factorial(death) // 4) != 0
    assert all(z % (factorial(j) // 4) == 0 for j in range(h, death))
    return {
        "modulus_index": n,
        "target": target_index,
        "anchor": h,
        "death": death,
        "delay": death - h,
        "chosen_primes": chosen,
        "root_sha256": sha256(str(x).encode()).hexdigest(),
        "root_digits": len(str(x)),
        "failure_remainder": quotient % death,
        "deficit_bits_floor": (m // x).bit_length() - 1,
    }


# --- Computation --- #


################################################################
def search(n: int, b: int, seed: int) -> dict[str, Any]:
    """Use eight b-bit lists and two levels of near-zero joins."""
    if not (4 <= n <= 1200 and 1 <= b <= 20):
        raise ValueError("index or table-size limit exceeded")
    blocks = prime_blocks(n)
    m = factorial(n) // 4
    assert prod(v for _, v in blocks) == m
    Random(seed).shuffle(blocks)
    selected = blocks[: 8 * b]
    if len(selected) != 8 * b:
        raise ValueError("too few prime blocks")
    w = [((-(m // q) * pow(m // q, -1, q)) % m) * Q // m for _, q in selected]
    level1: list[Rows] = []
    level2: list[Rows] = []
    counts = []
    for i in range(0, 8 * b, 2 * b):
        a = half_list(w[i : i + b], i)
        c = half_list(w[i + b : i + 2 * b], i + b)
        d = circular_pairs(a, c, Q // (2 * (1 << b)), 1 << (b + 4))
        counts.append(len(d))
        print("first", i, len(d), flush=True)
        del a, c
        level1.append(d)
        if len(level1) == 2:
            left, right = level1
            d = linear_pairs(left, right, Q // (2 * (1 << (2 * b))), 1 << (b + 4))
            level1 = []
            level2.append(d)
            counts.append(len(d))
            print("second", len(d), flush=True)
    left, right = level2
    finalists = final_candidates(left, right)
    best: dict[str, Any] | None = None
    for _, mask in finalists:
        chosen = sorted(p for i, (p, _) in enumerate(selected) if mask >> i & 1)
        if not chosen or len(chosen) == len(blocks):
            continue
        row = verify(n, chosen)
        if best is None or (row["delay"], row["deficit_bits_floor"]) > (
            best["delay"],
            best["deficit_bits_floor"],
        ):
            best = row
    if best is None:
        raise ValueError("no witness found")
    best.update(seed=seed, bits_per_list=b, join_counts=counts)
    return best


# --- Entry point --- #


################################################################
def main() -> None:
    """Run a restricted discovery search and save the exact certificate."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--index", type=int, default=850)
    ap.add_argument("--bits", type=int, default=18)
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    result = search(args.index, args.bits, args.seed)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
