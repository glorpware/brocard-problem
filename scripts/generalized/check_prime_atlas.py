"""Second implementation of the prime-shift atlas (claim J4.7).

    python check_prime_atlas.py

Reads prime_atlas.csv and searches again, for every prime p <= 1000, for all n!+p =
m^k with m >= 2 and k >= 2. Completeness uses two proved facts: n < 2p (claim J4.1)
and every prime factor of m exceeds n/2 (claim J4.2). Exponents are filtered with
witness primes above 20000, disjoint from the ones the edition's program uses, and
survivors are tested with a bisection root. No GMP library is used.
"""

# --- Imports --- #
import csv
import math
from functools import cache
from pathlib import Path

# --- Configuration --- #
LARGEST_SHIFT = 1000
WITNESS_FLOOR = 20_000
WITNESSES = 4


################################################################
def is_prime(n: int) -> bool:
    """Trial division."""
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


################################################################
@cache
def witnesses(q: int) -> tuple[int, ...]:
    """Primes l = 1 mod q above the floor, where q-th powers are a proper subgroup."""
    found: list[int] = []
    candidate = (WITNESS_FLOOR // q + 1) * q + 1
    while len(found) < WITNESSES:
        if is_prime(candidate):
            found.append(candidate)
        candidate += q
    return tuple(found)


################################################################
def exact_root(value: int, k: int) -> int | None:
    """Return m with m^k == value, or None, by bisection."""
    low, high = 1, 1 << (value.bit_length() // k + 1)
    while low <= high:
        middle = (low + high) // 2
        power = middle**k
        if power == value:
            return middle
        if power < value:
            low = middle + 1
        else:
            high = middle - 1
    return None


################################################################
def search(largest: int) -> set[tuple[int, int, int, int]]:
    """Return every (n, p, m, k) with p <= largest."""
    shifts = [p for p in range(2, largest + 1) if is_prime(p)]
    exponents = [q for q in range(2, 4 * largest + 40) if is_prime(q)]
    found: set[tuple[int, int, int, int]] = set()
    factorial = 1
    for n in range(2 * shifts[-1]):
        factorial *= max(n, 1)
        live = [p for p in shifts if n < 2 * p]
        smallest = max(2, n // 2 + 1)
        top = factorial + largest
        for q in exponents:
            if smallest**q > top:
                break
            survivors = live
            for ell in witnesses(q):
                remainder = factorial % ell
                step = (ell - 1) // q
                survivors = [
                    p
                    for p in survivors
                    if (value := (remainder + p) % ell) == 0
                    or pow(value, step, ell) == 1
                ]
                if not survivors:
                    break
            for p in survivors:
                value = factorial + p
                if exact_root(value, q) is None:
                    continue
                for k in range(2, value.bit_length()):
                    root = exact_root(value, k)
                    if root is not None:
                        found.add((n, p, root, k))
    return found


################################################################
def main() -> None:
    """Compare with the edition's table."""
    with Path("prime_atlas.csv").open(newline="") as file:
        rows = [
            (int(r["n"]), int(r["p"]), int(r["positive_base"]), int(r["exponent"]))
            for r in csv.DictReader(file)
        ]
    found = search(LARGEST_SHIFT)
    assert len(rows) == len(found)
    assert set(rows) == found
    pairs = {row[:2] for row in found}
    print(
        f"{len(found)} representations, {len(pairs)} pairs (n, p), "
        f"largest n = {max(row[0] for row in found)}"
    )


if __name__ == "__main__":
    main()
