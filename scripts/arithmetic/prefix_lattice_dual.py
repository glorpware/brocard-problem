"""Verify the factorial-prefix certificate using the exact dual basis.

Standard library only, and no code shared with prefix_lattice_certificate.py. Without
an argument it verifies the committed certificate of claim R3.23,
docs/data/r3-prefix-basis-100001-110000.json.
"""

import argparse
import json
from math import factorial, isqrt, prod
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parents[2]
DEFAULT_BASIS = REPOSITORY / "docs" / "data" / "r3-prefix-basis-100001-110000.json"


def require(condition: bool, message: str) -> None:
    """Reject an invalid certificate or a failed arithmetic test."""
    if not condition:
        raise ValueError(message)


def exact_quotient(numerator: int, denominator: int) -> int:
    """Divide with an explicit check of the exactness of the result."""
    quotient, remainder = divmod(numerator, denominator)
    require(remainder == 0, "nonintegral step in matrix elimination")
    return quotient


def factorial_prefix(n: int, cutoff: int) -> list[int]:
    """Use trial primality and Legendre's base-p digit-sum formula."""
    blocks = []
    for p in range(2, cutoff + 1):
        if any(p % divisor == 0 for divisor in range(2, isqrt(p) + 1)):
            continue
        digits = 0
        quotient = n
        while quotient:
            quotient, digit = divmod(quotient, p)
            digits += digit
        exponent = (n - digits) // (p - 1)
        blocks.append(p ** (exponent - 2 * (p == 2)))
    return blocks


def scaled_inverse(matrix: list[list[int]]) -> tuple[int, list[list[int]]]:
    """Return |det(B)| and |det(B)| B^{-1} by fraction-free elimination."""
    size = len(matrix)
    work = [row + [int(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    previous = 1
    for i in range(size - 1):
        if work[i][i] == 0:
            pivot_index = next((j for j in range(i + 1, size) if work[j][i]), None)
            if pivot_index is None:
                raise ValueError("singular matrix")
            work[i], work[pivot_index] = work[pivot_index], work[i]
        pivot_row = work[i]
        pivot = pivot_row[i]
        for row in work[i + 1 :]:
            factor = row[i]
            for j in range(i + 1, 2 * size):
                row[j] = exact_quotient(
                    pivot * row[j] - factor * pivot_row[j], previous
                )
            row[i] = 0
        previous = pivot
    determinant = abs(work[-1][size - 1])
    require(determinant > 0, "singular matrix")

    # The left half is triangular. Solve one right-hand side per inverse column.
    inverse: list[list[int]] = []
    for j in range(size):
        column = [0] * size
        for i in reversed(range(size)):
            row = work[i]
            known = sum(row[k] * column[k] for k in range(i + 1, size))
            column[i] = exact_quotient(determinant * row[size + j] - known, row[i])
        inverse.append(column)
    return determinant, inverse


def verify(path: Path) -> tuple[int, int, int, int]:
    """Verify CRT membership, exact covolume and the dual shortest-vector bound."""
    data = json.loads(path.read_text(encoding="utf-8"))
    first, last, cutoff, bits = (data[k] for k in ("first", "last", "prime", "bits"))
    require(4 <= first <= last and 2 <= cutoff <= first and bits > 0, "invalid range")
    scale = 1 << bits
    blocks = factorial_prefix(first, cutoff)
    modulus = prod(blocks)
    # For integer k, k >= H+1 iff 4k(k+1) > last!. This checks floor(M/T) >= H+1.
    k = modulus // scale
    require(4 * k * (k + 1) > factorial(last), "scale too large for the height")
    weights = []
    for block in blocks[1:]:
        inverse = pow(modulus // block, -1, block)
        quotient, remainder = divmod(scale * inverse, block)
        weights.append(quotient + (2 * remainder >= block))
    basis: list[list[int]] = data["basis"]
    size = len(blocks)
    require(len(basis) == size and size > 1, "wrong dimension")
    for row in basis:
        require(len(row) == size and all(type(x) is int for x in row), "invalid row")
        dot = sum(x * y for x, y in zip(row[:-1], weights, strict=True))
        require((row[-1] - dot) % scale == 0, "row outside the CRT lattice")

    det, columns = scaled_inverse(basis)
    require(det == scale, "covolume differs from that of the CRT lattice")
    for j, column in enumerate(columns):
        for i, row in enumerate(basis):
            dot = sum(x * y for x, y in zip(row, column, strict=True))
            require(dot == det * (i == j), "inverse fails exact multiplication")
    largest = max(sum(x * x for x in column) for column in columns)
    lower = det * det // largest
    d = size - 1
    budget = d + (1 + d // 2) ** 2
    require(det * det > largest * budget, "dual bound is inconclusive")
    return first, last, lower, budget


def main() -> None:
    """Print an independently verified dual certificate for one factorial interval."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, nargs="?", default=DEFAULT_BASIS)
    args = parser.parse_args()
    first, last, lower, budget = verify(args.basis)
    print(f"certified all indices {first} through {last}")
    print(f"dual squared norm lower bound {lower}; candidate budget {budget}")


if __name__ == "__main__":
    main()
