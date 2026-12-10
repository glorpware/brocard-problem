"""Exact maximum death delays from two complete CRT minimum algorithms.

The target window is strict: x(x+1)<N!/4 for nonsolution candidates.
Run without -O (the assertions check the exact arithmetic and agreement).
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from bisect import bisect_left, bisect_right
from collections import Counter
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path
from typing import Any

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def blocks_legendre(n: int) -> list[int]:
    """Extract the prime-power blocks using Legendre valuations."""
    blocks = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        q, e = n, 0
        while q:
            q //= p
            e += q
        blocks.append(p ** (e - (2 if p == 2 else 0)))
    return blocks


################################################################
def subset_sums(weights: list[int], modulus: int) -> list[int]:
    """Enumerate all modular subset sums."""
    residues = [0]
    for w in weights:
        residues += [(x + w) % modulus for x in residues]
    return residues


################################################################
def min_sum(n: int, cap: int) -> int:
    """Method A: negative CRT idempotents and circular two-sum."""
    blocks = blocks_legendre(n)
    m = prod(blocks)
    assert m == factorial(n) // 4
    k = len(blocks) // 2
    if 1 << (len(blocks) - k) > cap:
        raise ValueError("table cap exceeded")
    w = [(-(m // b) * pow(m // b, -1, b)) % m for b in blocks]
    a = subset_sums(w[:k], m)
    b = sorted(subset_sums(w[k:], m))
    assert b[0] == 0
    best = min(b[1], m - 1)
    for x in a:
        if 0 < x < best:
            best = x
        i = bisect_right(b, m - x)
        if i < len(b):
            best = min(best, x + b[i] - m)
    assert 0 < best < m
    assert best * (best + 1) % m == 0
    return best


################################################################
def blocks_direct(n: int) -> list[int]:
    """Factor the integer factorial directly, without Legendre's formula."""
    m = factorial(n) // 4
    blocks = []
    for d in range(2, n + 1):
        b = 1
        while m % d == 0:
            b *= d
            m //= d
        if b != 1:
            blocks.append(b)
    assert m == 1
    return blocks


################################################################
def roots_by_lifting(blocks: list[int]) -> tuple[int, list[int]]:
    """Enumerate the canonical roots over pairwise coprime blocks."""
    mod, roots = 1, [0]
    for b in blocks:
        inv = pow(mod, -1, b)
        roots = [x + mod * ((s - x) * inv % b) for x in roots for s in (0, b - 1)]
        mod *= b
    return mod, roots


################################################################
def min_mixed(n: int, cap: int) -> int:
    """Method B: mixed-radix CRT lifting and a quotient-coordinate successor."""
    blocks = blocks_direct(n)
    if 1 << ((len(blocks) + 1) // 2) > cap:
        raise ValueError("table cap exceeded")
    u, a = roots_by_lifting(blocks[::2])
    v, b = roots_by_lifting(blocks[1::2])
    inv = pow(u, -1, v)
    b = sorted(y * inv % v for y in b)
    best = u * v - 1
    for x in a:
        z = x * inv % v
        # x=0 must have k>0; x>0 may have k=0.
        i = bisect_left(b, z) if x else bisect_right(b, z)
        k = b[i] - z if i < len(b) else b[0] - z + v
        best = min(best, x + u * k)
    assert u * v == factorial(n) // 4
    assert 0 < best < u * v
    assert best * (best + 1) % (u * v) == 0
    return best


################################################################
def minima_through(last_index: int, cap: int) -> dict[int, int]:
    """Cross-check every exact minimum through the given modulus index."""
    if last_index < 4 or cap < 2:
        raise ValueError("invalid index or cap")
    minima: dict[int, int] = {}
    for s in range(4, last_index + 1):
        a = min_sum(s, cap)
        b = min_mixed(s, cap)
        assert a == b, (s, a, b)
        if s > 4:
            assert minima[s - 1] <= a
        minima[s] = a
    return minima


################################################################
def target_rows(minima: dict[int, int]) -> list[dict[str, Any]]:
    """Find the first empty strict survivor set, including at solution targets."""
    last_index = max(minima)
    assert set(minima) == set(range(4, last_index + 1))
    rows = []
    for n in range(4, 2 * last_index + 1):
        m = factorial(n) // 4
        h = next(h for h in range(4, n + 1) if (factorial(h) // 4) ** 2 >= m)
        if h > last_index:
            break
        s = next(
            (
                s
                for s in range(h, min(n, last_index) + 1)
                if minima[s] * (minima[s] + 1) >= m
            ),
            None,
        )
        if s is None:
            # No claim about this target or any subsequent target.
            assert n > last_index
            break
        square_root = isqrt(4 * m + 1)
        solution = square_root if square_root**2 == 4 * m + 1 else None
        assert (minima[s] * (minima[s] + 1) == m) == (solution is not None)
        row: dict[str, Any] = {
            "target": n,
            "anchor": h,
            "max_death_delay": s - h,
            "first_empty": s,
        }
        if solution is not None:
            row["solution"] = str(solution)
        if s > h:
            x = minima[s - 1]
            t = x * (x + 1)
            assert 0 < x < factorial(h) // 4
            assert t < m
            assert t % (factorial(s - 1) // 4) == 0
            assert t % (factorial(s) // 4) != 0
            row["witness"] = str(x)
        rows.append(row)
    return rows


################################################################
def result_for(minima: dict[int, int]) -> dict[str, Any]:
    """Assemble the complete minima and target records."""
    return {
        "last_modulus_index": max(minima),
        "minima": {str(s): str(x) for s, x in minima.items()},
        "rows": target_rows(minima),
    }


################################################################
def summarize(result: dict[str, Any]) -> dict[str, Any]:
    """Summarize the exact computation and hash its canonical JSON."""
    records: list[dict[str, Any]] = []
    solutions = []
    histogram: Counter[int] = Counter()
    nonsolution_histogram: Counter[int] = Counter()
    rec = 0
    for row in result["rows"]:
        d = row["max_death_delay"]
        histogram[d] += 1
        if "solution" in row:
            solutions.append([row["target"], row["solution"]])
        else:
            nonsolution_histogram[d] += 1
        if d > rec:
            rec = d
            records.append(row)
    return {
        "last_modulus_index": result["last_modulus_index"],
        "last_target": result["rows"][-1]["target"],
        "solutions": solutions,
        "histogram_all_targets": dict(sorted(histogram.items())),
        "histogram_nonsolution_targets": dict(sorted(nonsolution_histogram.items())),
        "records": records,
        "six_step_targets": [
            row["target"] for row in result["rows"] if row["max_death_delay"] == 6
        ],
        "sha256_canonical_result": sha256(
            json.dumps(result, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest(),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the exact scan and write the full evidence record."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last-index", type=int, default=170)
    parser.add_argument("--cap", type=int, default=1 << 20)
    parser.add_argument("--output", type=Path, default=Path("lifetime.json"))
    args = parser.parse_args()
    result = result_for(minima_through(args.last_index, args.cap))
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summarize(result), indent=2))


if __name__ == "__main__":
    main()
