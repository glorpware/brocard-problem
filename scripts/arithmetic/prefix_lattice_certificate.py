"""Verify short-root exclusion on a factorial interval with integer arithmetic.

Standard library only. Without an argument it verifies the committed certificate of
claim R3.23, docs/data/r3-prefix-basis-100001-110000.json.
"""

import argparse
import json
import sys
from math import factorial, isqrt, prod
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prefix_root_cutoffs import factorial_blocks, primes_through

REPOSITORY = Path(__file__).resolve().parents[2]
DEFAULT_BASIS = REPOSITORY / "docs" / "data" / "r3-prefix-basis-100001-110000.json"


def require(condition: bool, message: str) -> None:
    """Reject an invalid input or a failed certificate condition."""
    if not condition:
        raise ValueError(message)


def rounded_weights(blocks: list[int], modulus: int, scale: int) -> list[int]:
    """Return nearest integers to scale times the non-anchor CRT coordinates."""
    weights = []
    for block in blocks[1:]:
        inverse = pow(modulus // block, -1, block)
        # The standard CRT idempotent divided by the modulus equals inverse/block.
        weights.append((2 * scale * inverse + block) // (2 * block))
    return weights


def minimum_squared_bound(basis: list[list[int]], scale: int, budget: int) -> int:
    """Check full covolume and bound vector norms by leading Gram determinants."""
    size = len(basis)
    gram = [
        [sum(x * y for x, y in zip(left, right, strict=True)) for right in basis]
        for left in basis
    ]
    previous = 1
    bounds = []
    for i, row in enumerate(gram):
        pivot = row[i]
        require(pivot > budget * previous, f"short-vector bound fails at row {i}")
        bounds.append(pivot // previous)
        # Bareiss elimination of the symmetric Gram matrix, keeping its upper half.
        for j in range(i + 1, size):
            for k in range(j, size):
                value = pivot * gram[j][k] - row[j] * row[k]
                quotient, remainder = divmod(value, previous)
                require(remainder == 0, "nonintegral Gram elimination step")
                gram[j][k] = quotient
        previous = pivot
    require(previous == scale**2, "basis has the wrong squared covolume")
    return min(bounds)


def verify(path: Path) -> tuple[int, int, int, int, int, int]:
    """Read the integer basis and verify every condition of the interval proof."""
    data = json.loads(path.read_text(encoding="utf-8"))
    first, last, prime, bits = (data[key] for key in ("first", "last", "prime", "bits"))
    require(4 <= first <= last and 2 <= prime <= first and bits > 0, "invalid bounds")
    blocks = [block for _, block in factorial_blocks(first, primes_through(prime))]
    modulus = prod(blocks)
    scale = 1 << bits
    height = (isqrt(factorial(last) + 1) - 1) // 2
    require(scale * (height + 1) <= modulus, "scale exceeds the modulus/height ratio")
    weights = rounded_weights(blocks, modulus, scale)
    basis: list[list[int]] = data["basis"]
    size = len(blocks)
    require(len(basis) == size and size > 1, "invalid basis size")
    for row in basis:
        require(len(row) == size and all(type(x) is int for x in row), "invalid row")
        residue = sum(x * w for x, w in zip(row[:-1], weights, strict=True))
        require((row[-1] - residue) % scale == 0, "row outside the lattice")
    dimension = len(weights)
    budget = dimension + (1 + dimension // 2) ** 2
    lower = minimum_squared_bound(basis, scale, budget)
    return first, last, prime, size, budget, lower


def main() -> None:
    """Verify the bundled certificate or a different basis in the same format."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, nargs="?", default=DEFAULT_BASIS)
    args = parser.parse_args()
    first, last, prime, size, budget, lower = verify(args.basis)
    print(f"certified all {last - first + 1} indices from {first} through {last}")
    print(f"prime cutoff {prime}, lattice dimension {size}")
    print(f"candidate squared norm <= {budget}; lattice squared norm >= {lower}")


if __name__ == "__main__":
    main()
