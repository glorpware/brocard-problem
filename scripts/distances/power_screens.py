"""Python port of edition IX's two prime screens (power_screen.cpp, replay_screen.cpp).

For an odd prime degree d, a prime q > 10^5 can make n! +- q a d-th power with n >= q
only if q is a d-th power residue modulo many small moduli. Both screens search every
integer in (10^5, LIMIT] that passes their conditions and test it for primality:

- primary: parity, the condition modulo d^2, and primes 1 mod d (40 conditions),
  survivors tested by trial division;
- replay: 43 primes 1 mod d with the d-th powers listed directly, survivors tested
  by a Miller-Rabin test that is deterministic far beyond LIMIT.

Writes power_screen.csv and replay_screen.csv with the edition's columns.
Usage: python power_screens.py [--limit N] [--jobs J]
"""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat
from pathlib import Path

DEGREES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
           73, 79, 83, 89, 97)  # fmt: skip
LIMIT = 10**12
FLOOR = 100_000
# Deterministic for every n below 3.3e24 (Sorenson and Webster).
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime_trial(n: int) -> bool:
    """Decide primality by trial division."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    factor = 3
    while factor * factor <= n:
        if n % factor == 0:
            return False
        factor += 2
    return True


def is_prime_miller_rabin(n: int) -> bool:
    """Decide primality by Miller-Rabin with fixed bases."""
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    odd, twos = n - 1, 0
    while odd % 2 == 0:
        odd //= 2
        twos += 1
    for base in BASES:
        x = pow(base, odd, n)
        if x in (1, n - 1):
            continue
        for _ in range(twos - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def count_survivors(
    residues: list[int], step: int, limit: int, tests: list[tuple[int, bytes]]
) -> tuple[int, list[int]]:
    """Walk residues + t*step in (FLOOR, limit]; return candidates and survivors."""
    starts = [
        r if r > FLOOR else r + step * ((FLOOR - r) // step + 1) for r in residues
    ]
    candidates = 0
    survivors: list[int] = []
    shift = 0
    while True:
        current = [x + shift for x in starts if x + shift <= limit]
        if not current:
            return candidates, survivors
        candidates += len(current)
        for modulus, marks in tests:
            current = [x for x in current if marks[x % modulus]]
        survivors += current
        shift += step


def primary(degree: int, limit: int) -> tuple[int, ...]:
    """Return one row of power_screen.csv."""

    def condition(modulus: int, ramified: bool) -> tuple[int, bytes]:
        exponent = degree - 1 if ramified else (modulus - 1) // degree
        marks = bytes(a > 0 and pow(a, exponent, modulus) == 1 for a in range(modulus))
        assert sum(marks) == exponent if not ramified else sum(marks) == degree - 1
        return modulus, marks

    filters = [(2, bytes((0, 1))), condition(degree * degree, True)]
    r = 2 * degree + 1
    while r < FLOOR and len(filters) < 40:
        if is_prime_trial(r):
            filters.append(condition(r, False))
        r += 2 * degree
    filters[1:] = sorted(filters[1:])
    modulus, residues, used = 1, [0], 0
    while used < len(filters) and modulus <= limit // (10 * filters[used][0]):
        m, marks = filters[used]
        used += 1
        allowed = [a for a in range(m) if marks[a]]
        inverse = pow(modulus, -1, m)
        residues = [
            x + modulus * ((a - x) * inverse % m) for x in residues for a in allowed
        ]
        modulus *= m
    candidates, survivors = count_survivors(residues, modulus, limit, filters[used:])
    primes = [x for x in survivors if is_prime_trial(x)]
    return (
        degree,
        len(filters),
        used,
        modulus,
        candidates,
        len(survivors),
        len(primes),
    )


def replay(degree: int, limit: int) -> tuple[int, ...]:
    """Return one row of replay_screen.csv."""
    filters: list[tuple[int, bytes]] = []
    r = 2 * degree + 1
    while r <= FLOOR and len(filters) < 43:
        if is_prime_trial(r):
            image = {pow(a, degree, r) for a in range(1, r)}
            filters.append((r, bytes(a in image for a in range(r))))
        r += 2 * degree
    step, residues, used = 2, [1], 0
    while used < len(filters) and step * filters[used][0] <= limit // 12:
        p, marks = filters[used]
        used += 1
        residues = [
            y for x in residues for y in range(x, x + p * step, step) if marks[y % p]
        ]
        step *= p
    _, survivors = count_survivors(residues, step, limit, filters[used:])
    primes = [x for x in survivors if is_prime_miller_rabin(x)]
    return degree, len(filters), len(survivors), len(primes)


def main() -> None:
    """Run both screens for every degree and write the two tables."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=LIMIT)
    parser.add_argument("--jobs", type=int, default=6)
    arguments = parser.parse_args()
    outputs = (
        (
            "power_screen.csv",
            primary,
            "degree,filters,wheel_factors,wheel_modulus,candidates,"
            "residue_survivors,prime_survivors",
        ),
        (
            "replay_screen.csv",
            replay,
            "degree,filters,residue_survivors,prime_survivors",
        ),
    )
    with ProcessPoolExecutor(max_workers=arguments.jobs) as pool:
        for name, function, header in outputs:
            rows = list(pool.map(function, DEGREES, repeat(arguments.limit)))
            with Path(name).open("w", newline="") as handle:
                writer = csv.writer(handle, lineterminator="\n")
                writer.writerow(header.split(","))
                writer.writerows(rows)
            total = sum(row[-1] for row in rows)
            print(f"{name}: {len(rows)} degrees, {total} primes survive")


if __name__ == "__main__":
    main()
