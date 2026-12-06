"""Finite parts of the cube-distance claims, written independently of the edition.

1. 7 <= n <= 1237: the distance from n! to the nearest cube is at least 127n/7,
   with equality only at n = 7.
2. n < 100: the solutions of |m^3 - n!| <= 100n/49 with |m| >= 2.
3. Primes q < 10^8: those passing the cubic residue tests of the geometric proof.
   Run twice: prime by prime with tables of cubes, and again by striking whole
   residue classes out of a table of primes.

Writes cube_checks.csv. Usage: python cube_checks.py [prime_limit]
"""

import csv
import sys
from collections.abc import Callable, Iterator
from math import isqrt
from pathlib import Path

SLOPE_THROUGH = 1237
SMALL_THROUGH = 99
PRIME_LIMIT = 10**8
TEST_PRIME_LIMIT = 1000


def cube_root(value: int) -> int:
    """Return the floor of the cube root of a non-negative integer, bit by bit."""
    root = 0
    for bit in range((value.bit_length() + 2) // 3, -1, -1):
        trial = root | (1 << bit)
        if trial * trial * trial <= value:
            root = trial
    return root


def slope_equalities(through: int) -> list[tuple[int, int]]:
    """Check 7 * distance >= 127 * n and return the (n, m) with equality."""
    equal = []
    factorial = 720
    for n in range(7, through + 1):
        factorial *= n
        low = cube_root(factorial)
        for base in (low, low + 1):
            gap = abs(factorial - base**3)
            assert 7 * gap >= 127 * n, (n, base, gap)
            if 7 * gap == 127 * n:
                equal.append((n, base))
    return equal


def small_solutions(through: int) -> list[tuple[int, int, int]]:
    """Return (n, m, m^3 - n!) with 49|m^3 - n!| <= 100n and |m| >= 2."""
    found = []
    factorial = 1
    for n in range(through + 1):
        factorial *= max(n, 1)
        reach = 100 * n // 49
        root = cube_root(factorial)
        # All cubes within reach of n! lie within this many steps of the root.
        spread = reach + 2
        for m in range(root - spread, root + spread + 1):
            if abs(m) >= 2 and abs(m**3 - factorial) <= reach:
                found.append((n, m, m**3 - factorial))
        if n < 12:
            for m in range(-2, -(reach + 3), -1):
                if abs(m**3 - factorial) <= reach:
                    found.append((n, m, m**3 - factorial))
    return sorted(set(found))


def odd_sieve(limit: int) -> bytearray:
    """Return flags with flags[i] true when 2i + 1 is prime, for 2i + 1 < limit."""
    flags = bytearray([1]) * (limit // 2)
    flags[0] = 0
    for i in range(1, (isqrt(limit) + 1) // 2):
        if flags[i]:
            step = 2 * i + 1
            start = 2 * i * (i + 1)
            flags[start::step] = bytes(len(range(start, len(flags), step)))
    return flags


def primes_below(limit: int) -> Iterator[int]:
    """Yield the primes below the limit."""
    yield 2
    flags = odd_sieve(limit)
    for i, flag in enumerate(flags):
        if flag:
            yield 2 * i + 1


def auxiliary_primes() -> list[int]:
    """Return the primes 1 mod 3 below the test limit."""
    return [p for p in primes_below(TEST_PRIME_LIMIT) if p % 3 == 1]


def screen(limit: int, passes: Callable[[int, int], bool]) -> tuple[int, list[int]]:
    """Return the prime count and the primes passing every applicable test."""
    tests = auxiliary_primes()
    count = 0
    survivors = []
    for q in primes_below(limit):
        count += 1
        lower = (49 * q + 99) // 100
        if lower >= 6 and q % 9 not in (1, 8):
            continue
        for p in tests:
            if p > lower or p >= q:
                survivors.append(q)
                break
            if not passes(q, p):
                break
        else:
            survivors.append(q)
    return count, survivors


def table_screen(limit: int) -> tuple[int, list[int]]:
    """Screen using the set of cubes modulo each auxiliary prime."""
    cubes = {p: {pow(a, 3, p) for a in range(p)} for p in auxiliary_primes()}
    return screen(limit, lambda q, p: q % p in cubes[p])


def sieve_screen(limit: int) -> tuple[int, list[int]]:
    """Screen by striking out whole residue classes from a table of the primes."""
    flags = bytearray([1]) * limit
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes(len(range(p * p, limit, p)))
    count = flags.count(1)

    def strike(first: int, modulus: int, residue: int) -> None:
        start = first + (residue - first) % modulus
        flags[start::modulus] = bytes(len(range(start, limit, modulus)))

    # The test mod 9 applies once ceil(49q/100) >= 6, the test mod p once
    # ceil(49q/100) >= p and q > p.
    for residue in range(9):
        if residue not in (1, 8):
            strike(500 // 49 + 1, 9, residue)
    for p in auxiliary_primes():
        first = max(100 * (p - 1) // 49 + 1, p + 1)
        cubes = {pow(a, 3, p) for a in range(1, p)}
        for residue in range(p):
            if residue not in cubes:
                strike(first, p, residue)
    survivors = []
    position = flags.find(1)
    while position >= 0:
        survivors.append(position)
        position = flags.find(1, position + 1)
    return count, survivors


def main() -> None:
    """Run the three checks and write their results."""
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else PRIME_LIMIT
    equal = slope_equalities(SLOPE_THROUGH)
    assert equal == [(7, 17)], equal
    small = small_solutions(SMALL_THROUGH)
    assert small == [(3, 2, 2), (4, 3, 3), (5, 5, 5), (6, 9, 9)], small
    first = table_screen(limit)
    second = sieve_screen(limit)
    assert first == second, (first, second)
    assert first[1] == [2, 3, 5, 7], first
    rows = [
        ("check", "range", "result"),
        ("equality in 7D >= 127n", f"7<=n<={SLOPE_THROUGH}", "n=7 m=17"),
        ("solutions within 100n/49", f"n<={SMALL_THROUGH}", str(small)),
        ("primes screened", f"q<{limit}", str(first[0])),
        ("primes passing the cubic tests", f"q<{limit}", "2 3 5 7"),
    ]
    with Path("cube_checks.csv").open("w", newline="") as handle:
        csv.writer(handle, lineterminator="\n").writerows(rows)
    for row in rows[1:]:
        print(*row, sep=" | ")


if __name__ == "__main__":
    main()
