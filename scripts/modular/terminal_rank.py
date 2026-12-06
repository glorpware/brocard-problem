"""Claim B8.14: binary rank of the matrix of symbols (q/p) with q in (n/3, n/2].

Rows are the primes p in (n/2, n] with p = 1 mod 4. Port of the conversation's C++
program (edition IV, `terminal_rank.cpp`); `verify_ranks.py` checks selected rows with
Euler's criterion and column elimination.

    python terminal_rank.py --through 16000 --also 20000 50000 --output ranks.csv
"""

# --- Imports --- #
import argparse
import csv
from bisect import bisect_right
from math import isqrt
from pathlib import Path

# --- Arithmetic --- #


################################################################
def primes_to(limit: int) -> list[int]:
    """Return the primes up to `limit`."""
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


################################################################
def jacobi(a: int, p: int) -> int:
    """Return the Jacobi symbol (a/p) for odd positive p, by reciprocity."""
    a %= p
    sign = 1
    while a:
        twos = (a & -a).bit_length() - 1
        a >>= twos
        if twos & 1 and p % 8 in (3, 5):
            sign = -sign
        if a % 4 == 3 and p % 4 == 3:
            sign = -sign
        a, p = p % a, a
    return sign if p == 1 else 0


################################################################
def rank_of(rows: list[int], full: int) -> int:
    """Return the rank over F_2 of the bit vectors, stopping once it reaches `full`."""
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            top = row.bit_length()
            if top not in pivots:
                pivots[top] = row
                break
            row ^= pivots[top]
        if len(pivots) == full:
            break
    return len(pivots)


# --- Scan --- #


################################################################
def scan(through: int, also: list[int]) -> list[tuple[int, int, int, int]]:
    """Return (n, columns, rows, rank) for n in 12..through and the extra n."""
    primes = primes_to(max([through, *also]))
    masks: dict[int, tuple[int, int, int]] = {}
    result = []
    previous: tuple[int, int, int, int] | None = None
    rank = 0
    for n in [*range(12, through + 1), *also]:
        first, stop = bisect_right(primes, n // 3), bisect_right(primes, n // 2)
        row_primes = [p for p in primes[stop : bisect_right(primes, n)] if p % 4 == 1]
        state = (first, stop, len(row_primes), row_primes[-1] if row_primes else 0)
        if state != previous:
            vectors = []
            for p in row_primes:
                # Symbols against the columns, kept per p over the range seen so far.
                low, high, mask = masks.get(p, (first, first, 0))
                if first < low or first > high:
                    low, high, mask = first, first, 0
                for index in range(high, stop):
                    if jacobi(primes[index], p) == -1:
                        mask |= 1 << (index - low)
                high = max(high, stop)
                masks[p] = (low, high, mask)
                vectors.append((mask >> (first - low)) & ((1 << (stop - first)) - 1))
            rank = rank_of(vectors, stop - first)
            previous = state
        result.append((n, stop - first, len(row_primes), rank))
    return result


################################################################
def main(argv: list[str] | None = None) -> int:
    """Scan and write the table."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=16000)
    parser.add_argument("--also", type=int, nargs="*", default=[])
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    rows = scan(arguments.through, arguments.also)
    with arguments.output.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("n", "columns", "rows", "rank"))
        writer.writerows(rows)
    short = [n for n, columns, _, rank in rows if rank < columns]
    print(f"{len(rows)} rows; {len(short)} not full column rank, last at {max(short)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
