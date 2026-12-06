"""Primes up to 10^6 whose Wilson quotient is 0 or 1 modulo p (claim J4.8).

    python wilson_residues.py

Writes wilson_small.csv. The Wilson quotient is ((p-1)! + 1)/p. A remainder tree
finds (p-1)! modulo p^2 for every prime at once. This is a standard-library port of
edition VII's wilson_small.cpp, which needed the GMP library.
"""

# --- Imports --- #
import csv
import itertools
import math
from pathlib import Path

# --- Configuration --- #
LIMIT = 1_000_000


################################################################
def primes_up_to(limit: int) -> list[int]:
    """Return the primes up to limit by a sieve."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = bytes(2)
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


################################################################
def special_primes(limit: int) -> list[tuple[int, int]]:
    """Return (p, w) for primes p <= limit with Wilson residue w equal to 0 or 1."""
    primes = primes_up_to(limit)
    # Leaf i holds the factors from p_i up to the next prime, and the modulus p_i^2.
    products = [math.prod(range(p, q)) for p, q in itertools.pairwise(primes)] + [1]
    levels = [(products, [p * p for p in primes])]
    while len(levels[-1][1]) > 1:
        values, moduli = levels[-1]
        paired = range(0, len(moduli), 2)
        levels.append(
            (
                [math.prod(values[i : i + 2]) for i in paired],
                [math.prod(moduli[i : i + 2]) for i in paired],
            )
        )
    # remainders[i] is the product of every factor left of node i, modulo node i.
    remainders = [1]
    for values, moduli in reversed(levels[:-1]):
        below = []
        for i, modulus in enumerate(moduli):
            before = remainders[i // 2] % modulus
            if i % 2:
                before = before * (values[i - 1] % modulus) % modulus
            below.append(before)
        remainders = below
    found = []
    for p, remainder in zip(primes, remainders, strict=True):
        # remainder is (p-1)! mod p^2, and Wilson's theorem makes p divide it plus 1.
        quotient = ((remainder + 1) % (p * p)) // p
        if quotient in (0, 1):
            found.append((p, quotient))
    return found


################################################################
def main() -> None:
    """Write the primes found."""
    with Path("wilson_small.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\r\n")
        writer.writerow(["prime", "wilson_residue"])
        writer.writerows(special_primes(LIMIT))


if __name__ == "__main__":
    main()
