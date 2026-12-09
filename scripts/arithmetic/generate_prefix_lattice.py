"""Search for a factorial interval certificate using the optional fpylll package."""

import argparse
import json
from importlib import import_module
from math import factorial, isqrt, prod
from pathlib import Path
from tempfile import NamedTemporaryFile

from prefix_lattice_certificate import require, rounded_weights, verify
from prefix_root_cutoffs import factorial_blocks, primes_through


def discover(first: int, last: int, prime: int, bits: int | None) -> dict[str, object]:
    """Build the rounded lattice and LLL-reduce its standard basis."""
    require(4 <= first <= last and 2 <= prime <= first, "invalid interval or cutoff")
    try:
        fpylll = import_module("fpylll")
    except ImportError as error:
        msg = "Generation requires fpylll==0.6.4 and cysignals==1.13.1."
        raise RuntimeError(msg) from error

    blocks = [block for _, block in factorial_blocks(first, primes_through(prime))]
    size = len(blocks)
    require(size >= 2, "at least two prime blocks are required")
    modulus = prod(blocks)
    height = (isqrt(factorial(last) + 1) - 1) // 2
    maximum_bits = (modulus // (height + 1)).bit_length() - 1
    if bits is None:
        bits = min(maximum_bits, 18 * size)
    require(1 <= bits <= maximum_bits, "prefix too small for the requested scale")
    scale = 1 << bits
    weights = rounded_weights(blocks, modulus, scale)
    dimension = len(weights)
    rows = [
        [int(i == j) for j in range(dimension)] + [weight]
        for i, weight in enumerate(weights)
    ]
    rows.append([0] * dimension + [scale])
    matrix = fpylll.IntegerMatrix.from_matrix(rows)
    fpylll.LLL.reduction(matrix)
    basis = [[matrix[i, j] for j in range(size)] for i in range(size)]
    return {"first": first, "last": last, "prime": prime, "bits": bits, "basis": basis}


def generate(first: int, last: int, prime: int, bits: int | None, output: Path) -> None:
    """Publish the basis only after the standard-library verifier accepts it."""
    payload = discover(first, last, prime, bits)
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=output.parent, delete=False
    ) as temporary:
        path = Path(temporary.name)
        json.dump(payload, temporary, separators=(",", ":"))
        temporary.write("\n")
    try:
        _, _, _, size, budget, lower = verify(path)
        path.replace(output)
    finally:
        path.unlink(missing_ok=True)
    print(f"verified {first} through {last}; wrote {output}")
    print(f"dimension {size}; squared norm at least {lower}; budget {budget}")


def main() -> None:
    """Generate and verify a basis for the requested interval and prime cutoff."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, required=True)
    parser.add_argument("--last", type=int, required=True)
    parser.add_argument("--prime-cutoff", type=int, required=True)
    parser.add_argument("--bits", type=int, help="scale is two to this power")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    generate(args.first, args.last, args.prime_cutoff, args.bits, args.output)


if __name__ == "__main__":
    main()
