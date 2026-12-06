"""Second method for the prime-shift scan of claim K3.7, from the other endpoint.

    python reverse_scan.py

Python port of edition VIII's reverse_band.cpp. For odd q, (2q-1)!/q equals
((q-1)!)^2 modulo q^2, which Wilson's theorem turns into -2(q-1)! - 1. Walking n
downwards, the product of the factors above n is compared with that value, so no
division is needed. The result must equal prime_band.csv.
"""

# --- Imports --- #
import csv
from pathlib import Path

# --- Configuration --- #
LIMIT = 100_000
FIRST_INDEX = 8


################################################################
def scan(limit: int) -> set[tuple[int, int]]:
    """Return (n, shift) with shift = +-q and q^3 dividing n! + shift."""
    primes = [2]
    found = set()
    for q in range(3, limit + 1, 2):
        composite = False
        for r in primes:
            if r * r > q:
                break
            if q % r == 0:
                composite = True
                break
        if composite:
            continue
        primes.append(q)
        modulus = q * q
        half = 1
        for j in range(1, (q - 1) // 2 + 1):
            half = half * j * (q - j) % modulus
        assert (half + 1) % q == 0
        endpoint = -(2 * half + 1) % modulus
        opposite = modulus - endpoint
        suffix = 1
        for n in range(2 * q - 1, q - 1, -1):
            if suffix in (endpoint, opposite) and FIRST_INDEX <= n <= limit:
                found.add((n, -q if suffix == endpoint else q))
            suffix = suffix * n % modulus
    return found


################################################################
def main() -> None:
    """Compare with the forward scan."""
    with Path("prime_band.csv").open(newline="") as file:
        rows = {(int(r["index"]), int(r["shift"])) for r in csv.DictReader(file)}
    assert scan(LIMIT) == rows
    print(f"n <= {LIMIT}: both directions give the same {len(rows)} pairs")


if __name__ == "__main__":
    main()
