"""Prime shifts q <= n < 2q whose cube divides n! +- q (claim K3.7).

    python band_scan.py

Writes prime_band.csv (8 <= n <= 100000). Python port of edition VIII's forward
C++ scan prime_band.cpp: reduce n!/q modulo q^2 and compare with -1 and +1.
"""

# --- Imports --- #
import csv
import math
from pathlib import Path

# --- Configuration --- #
LIMIT = 100_000
FIRST_INDEX = 8


################################################################
def scan(limit: int) -> list[tuple[int, int]]:
    """Return (n, shift) with shift = +-q and q^3 dividing n! + shift."""
    flags = bytearray([1]) * (limit + 1)
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((limit - p * p) // p + 1)
    found = []
    for q in range(2, limit + 1):
        if not flags[q]:
            continue
        modulus = q * q
        # reduced is n!/q modulo q^2, starting at n = q with (q-1)!.
        reduced = 1
        for i in range(2, q):
            reduced = reduced * i % modulus
        minus_one = modulus - 1
        for n in range(q, min(limit, 2 * q - 1) + 1):
            if n > q:
                reduced = reduced * n % modulus
            if reduced in (1, minus_one) and n >= FIRST_INDEX:
                found.append((n, -q if reduced == 1 else q))
    return found


################################################################
def main() -> None:
    """Write the candidate pairs."""
    with Path("prime_band.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["index", "shift"])
        writer.writerows(scan(LIMIT))


if __name__ == "__main__":
    main()
