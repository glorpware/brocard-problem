"""Claim B7.6: check every half-factorial certificate by computing n! mod p directly.

Port of the conversation's C++ verifier (edition III, `verify_certificates.cpp`). It
uses no reflection identity: for each prime it multiplies 1, 2, ..., n modulo p and
applies Euler's criterion to n! + 1.

    uv run python scripts/modular/verify_half.py DATABASE
"""

# --- Imports --- #
import argparse
import sqlite3
from collections import defaultdict
from math import isqrt
from pathlib import Path

# --- Checking --- #


################################################################
def is_prime(number: int) -> bool:
    """Decide primality by trial division."""
    if number < 2 or (number % 2 == 0 and number != 2):
        return False
    return all(number % divisor for divisor in range(3, isqrt(number) + 1, 2))


################################################################
def verify(certificates: list[tuple[int, int]]) -> int:
    """Check each (n, p) pair; return the number of distinct n. Raise on a failure."""
    if len(set(certificates)) != len(certificates):
        raise ValueError("duplicated certificate")
    wanted: defaultdict[int, set[int]] = defaultdict(set)
    for n, p in certificates:
        if not (0 <= n < p and p > 2):
            raise ValueError(f"invalid certificate {(n, p)}")
        wanted[p].add(n)
    for p, indices in wanted.items():
        if not is_prime(p):
            raise ValueError(f"{p} is not prime")
        residue, last = 1, 1
        for n in sorted(indices):
            for factor in range(last + 1, n + 1):
                residue = residue * factor % p
            last = max(last, n)
            if pow(residue + 1, (p - 1) // 2, p) != p - 1:
                raise ValueError(f"{n}! + 1 is not a nonresidue modulo {p}")
    return len({n for n, _ in certificates})


################################################################
def main(argv: list[str] | None = None) -> int:
    """Read the table `certificates` of a dataset and check it."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    arguments = parser.parse_args(argv)
    uri = f"{arguments.database.resolve().as_uri()}?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
    rows = connection.execute("SELECT n, p FROM certificates").fetchall()
    connection.close()
    indices = verify(rows)
    print(f"Verified {len(rows)} certificates at {indices} distinct indices.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
