"""Claim B5.4: the quadratic-character matrix for the factors of n!/4.

For each n the two consecutive factors a, b = a + 1 of n!/4 would split its complete
prime-power blocks. The quadratic characters give a linear system over F2 that every
such split satisfies (claim B5.1). This script builds the system, computes its rank,
and, when the kernel is small, enumerates it and tests the congruences exactly.

Run from the repository root:
    uv run python scripts/modular/character_sieve.py --limit 500 --output FILE.sqlite3
"""

# --- Imports --- #
import argparse
import math
import shlex
import sys
from collections.abc import Callable
from functools import cache, partial
from pathlib import Path

from brocard_tools.datasets import write_dataset
from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #
# Below this n every assignment of blocks is tried, to test that no true split is lost.
BRUTE_FORCE_LIMIT = 35
COLUMNS = (
    ("n", "INTEGER PRIMARY KEY"),
    ("blocks", "INTEGER"),
    ("rank", "INTEGER"),
    ("nullity", "INTEGER"),
    ("prime_congruence_pass", "INTEGER"),
    ("full_congruence_pass", "INTEGER"),
    ("exact_square", "INTEGER"),
)

Blocks = list[tuple[int, int]]


# --- The matrix --- #


################################################################
def blocks_of(n: int, primes: list[int]) -> Blocks:
    """Return the (prime, exponent) blocks of n!/4."""
    pairs = (
        (p, factorial_valuation(n, p) - (2 if p == 2 else 0)) for p in primes if p <= n
    )
    return [(p, e) for p, e in pairs if e > 0]


################################################################
@cache
def legendre_bit(q: int, p: int) -> int:
    """Return 0 if q is a square modulo the odd prime p, else 1; p must not divide q."""
    value = pow(q % p, (p - 1) // 2, p)
    if value not in (1, p - 1):
        raise ValueError(f"{p} divides {q}")
    return int(value == p - 1)


################################################################
def character_row(
    blocks: Blocks, i: int, character: Callable[[int], int], minus_one: int
) -> int:
    """Return one row as a bit mask over the blocks, for the character at block `i`."""
    row = 0
    for j, (q, e) in enumerate(blocks):
        if i != j and e % 2 and character(q):
            row |= 1 << j
    diagonal = (row.bit_count() & 1) ^ minus_one
    return row | (diagonal << i)


################################################################
def character_rows(blocks: Blocks) -> list[int]:
    """Return all rows: Legendre symbols at odd primes, characters mod 4 and 8 at 2."""
    rows: list[int] = []
    for i, (p, e) in enumerate(blocks):
        if p != 2:
            symbol = partial(legendre_bit, p=p)
            rows.append(character_row(blocks, i, symbol, int(p % 4 == 3)))
            continue
        if e >= 2:
            rows.append(character_row(blocks, i, lambda q: int(q % 4 == 3), 1))
        if e >= 3:
            rows.append(character_row(blocks, i, lambda q: int(q % 8 in (3, 5)), 0))
    return rows


################################################################
def kernel_basis(rows: list[int], width: int) -> tuple[int, list[int]]:
    """Return the rank over F2 and a basis of the kernel, both as bit masks."""
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            top = row.bit_length() - 1
            if top not in pivots:
                pivots[top] = row
                break
            row ^= pivots[top]
    basis: list[int] = []
    for free in range(width):
        if free in pivots:
            continue
        vector = 1 << free
        for top, row in sorted(pivots.items()):
            if (row & vector).bit_count() & 1:
                vector ^= 1 << top
        if any((row & vector).bit_count() & 1 for row in rows):
            raise AssertionError("kernel vector fails a row")
        basis.append(vector)
    return len(pivots), basis


# --- Testing assignments --- #


################################################################
def factor_pair(blocks: Blocks, mask: int, quarter: int) -> tuple[int, int]:
    """Return (a, b) where b is the product of the blocks selected by `mask`."""
    b = math.prod(p**e for j, (p, e) in enumerate(blocks) if (mask >> j) & 1)
    return quarter // b, b


################################################################
def enumerate_kernel(
    blocks: Blocks, basis: list[int], quarter: int
) -> tuple[int, list[int]]:
    """Count nonzero kernel vectors passing the prime congruences; return the solutions.

    The zero vector is skipped: it is the reversed pair (n!/4, 1).
    """
    vectors = [0]
    for generator in basis:
        vectors += [vector ^ generator for vector in vectors]
    prime_pass = 0
    solutions: list[int] = []
    for vector in vectors[1:]:
        a, b = factor_pair(blocks, vector, quarter)
        if all((b - a - 1) % p == 0 for p, _ in blocks):
            prime_pass += 1
        if (b - a - 1) % quarter == 0:
            if b != a + 1:
                raise AssertionError("full congruence without adjacency")
            solutions.append(a + b)
    return prime_pass, solutions


################################################################
def check_no_split_is_lost(blocks: Blocks, rows: list[int], quarter: int) -> None:
    """Try every assignment: each one passing the full modulus lies in the kernel."""
    for mask in range(1 << len(blocks)):
        a, b = factor_pair(blocks, mask, quarter)
        if (b - a - 1) % quarter == 0 and any(
            (row & mask).bit_count() % 2 for row in rows
        ):
            raise AssertionError("a true split fails a character row")


# --- Running --- #


################################################################
def result_row(n: int, primes: list[int], enum_nullity: int) -> tuple[int | None, ...]:
    """Compute one row of the table for n."""
    blocks = blocks_of(n, primes)
    quarter = math.prod(p**e for p, e in blocks)
    if 4 * quarter != math.factorial(n):
        raise AssertionError("blocks do not multiply to n!/4")
    rows = character_rows(blocks)
    rank, basis = kernel_basis(rows, len(blocks))
    root = math.isqrt(4 * quarter + 1)
    exact = root * root == 4 * quarter + 1
    prime_pass: int | None = None
    full_pass: int | None = None
    if len(basis) <= enum_nullity:
        prime_pass, solutions = enumerate_kernel(blocks, basis, quarter)
        full_pass = len(solutions)
        if solutions != ([root] if exact else []):
            raise AssertionError(f"kernel search disagrees with the square test at {n}")
    if n <= BRUTE_FORCE_LIMIT:
        check_no_split_is_lost(blocks, rows, quarter)
    return n, len(blocks), rank, len(basis), prime_pass, full_pass, int(exact)


################################################################
def main(argv: list[str] | None = None) -> int:
    """Run the sieve for 4 <= n <= limit and write the dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--enum-nullity", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args(argv)
    if arguments.limit < 4 or arguments.enum_nullity < 0:
        parser.error("--limit must be at least 4 and --enum-nullity at least 0")
    primes = primes_up_to(arguments.limit)
    rows = [
        result_row(n, primes, arguments.enum_nullity)
        for n in range(4, arguments.limit + 1)
    ]
    command = shlex.join(sys.argv[1:] if argv is None else argv)
    write_dataset(
        arguments.output,
        COLUMNS,
        rows,
        {"script": "scripts/modular/character_sieve.py", "arguments": command},
    )
    print("full rank (excluded):", [row[0] for row in rows if row[3] == 0])
    print("kernel enumerated:", sum(row[4] is not None for row in rows))
    print("squares:", [row[0] for row in rows if row[6]])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
