"""Claim A10.17: the least prime ruling out w^2 = m + c, for every |c| up to a bound.

Port of the conversation's C++ scan (edition IV, `shift_scan.cpp`), as a sieve: a
distance is struck out at the first odd prime p for which neither c - 1 nor c + 1 is a
square modulo p, found from a table of squares. The conversation's `verify_shifts.py`
checks the same table with Euler's criterion.

    python shift_scan.py --through 100000000 --output shift_histogram.csv
"""

# --- Imports --- #
import argparse
import csv
from math import isqrt
from pathlib import Path

# --- Configuration --- #
PRIME_LIMIT = 1000


# --- Sieve --- #


################################################################
def odd_primes(limit: int) -> list[int]:
    """Return the odd primes up to `limit` by trial division."""
    return [
        p for p in range(3, limit + 1, 2) if all(p % q for q in range(3, isqrt(p) + 1))
    ]


################################################################
def scan_sign(
    bound: int, sign: int
) -> tuple[list[tuple[int, int, int, int]], set[int]]:
    """Sieve the distances 2..bound for one sign.

    Return rows (prime, count, first, last) and the set of distances never struck out.
    The set is only listed when it is small enough to be the square-branch exceptions.
    """
    alive = bytearray([1]) * (bound + 1)
    alive[0:2] = b"\0\0"
    exceptions = square_branch_distances(bound) if sign > 0 else set()
    rows = []
    for p in odd_primes(PRIME_LIMIT):
        if alive.count(1) == len(exceptions):
            break
        squares = {j * j % p for j in range(p)}
        count, first, last = 0, bound + 1, -1
        for residue in range(p):
            c = sign * residue
            if (c - 1) % p in squares or (c + 1) % p in squares:
                continue
            segment = alive[residue::p]
            found = segment.count(1)
            if found:
                count += found
                first = min(first, residue + p * segment.find(1))
                last = max(last, residue + p * segment.rfind(1))
                alive[residue::p] = bytes(len(segment))
        if count:
            rows.append((p, count, first, last))
    if alive.count(1) != len(exceptions) or not all(alive[c] for c in exceptions):
        raise AssertionError("unexpected surviving distances")
    return rows, exceptions


################################################################
def square_branch_distances(bound: int) -> set[int]:
    """Return the distances u^2 - 1 and u^2 + 1 in 2..bound."""
    return {
        u * u + d
        for u in range(1, isqrt(bound + 1) + 1)
        for d in (-1, 1)
        if 2 <= u * u + d <= bound
    }


################################################################
def main(argv: list[str] | None = None) -> int:
    """Scan both signs and write the histogram."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=100_000_000)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.through < 2:
        parser.error("--through must be at least 2")
    with arguments.output.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "signed_direction",
                "least_obstructing_prime",
                "count",
                "first_distance",
                "last_distance",
            )
        )
        for name, sign in (("-", -1), ("+", 1)):
            rows, left = scan_sign(arguments.through, sign)
            writer.writerows((name, *row) for row in rows)
            if left:
                writer.writerow((name, 0, len(left), min(left), max(left)))
            print(f"sign {name}: largest least prime {rows[-1][0]}, left {len(left)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
