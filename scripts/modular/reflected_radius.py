"""Verify the all-prime bounded-radius obstruction by recursive prime proofs.

The default path uses only standard-library integer operations on a compact
certificate. Pass --gnu to check the factorizations independently with GNU
factor. No primality assertions from the certificate generator are trusted.
"""

import argparse
import json
import subprocess
from collections import Counter
from math import factorial, prod
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "docs/data/u-reflected-radius.json"
LIMIT = 26


def checked_primes(records: dict[str, list[object]]) -> set[int]:
    """Prove each listed q prime by forcing order q-1 in the unit group."""
    primes = {2}
    for q in sorted(map(int, records)):
        generator, factors = records[str(q)]
        if not isinstance(generator, int) or not isinstance(factors, list):
            raise ValueError("invalid certificate")
        if not (q > 2 and set(factors) <= primes and prod(factors) == q - 1):
            raise ValueError(f"incomplete certificate for {q}")
        if pow(generator, q - 1, q) != 1 or any(
            pow(generator, (q - 1) // f, q) == 1 for f in set(factors)
        ):
            raise ValueError(f"order check failed for {q}")
        primes.add(q)
    return primes


def independent_factors(r: int) -> list[int]:
    """Rebuild L by a factorial quotient; split the difference of squares."""
    odd = factorial(2 * r) // (2**r * factorial(r))
    inputs = [odd**2 + 4**r] if r % 2 else [abs(odd - 2**r), odd + 2**r]
    factors: list[int] = []
    for number in inputs:
        row = subprocess.check_output(["factor", str(number)], text=True, timeout=60)
        factors.extend(map(int, row.split(":")[1].split()))
    return sorted(factors)


def verify(path: Path, *, gnu: bool) -> None:
    """Check every candidate square divisor and both possible endpoint hits."""
    data = json.loads(path.read_text(encoding="utf-8"))
    primes = checked_primes(data["pratt"])
    rows: list[list[int]] = data["radius_factors"]
    if len(rows) != LIMIT:
        raise ValueError("incomplete radius range")
    odd = 1
    repeated = []
    for r, factors in enumerate(rows, 1):
        odd *= 2 * r - 1
        if not set(factors) <= primes or prod(factors) != abs(odd**2 - (-4) ** r):
            raise ValueError(f"invalid prime decomposition at {r}")
        if gnu and independent_factors(r) != sorted(factors):
            raise ValueError(f"independent factor mismatch at {r}")
        for p, multiplicity in Counter(factors).items():
            if multiplicity < 2:
                continue
            a = (p - 1) // 2 - r
            b = (p - 1) // 2 + r
            if a < 1 or a % 2 == 0:
                raise ValueError("unexpected inadmissible square divisor")
            low = (factorial(a) + 1) % p
            high = (prod(range(b, 0, -1)) + 1) % p
            if not low or not high:
                raise ValueError("a singular candidate remains")
            repeated.append((r, p, a, b, low, high))
    print(f"Verified radii 1..{LIMIT}; {len(primes) - 1} order certificates.")
    print("Repeated factors (r, p, a, b, F_a mod p, F_b mod p):", repeated)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gnu", action="store_true", help="also use GNU factor")
    verify(DATA, gnu=parser.parse_args().gnu)
