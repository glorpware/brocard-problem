"""Second method for claim J4.8, without a remainder tree.

    python check_wilson.py

Primes are taken in blocks. For each block the exact factorial below its first prime
is reduced modulo the product of the block's p^2, and the factors are then multiplied
in one at a time. The result must equal wilson_small.csv.
"""

# --- Imports --- #
import csv
import math
from pathlib import Path

# --- Configuration --- #
LIMIT = 1_000_000
BLOCK = 1000


################################################################
def primes_by_trial(limit: int) -> list[int]:
    """Return the primes up to limit by trial division with the primes found so far."""
    found: list[int] = []
    for n in range(2, limit + 1):
        root = math.isqrt(n)
        for p in found:
            if p > root:
                found.append(n)
                break
            if n % p == 0:
                break
        else:
            found.append(n)
    return found


################################################################
def special_primes(limit: int, block: int) -> list[tuple[int, int]]:
    """Return (p, w) for primes p <= limit with Wilson residue w equal to 0 or 1."""
    primes = primes_by_trial(limit)
    exact, reached = 1, 1  # exact == (reached - 1)!
    found = []
    for start in range(0, len(primes), block):
        group = primes[start : start + block]
        exact *= math.prod(range(reached, group[0]))
        reached = group[0]
        modulus = math.prod(p * p for p in group)
        running, factor = exact % modulus, reached
        for p in group:
            while factor < p:
                running = running * factor % modulus
                factor += 1
            quotient = ((running + 1) % (p * p)) // p
            if quotient in (0, 1):
                found.append((p, quotient))
    return found


################################################################
def main() -> None:
    """Compare with the remainder tree's table."""
    with Path("wilson_small.csv").open(newline="") as file:
        rows = [
            (int(row["prime"]), int(row["wilson_residue"]))
            for row in csv.DictReader(file)
        ]
    assert special_primes(LIMIT, BLOCK) == rows
    print(f"p <= {LIMIT}: the two methods agree on {rows}")


if __name__ == "__main__":
    main()
