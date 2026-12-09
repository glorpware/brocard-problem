"""Search for a factorial interval certificate by LLL reduction.

NEEDS A PACKAGE OUTSIDE THE STANDARD LIBRARY: fpylll 0.6.4 (with cysignals 1.13.1).
It is not a dependency of this project and is not an approved tool in the workspace;
installing it needs the owner's approval. Without it the script stops at once with a
message. Nothing else depends on this script: the committed certificate of claim R3.23
(docs/data/r3-prefix-basis-100001-110000.json) is verified with the standard library by
prefix_lattice_certificate.py and prefix_lattice_dual.py, and LLL is used only to find
a basis, never to check one.
"""

import argparse
import json
import sys
from importlib import import_module
from math import factorial, isqrt, prod
from pathlib import Path
from tempfile import NamedTemporaryFile
from types import ModuleType

# The sibling modules are found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prefix_lattice_certificate import require, rounded_weights, verify
from prefix_root_cutoffs import factorial_blocks, primes_through

MISSING_FPYLLL = (
    "generate_prefix_lattice.py needs the fpylll package (0.6.4, with cysignals "
    "1.13.1), which is not installed. It is not an approved tool in this workspace. "
    "The committed certificate needs no generation: verify it with "
    "prefix_lattice_certificate.py."
)


def load_fpylll() -> ModuleType:
    """Return the fpylll module, or stop with a clear message when it is missing."""
    try:
        return import_module("fpylll")
    except ImportError as error:
        raise SystemExit(MISSING_FPYLLL) from error


def discover(first: int, last: int, prime: int, bits: int | None) -> dict[str, object]:
    """Build the rounded lattice and LLL-reduce its standard basis."""
    fpylll = load_fpylll()
    require(4 <= first <= last and 2 <= prime <= first, "invalid interval or cutoff")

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
    # Fail before any work when the optional package is missing.
    load_fpylll()
    generate(args.first, args.last, args.prime_cutoff, args.bits, args.output)


if __name__ == "__main__":
    main()
