"""Squares just above and next to n!, for 2 <= n <= LIMIT (default 5000).

For s = floor(sqrt(n!)) and every 1 <= j <= n, find the j with (s+j)^2 - n! a square.
Two passes: one strikes candidates with quadratic residues modulo sieve primes before
the exact square test, the other takes the exact square root of every candidate. Also
lists the n at which the nearest square is within (n!)^(1/r) for r = 5, 20, 10000.

Writes square_shift_hits.csv and near_square_hits.csv with the edition's columns.
Usage: python square_windows.py [LIMIT]
"""

import csv
import sys
from math import isqrt
from pathlib import Path

LIMIT = 5000
EXPONENTS = (5, 20, 10000)
SIEVE_PRIMES = 8


def primes_from(start: int, count: int) -> list[int]:
    """Return `count` primes at or above `start`."""
    found: list[int] = []
    n = start
    while len(found) < count:
        if all(n % k for k in range(2, isqrt(n) + 1)):
            found.append(n)
        n += 1
    return found


def at_most_root(gap: int, power: int, value: int) -> bool:
    """Decide gap^power <= value without needless huge powers."""
    if gap <= 1:
        return True
    if (gap.bit_length() - 1) * power >= value.bit_length():
        return False
    return bool(gap**power <= value)


def scan(
    limit: int, moduli: list[int]
) -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
    """Return the window hits and the near-square hits."""
    squares = [
        bytes(pow(a, (p - 1) // 2, p) in (0, 1) for a in range(p)) for p in moduli
    ]
    hits: list[tuple[int, ...]] = []
    near: list[tuple[int, ...]] = []
    factorial = 1
    for n in range(2, limit + 1):
        factorial *= n
        s = isqrt(factorial)
        rest = factorial - s * s
        steps = list(range(1, n + 1))
        for p, residues in zip(moduli, squares, strict=True):
            root, target = s % p, factorial % p
            steps = [j for j in steps if residues[((root + j) ** 2 - target) % p]]
            if not steps:
                break
        for j in steps:
            shift = j * (2 * s + j) - rest
            a = isqrt(shift)
            if a * a == shift:
                hits.append((n, j, a, s + j))
        for sign, gap in ((-1, rest), (1, 2 * s + 1 - rest)):
            for power in EXPONENTS:
                if at_most_root(gap, power, factorial):
                    near.append((n, power, sign, gap))
    return hits, near


def main() -> None:
    """Run both passes, require equal results and write the tables."""
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else LIMIT
    first = scan(limit, primes_from(limit + 1, SIEVE_PRIMES))
    second = scan(limit, [])
    assert first == second
    hits, near = first
    tables = (
        ("square_shift_hits.csv", "n,steps_above_floor_root,a,positive_m", hits),
        (
            "near_square_hits.csv",
            "n,reciprocal_exponent,sign_of_displacement,absolute_displacement",
            near,
        ),
    )
    for name, header, rows in tables:
        with Path(name).open("w", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(header.split(","))
            writer.writerows(rows)
    print(f"through n={limit}: {len(hits)} window hits, last at n={hits[-1][0]};")
    print(f"near squares at n in {sorted({row[0] for row in near})}")


if __name__ == "__main__":
    main()
