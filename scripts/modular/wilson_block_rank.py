"""Certify independence of consecutive Wilson squareclasses in two exact ways."""

import argparse
import sys
from math import factorial, gcd, isqrt, prod
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bounded_witnesses import jacobi, sieve_primes


def wilson_factors(start: int, length: int) -> tuple[list[int], list[int]]:
    """Return the shifted factorials and the Wilson constants in a block."""
    shifted = []
    classes = []
    tail = factorial(start - 1)
    for j in range(start, start + length):
        tail *= j
        factor = tail - (-1) ** j
        shifted.append(factor)
        classes.append(tail * factor)
    return shifted, classes


def private_rank(start: int, shifted: list[int], classes: list[int]) -> tuple[int, int]:
    """Use private odd factors, then enumerate a small residual squareclass group."""
    common_product = factorial(start + len(shifted) - 1) * prod(shifted)
    residual = []
    for factor, value in zip(shifted, classes, strict=True):
        outside = common_product // factor
        private = factor
        overlap = gcd(private, outside)
        while overlap > 1:
            private //= overlap
            overlap = gcd(private, outside)
        if isqrt(private) ** 2 == private:
            residual.append(value)
    count = len(shifted) - len(residual)
    if len(residual) > 10:
        return count, count
    # Each selected private prime forces its row out of every square relation.
    products = [1]
    for value in residual:
        products.extend([item * value for item in products])
    relations = sum(isqrt(item) ** 2 == item for item in products)
    return count, len(shifted) - (relations.bit_length() - 1)


def prime_rank(classes: list[int], limit: int) -> tuple[int, int]:
    """Compute a rank lower bound from independent prime-character columns."""
    pivots: dict[int, int] = {}
    last_prime = 0
    for p in sieve_primes(limit):
        if p == 2 or any(value % p == 0 for value in classes):
            continue
        column = sum(1 << i for i, value in enumerate(classes) if jacobi(value, p) < 0)
        while column:
            pivot = column.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = column
                last_prime = p
                break
            column ^= pivots[pivot]
        if len(pivots) == len(classes):
            break
    return len(pivots), last_prime


def main() -> None:
    """Print independently certified lower bounds on the rational squareclass rank."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=32)
    parser.add_argument("--length", type=int, default=224)
    parser.add_argument("--prime-limit", type=int, default=100_000)
    args = parser.parse_args()
    if args.start < 2 or args.length < 1 or args.prime_limit < 3:
        parser.error("use start ≥ 2, length ≥ 1 and prime-limit ≥ 3")
    factors, classes = wilson_factors(args.start, args.length)
    private, exact_rank = private_rank(args.start, factors, classes)
    rank, last = prime_rank(classes, args.prime_limit)
    print(f"j={args.start}..{args.start + args.length - 1}, rows={args.length}")
    print(f"rows with private odd-exponent primes={private}")
    print(f"gcd and integer-square rank lower bound={exact_rank}")
    print(f"prime-character rank lower bound={rank}, last pivot prime={last}")


if __name__ == "__main__":
    main()
