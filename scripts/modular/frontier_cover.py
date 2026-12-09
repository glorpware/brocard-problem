"""Replay the I5.1 interval from fourteen offsets produced by frontier_search.py.

Run this script directly. Trial division verifies primality, then Jacobi symbols
certify the interval. No certificate files or factorial tables are required.
"""

import sys
from itertools import combinations
from math import isqrt
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bounded_witnesses import jacobi, sieve_primes

BASE = 10**15
COUNT = 10_000
OFFSETS = (
    91,
    10017,
    10029,
    10047,
    10051,
    10059,
    10083,
    10117,
    10173,
    10197,
    10203,
    10293,
    10387,
    10497,
)


def coverage(prime: int, base: int = BASE, count: int = COUNT) -> int:
    """Return a bitset; bit i certifies that (base + i + 1)! + 1 is nonsquare.

    The prime must exceed base; only indices n with base < n <= base + count and
    n < prime are tested.
    """
    covered = bytearray((count + 7) // 8)
    tail = 1
    # j = p - n - 1. Wilson gives n! * j! = (-1)^(j+1) modulo p.
    for j in range(prime - base - 1):
        n = prime - j - 1
        if n <= base + count:
            sign = -1 if j % 2 == 0 else 1
            if jacobi(tail * (tail + sign), prime) == -1:
                index = n - base - 1
                covered[index // 8] |= 1 << (index % 8)
        tail = tail * (j + 1) % prime
    return int.from_bytes(covered, "little")


def main() -> None:
    """Verify input primes and find the smallest cover within this list."""
    primes = [BASE + offset for offset in OFFSETS]
    divisors = sieve_primes(isqrt(max(primes)))
    for p in primes:
        if any(p % d == 0 for d in divisors):
            raise ValueError(f"composite witness candidate {p}")
    covers = {offset: coverage(BASE + offset) for offset in OFFSETS}
    target = (1 << COUNT) - 1
    for size in range(1, len(covers) + 1):
        for subset in combinations(OFFSETS, size):
            union = 0
            for offset in subset:
                union |= covers[offset]
            if union == target:
                print(f"{COUNT} consecutive exclusions in ({BASE}, {BASE + COUNT}]")
                print(f"minimum subcover of the {len(OFFSETS)} input primes: {size}")
                print("offsets:", *subset)
                return
    raise ValueError("input primes leave at least one index uncovered")


if __name__ == "__main__":
    main()
