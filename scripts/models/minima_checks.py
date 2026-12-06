"""Least m >= 2 with n! | m^2 - 1, and the least with (m^2-1)/n! coprime to n!.

Edition XI's records.py (imported) finds both by merging sorted subset sums. This file
checks every row of its records.csv independently: it splits the prime powers of n!/2
into two coprime halves, lists the roots of 1 modulo each, and enumerates every root up
to the claimed exact root. Edition XI's SymPy checks are replaced by this.

Reads records.csv; writes minima_checks.csv.
"""

import csv
import importlib
from bisect import bisect_left, bisect_right
from math import factorial, gcd
from pathlib import Path

INDICES = [*range(4, 121), 125, 130, 135, 140, 145, 150]


def blocks_of_half_factorial(n: int) -> list[int]:
    """The maximal prime powers of n!/2."""
    found = []
    for p in range(2, n + 1):
        if any(p % q == 0 for q in range(2, p)):
            continue
        exponent, rest = 0, n
        while rest:
            rest //= p
            exponent += rest
        if p == 2:
            exponent -= 1
        found.append(p**exponent)
    return found


def signs(blocks: list[int]) -> tuple[int, list[int]]:
    """The modulus and every residue that is +1 or -1 modulo each block."""
    modulus, values = 1, [0]
    for block in blocks:
        inverse = pow(modulus, -1, block)
        values = [
            u + modulus * ((sign - u) * inverse % block)
            for u in values
            for sign in (1, -1)
        ]
        modulus *= block
    return modulus, values


def roots_up_to(n: int, limit: int) -> list[int]:
    """All m in [2, limit] with m = +-1 modulo every block of n!/2."""
    blocks = blocks_of_half_factorial(n)
    a, left = signs(blocks[::2])
    b, right = signs(blocks[1::2])
    assert a * b == factorial(n) // 2
    inverse = pow(a, -1, b)
    keys = sorted(r * inverse % b for r in right)
    found = []
    for u in left:
        if u > limit:
            continue
        top = (limit - u) // a
        assert top < b
        start = u * inverse % b
        for low, high in ((start, min(start + top, b - 1)), (0, start + top - b)):
            if high >= low:
                for z in keys[bisect_left(keys, low) : bisect_right(keys, high)]:
                    found.append(u + a * ((z - start) % b))
    return sorted(m for m in found if m >= 2)


def main() -> None:
    """Certify each row and compare with the edition's own enumeration."""
    records = importlib.import_module("records")
    with Path("records.csv").open(newline="") as handle:
        rows = [tuple(map(int, row.values())) for row in csv.DictReader(handle)]
    assert [row[0] for row in rows] == INDICES
    for row in rows:
        n, first, multiplier, exact, exact_multiplier, rank = row
        value = factorial(n)
        assert records.record(n) == row, n
        roots = roots_up_to(n, exact)
        assert (roots[0], roots[-1], len(roots)) == (first, exact, rank), n
        quotients = [(m * m - 1) // value for m in roots]
        assert all((m * m - 1) % value == 0 for m in roots), n
        assert (quotients[0], quotients[-1]) == (multiplier, exact_multiplier), n
        coprime = [
            m for m, q in zip(roots, quotients, strict=True) if gcd(q, value) == 1
        ]
        assert coprime == [exact], n
    records.check_density()
    unit = [row[0] for row in rows if row[2] == 1]
    assert unit == [4, 5, 7]
    with Path("minima_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("n", "first_multiplier_digits", "exact_multiplier_digits"))
        writer.writerows((r[0], len(str(r[2])), len(str(r[4]))) for r in rows)
    print(f"{len(rows)} indices up to {INDICES[-1]} certified; multiplier 1 at {unit}")


if __name__ == "__main__":
    main()
