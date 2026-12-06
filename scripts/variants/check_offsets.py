"""Second implementation of the finite claims about squares near a factorial.

Run in a folder holding local_witnesses.csv, sharp_witnesses.csv and
fixed_shift_atlas.csv (written by the edition's scripts):

    python check_offsets.py

It checks three things without using the edition's code:

* each certificate interval: with the listed prime-power divisors of lo!, the only
  offsets in the window that are squares modulo all of them are ordinary squares
  (claims H1.7 and H1.10);
* for 6 <= n < 2048, the distance from n! down to a square is at least 11n^2/9 and
  the first nonsquare distance up is at least 5n^2 (claim H1.13);
* every solution of n! + A = x^2 for nonsquare |A| <= 5000 (claim H1.19). Completeness
  comes from claim H1.1: an odd prime p with A a nonsquare mod p forces n < p.
"""

# --- Imports --- #
import csv
from collections import defaultdict
from collections.abc import Callable
from pathlib import Path

# --- Configuration --- #
FIRST_INDEX = 6
LAST_INDEX = 2047
ATLAS_RADIUS = 5000


# --- Arithmetic --- #


################################################################
def root(value: int) -> int:
    """Return the integer square root by Newton's iteration."""
    if value < 2:
        return value
    guess = 1 << ((value.bit_length() + 1) // 2)
    while True:
        better = (guess + value // guess) // 2
        if better >= guess:
            return guess
        guess = better


################################################################
def is_square(value: int) -> bool:
    """Return whether the value is the square of an integer."""
    return value >= 0 and root(value) ** 2 == value


################################################################
def factorial_exponent(n: int, p: int) -> int:
    """Return the exponent of the prime p in n! (Legendre's formula)."""
    total = 0
    while n:
        n //= p
        total += n
    return total


# --- Window certificates --- #


################################################################
def check_certificate(path: Path, radius_of: Callable[[int], int]) -> int:
    """Check every interval of a certificate table; return the number of intervals."""
    intervals: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = (int(row["min_index"]), int(row["max_index"]))
            intervals[key].append((int(row["prime"]), int(row["modulus"])))
    expected_start = FIRST_INDEX
    for (low, high), moduli in sorted(intervals.items()):
        assert low == expected_start, (low, expected_start)
        expected_start = high + 1
        radius = radius_of(high)
        survivors: list[int] = list(range(-radius, radius + 1))
        for prime, modulus in moduli:
            assert all(prime % d for d in range(2, root(prime) + 1))
            exponent = 0
            while prime**exponent < modulus:
                exponent += 1
            assert prime**exponent == modulus
            assert exponent <= factorial_exponent(low, prime)
            squares = {x * x % modulus for x in range(modulus)}
            survivors = [a for a in survivors if a % modulus in squares]
        assert survivors == [t * t for t in range(root(radius) + 1)], (low, high)
    assert expected_start == LAST_INDEX + 1
    return len(intervals)


# --- Gaps to actual squares --- #


################################################################
def check_gaps() -> tuple[list[int], list[int]]:
    """Check both gap bounds; return the indices where each is attained."""
    factorial = 1
    below_equal: list[int] = []
    above_equal: list[int] = []
    for n in range(1, LAST_INDEX + 1):
        factorial *= n
        if n < FIRST_INDEX:
            continue
        floor = root(factorial)
        below = factorial - floor**2
        assert 9 * below >= 11 * n * n, n
        if 9 * below == 11 * n * n:
            below_equal.append(n)
        x = floor + 1
        while is_square(x * x - factorial):
            x += 1
        above = x * x - factorial
        assert above >= 5 * n * n, n
        if above == 5 * n * n:
            above_equal.append(n)
    return below_equal, above_equal


# --- Fixed shifts --- #


################################################################
def blocking_prime(offset: int) -> int:
    """Return the least odd prime modulo which the offset is not a square."""
    p = 3
    while True:
        prime = all(p % d for d in range(3, root(p) + 1, 2))
        if prime and pow(offset % p, (p - 1) // 2, p) == p - 1:
            return p
        p += 2


################################################################
def search_shifts() -> tuple[list[tuple[int, int, int]], int]:
    """Return every (A, n, x) with n! + A = x^2, and the largest prime needed."""
    found: list[tuple[int, int, int]] = []
    largest = 3
    for offset in range(-ATLAS_RADIUS, ATLAS_RADIUS + 1):
        if is_square(offset):
            continue
        prime = blocking_prime(offset)
        largest = max(largest, prime)
        factorial = 1
        for n in range(1, prime):
            factorial *= n
            if is_square(factorial + offset):
                found.append((offset, n, root(factorial + offset)))
    return found, largest


# --- Entry point --- #


################################################################
def main() -> int:
    """Run the three checks and print what they cover."""
    plain = check_certificate(Path("local_witnesses.csv"), lambda high: high * high)
    sharp = check_certificate(
        Path("sharp_witnesses.csv"), lambda high: (119 * high * high - 1) // 100
    )
    print(f"certificates: {plain} intervals of radius n^2, {sharp} of radius 1.19 n^2")
    below, above = check_gaps()
    print(f"gaps hold to {LAST_INDEX}; equality below at {below}, above at {above}")
    found, largest = search_shifts()
    with Path("fixed_shift_atlas.csv").open(newline="") as handle:
        atlas = [
            (int(row["offset"]), int(row["n"]), int(row["root"]))
            for row in csv.DictReader(handle)
        ]
    assert sorted(found) == sorted(atlas)
    print(
        f"shifts |A| <= {ATLAS_RADIUS}: {len(found)} solutions, equal to the atlas;"
        f" largest blocking prime {largest}, largest n {max(n for _, n, _ in found)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
