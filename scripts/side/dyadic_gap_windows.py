"""Exact modular certificates for small difference-of-squares shifts.

For H=n!/4, e=v_2(H), r(k) is the least signed residue modulo 2**k
among odd unitary divisors D>2**(k-1) of H. If that set is empty,
return 2**(k-1)+1. Compare full integer products against modular
products with capped sizes. All inequalities use exact integers.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import csv
from collections.abc import Callable
from math import factorial, isqrt
from pathlib import Path

# --- Helpers --- #


################################################################
def prime_blocks(n: int) -> tuple[int, list[int]]:
    """Legendre floor sums with trial primality."""
    blocks = []
    e = 0
    for p in range(2, n + 1):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        a, v = n, 0
        while a:
            a //= p
            v += a
        if p == 2:
            e = v - 2
        else:
            blocks.append(p**v)
    return e, blocks


################################################################
def exact_products(blocks: list[int]) -> list[int]:
    """Enumerate exact subset products of the input blocks."""
    values = [1]
    for b in blocks:
        values += [x * b for x in values]
    return values


################################################################
def exact_oracle(n: int) -> tuple[int, Callable[[int], int]]:
    """Build a reference gap search using exact products."""
    e, blocks = prime_blocks(n)
    ds = exact_products(blocks)

    ################################################################
    def r(k: int) -> int:
        """Return the least signed residue at the requested modulus."""
        m = 1 << k
        half = m // 2
        best = half + 1
        for d in ds:
            if d > half:
                x = d & (m - 1)
                if x > half:
                    x = m - x
                if x < best:
                    best = x
        return best

    return e, r


################################################################
def modular_oracle(n: int) -> tuple[int, Callable[[int], int]]:
    """Trial factor H directly; store residues and saturating sizes, not D."""
    h = factorial(n) // 4
    e = 0
    while h % 2 == 0:
        h //= 2
        e += 1
    blocks = []
    p = 3
    while p * p <= h:
        if h % p == 0:
            b = 1
            while h % p == 0:
                h //= p
                b *= p
            blocks.append(b)
        p += 2
    if h > 1:
        blocks.append(h)
    modulus = 1 << e
    ceiling = modulus // 2 + 1
    # Alternate block order from method A.
    sizes, residues = [1], [1]
    for b in reversed(blocks):
        sizes += [min(ceiling, b * s) for s in sizes]
        residues += [(b * x) % modulus for x in residues]

    ################################################################
    def r(k: int) -> int:
        """Return the least signed residue at the requested modulus."""
        m = 1 << k
        half = m // 2
        best = half + 1
        for s, x in zip(sizes, residues, strict=True):
            if s > half:
                # Compute distance with centered residues rather than min(x,m-x).
                d = abs((x + half) % m - half)
                if d < best:
                    best = d
        return best

    return e, r


################################################################
def odd_ceil_sqrt(x: int) -> int:
    """Least positive odd integer s with s*s >= x (x>=1)."""
    s = isqrt(x - 1) + 1
    return s if s % 2 else s + 1


################################################################
def all_window(e: int, h: int, r: Callable[[int], int]) -> tuple[int, int, int]:
    """Largest T certified by the gcd-adaptive residue bound.

    Cap at t*t < 2**(e-1) and h > 4*t*t. The threshold for each
    possible v_2(g) is 2**v * odd_ceil_sqrt(r(e-2*v)).
    The least residue of an empty set is represented by a sentinel;
    it exceeds every permitted target at that modulus.
    Return (T, limiting v, least threshold), or (0,-1,0) when cap=0.
    """
    cap = min(isqrt((1 << (e - 1)) - 1), isqrt((h - 1) // 4))
    if cap == 0:
        return 0, -1, 0
    best, limiting = min(
        ((1 << v) * odd_ceil_sqrt(r(e - 2 * v)), v) for v in range(cap.bit_length())
    )
    return min(cap, best - 1), limiting, best


################################################################
def row(n: int) -> tuple[int, ...]:
    """Cross-check the gap searches and assemble one factorial index row."""
    e, a = exact_oracle(n)
    e2, b = modular_oracle(n)
    if e != e2:
        raise ArithmeticError("factorial valuation mismatch")
    h = factorial(n) // 4
    # Compare every query used by either bound, not just final thresholds.
    cache: dict[int, int] = {}

    ################################################################
    def checked(k: int) -> int:
        """Compare both residue searches and cache the verified answer."""
        if k not in cache:
            x, y = a(k), b(k)
            if x != y:
                raise ArithmeticError(f"oracle mismatch at {(n, k)}")
            cache[k] = x
        return cache[k]

    ra = checked(e)
    primitive = min(ra - 1, ((1 << e) - 1) // 2, isqrt((h - 1) // 4))
    all_t, limiting, threshold = all_window(e, h, checked)
    return n, e, ra, primitive, all_t, limiting, threshold, len(cache)


# --- Entry point --- #


################################################################
def main() -> None:
    """Write the checked gap windows to CSV."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=70)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if not 4 <= args.through <= 80:
        parser.error("require 4 <= through <= 80")
    with Path(args.output).open("w", newline="", encoding="ascii") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            (
                "n",
                "e",
                "r_full",
                "primitive_T",
                "all_T",
                "limiting_v2",
                "least_threshold",
                "queries",
            )
        )
        for n in range(4, args.through + 1):
            writer.writerow(row(n))


if __name__ == "__main__":
    main()
