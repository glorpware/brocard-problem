"""Discover binary factorial-prefix certificates with exact rational LLL.

Standard library only. This deliberately simple generator recomputes Gram--Schmidt
after each integer row operation and is intended for the small examples in this
research run. It is not a scalable replacement for the optional fpylll generator.
LLL is only a discovery step: an output is published only after the independent
integer conditions in prefix_binary_certificate.py accept the candidate basis.
"""

import argparse
import json
import sys
from fractions import Fraction
from math import factorial, isqrt, prod
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import TypedDict

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prefix_root_cutoffs import factorial_blocks, primes_through


class Certificate(TypedDict):
    """The basis format shared by the old and binary-aware verifiers."""

    first: int
    last: int
    prime: int
    bits: int
    basis: list[list[int]]


def gram_schmidt(
    rows: list[list[int]],
) -> tuple[list[list[Fraction]], list[Fraction]]:
    """Compute exact projection coefficients and squared orthogonal lengths."""
    size = len(rows)
    orthogonal: list[list[Fraction]] = []
    coefficients = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    lengths: list[Fraction] = []
    for i, row in enumerate(rows):
        vector = [Fraction(value) for value in row]
        for j in range(i):
            projection = (
                sum(
                    (x * y for x, y in zip(row, orthogonal[j], strict=True)),
                    Fraction(0),
                )
                / lengths[j]
            )
            coefficients[i][j] = projection
            vector = [
                x - projection * y for x, y in zip(vector, orthogonal[j], strict=True)
            ]
        norm = sum((x * x for x in vector), Fraction(0))
        if norm <= 0:
            raise ValueError("input rows are linearly dependent")
        lengths.append(norm)
        orthogonal.append(vector)
    return coefficients, lengths


def reduce_basis(original: list[list[int]], max_steps: int = 100000) -> list[list[int]]:
    """Run deterministic exact LLL with delta=3/4 and ties toward +infinity."""
    rows = [list(row) for row in original]
    coefficients, lengths = gram_schmidt(rows)
    k = 1
    steps = 0
    while k < len(rows):
        steps += 1
        if steps > max_steps:
            raise RuntimeError("exact LLL discovery iteration budget exhausted")
        for j in range(k - 1, -1, -1):
            value = coefficients[k][j]
            nearest = (2 * value.numerator + value.denominator) // (
                2 * value.denominator
            )
            if nearest:
                rows[k] = [
                    x - nearest * y for x, y in zip(rows[k], rows[j], strict=True)
                ]
                coefficients, lengths = gram_schmidt(rows)
        if (
            lengths[k]
            >= (Fraction(3, 4) - coefficients[k][k - 1] ** 2) * lengths[k - 1]
        ):
            k += 1
        else:
            rows[k], rows[k - 1] = rows[k - 1], rows[k]
            coefficients, lengths = gram_schmidt(rows)
            k = max(1, k - 1)
    return rows


def discover(
    first: int,
    last: int,
    prime: int,
    bits: int | None = None,
    max_steps: int = 100000,
) -> Certificate:
    """Return a reduced basis, without asserting that it certifies exclusion."""
    if not (4 <= first <= last and 2 <= prime <= first and max_steps > 0):
        raise ValueError("invalid interval, cutoff, or discovery budget")
    blocks = [block for _, block in factorial_blocks(first, primes_through(prime))]
    if len(blocks) < 2:
        raise ValueError("at least two factorial prime-power blocks are required")
    modulus = prod(blocks)
    height = (isqrt(factorial(last) + 1) - 1) // 2
    maximum_bits = (modulus // (height + 1)).bit_length() - 1
    if bits is None:
        bits = maximum_bits
    if not 1 <= bits <= maximum_bits:
        raise ValueError("prefix too small for the requested interval and scale")
    scale = 1 << bits
    weights = []
    for block in blocks[1:]:
        inverse = pow(modulus // block, -1, block)
        weights.append((2 * scale * inverse + block) // (2 * block))
    dimension = len(weights)
    rows = [
        [int(i == j) for j in range(dimension)] + [weight]
        for i, weight in enumerate(weights)
    ]
    rows.append([0] * dimension + [scale])
    return {
        "first": first,
        "last": last,
        "prime": prime,
        "bits": bits,
        "basis": reduce_basis(rows, max_steps),
    }


def generate(
    first: int,
    last: int,
    prime: int,
    bits: int | None,
    output: Path,
    max_steps: int = 100000,
) -> None:
    """Replace the destination only after its certificate has been accepted."""
    from prefix_binary_certificate import verify

    payload = discover(first, last, prime, bits, max_steps)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=output.parent, delete=False
    ) as temporary:
        path = Path(temporary.name)
        json.dump(payload, temporary, indent=2)
        temporary.write("\n")
    try:
        verify(path, mode="either")
        path.replace(output)
    finally:
        path.unlink(missing_ok=True)
    print(f"certified {first} through {last}; wrote {output}")
    print(f"prime cutoff {prime}, dimension {len(payload['basis'])}")
    print(f"exact LLL discovery, scale 2^{payload['bits']}")


def main() -> None:
    """Generate and verify one deterministic binary-aware basis certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, required=True)
    parser.add_argument("--last", type=int, required=True)
    parser.add_argument("--prime-cutoff", type=int, required=True)
    parser.add_argument("--bits", type=int, help="scale is two to this power")
    parser.add_argument("--max-steps", type=int, default=100000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    generate(
        args.first, args.last, args.prime_cutoff, args.bits, args.output, args.max_steps
    )


if __name__ == "__main__":
    main()
