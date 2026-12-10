"""Independently verify binary CRT interval certificates with exact arithmetic.

No project module or external package is imported.  This implementation counts
prime valuations across factorial factors and uses full fraction-free
Gauss--Jordan elimination, followed by an exact inverse identity.  The primary
verifier instead uses Legendre valuations and triangular inverse elimination.

The certificate format is the original R3.23 format:
``first``, ``last``, ``prime``, ``bits`` and a square integer row ``basis``.
Only the first dimension-minus-one vector coordinates are binary.  Its last
coordinate is the rounded modular residual, not the modular multiple itself.
"""

import argparse
import json
from math import factorial, isqrt, prod
from pathlib import Path
from time import perf_counter
from typing import Any

REPOSITORY = Path(__file__).resolve().parents[2]
DEFAULT_BASIS = REPOSITORY / "docs/data/r3-prefix-basis-100001-110000.json"


def demand(condition: bool, message: str) -> None:
    """Reject invalid input or an arithmetic certificate that is inconclusive."""
    if not condition:
        raise ValueError(message)


def blocks_by_factor_count(first: int, cutoff: int) -> list[int]:
    """Count each prime's factors in the individual integers of the factorial."""
    sieve = bytearray(b"\x01") * (cutoff + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(cutoff) + 1):
        if sieve[p]:
            for composite in range(p * p, cutoff + 1, p):
                sieve[composite] = 0
    blocks = []
    for p in range(2, cutoff + 1):
        if not sieve[p]:
            continue
        exponent = -2 if p == 2 else 0
        for multiple in range(p, first + 1, p):
            remaining = multiple
            while remaining % p == 0:
                exponent += 1
                remaining //= p
        demand(exponent > 0, "factorial block is not greater than one")
        blocks.append(p**exponent)
    return blocks


def integer_inverse(basis: list[list[int]]) -> tuple[int, list[list[int]]]:
    """Compute an inverse numerator by full fraction-free Gauss--Jordan steps.

    Every nonpivot row is updated, including rows above the pivot.  At the
    end the left half is a scalar identity.  The right half is normalized so
    that ``basis * numerator = abs(det(basis)) * identity``.  Multiplication
    is verified independently of the elimination's intermediate invariants.
    """
    n = len(basis)
    augmented = [
        row[:] + [int(i == j) for j in range(n)] for i, row in enumerate(basis)
    ]
    previous = 1
    for pivot_index in range(n):
        if augmented[pivot_index][pivot_index] == 0:
            replacement = next(
                (
                    i
                    for i in range(pivot_index + 1, n)
                    if augmented[i][pivot_index] != 0
                ),
                None,
            )
            demand(replacement is not None, "singular basis")
            assert replacement is not None
            augmented[pivot_index], augmented[replacement] = (
                augmented[replacement],
                augmented[pivot_index],
            )
        pivot_row = augmented[pivot_index]
        pivot = pivot_row[pivot_index]
        for i in range(n):
            if i == pivot_index:
                continue
            row = augmented[i]
            factor = row[pivot_index]
            for j in range(2 * n):
                if j == pivot_index:
                    continue
                value = pivot * row[j] - factor * pivot_row[j]
                quotient, remainder = divmod(value, previous)
                demand(remainder == 0, "nonintegral Gauss--Jordan step")
                row[j] = quotient
            row[pivot_index] = 0
        previous = pivot
    scalar = augmented[0][0]
    demand(scalar != 0, "singular basis")
    for i in range(n):
        for j in range(n):
            demand(
                augmented[i][j] == scalar * int(i == j),
                "Gauss--Jordan result is not a scalar identity",
            )
    sign = 1 if scalar > 0 else -1
    determinant = abs(scalar)
    numerator = [[sign * x for x in row[n:]] for row in augmented]
    for i in range(n):
        for j in range(n):
            entry = sum(basis[i][k] * numerator[k][j] for k in range(n))
            demand(
                entry == determinant * int(i == j),
                "inverse matrix identity failed",
            )
    return determinant, numerator


def verify(path: Path, mode: str = "either") -> dict[str, Any]:
    """Check every input and prove interval exclusion by binary support bounds."""
    demand(mode in {"either", "box", "signed"}, "unknown verification mode")
    data = json.loads(path.read_text(encoding="utf-8"))
    demand(isinstance(data, dict), "certificate must be a JSON object")
    scalar_keys = ("first", "last", "prime", "bits")
    demand(
        all(key in data and type(data[key]) is int for key in scalar_keys),
        "interval, prime cutoff and scale exponent must be integers, not booleans",
    )
    first, last, cutoff, bits = (data[key] for key in scalar_keys)
    demand(4 <= first <= last, "invalid interval")
    demand(3 <= cutoff <= first and bits >= 1, "invalid cutoff or scale")
    basis = data.get("basis")
    demand(isinstance(basis, list) and len(basis) >= 2, "invalid basis")
    size = len(basis)
    demand(
        all(
            isinstance(row, list)
            and len(row) == size
            and all(type(value) is int for value in row)
            for row in basis
        ),
        "basis must be a square integer matrix, with no boolean entries",
    )
    blocks = blocks_by_factor_count(first, cutoff)
    demand(len(blocks) == size, "basis dimension differs from prime-block count")
    modulus = prod(blocks)
    scale = 2**bits
    target = factorial(last) // 4
    height = isqrt(target)
    if height * (height + 1) > target:
        height -= 1
    demand(
        height * (height + 1) <= target < (height + 1) * (height + 2),
        "endpoint height failed its defining inequalities",
    )
    demand(scale * (height + 1) <= modulus, "scale exceeds the height allowance")

    idempotents = []
    weights = []
    for block in blocks[1:]:
        complement = modulus // block
        inverse_residue = pow(complement, -1, block)
        whole, remainder = divmod(scale * inverse_residue, block)
        weights.append(whole + int(remainder * 2 >= block))
        if mode != "box":
            idempotent = complement * inverse_residue
            demand(0 < idempotent < modulus, "invalid CRT idempotent")
            idempotents.append(idempotent)
    errors = (
        [
            modulus * weight - scale * idempotent
            for weight, idempotent in zip(weights, idempotents, strict=True)
        ]
        if mode != "box"
        else []
    )
    demand(all(2 * abs(error) <= modulus for error in errors), "bad rounding")
    for row in basis:
        residual = row[-1] - sum(
            coordinate * weight
            for coordinate, weight in zip(row[:-1], weights, strict=True)
        )
        demand(residual % scale == 0, "basis row is outside the CRT lattice")
    determinant, inverse = integer_inverse(basis)
    demand(determinant == scale, "basis does not span the full CRT lattice")

    dimension = size - 1
    residual_limit = 1 + dimension // 2
    box_maximum = 0
    signed_maximum = 0
    denominator = modulus * scale
    for j in range(size):
        coefficients = [inverse[i][j] for i in range(dimension)]
        final = inverse[-1][j]
        if mode != "signed":
            box_lower = sum(min(0, c) for c in coefficients) - residual_limit * abs(
                final
            )
            box_upper = sum(max(0, c) for c in coefficients) + residual_limit * abs(
                final
            )
            box_maximum = max(box_maximum, -box_lower, box_upper)
        if mode != "box":
            exact_coefficients = [
                modulus * c + final * error
                for c, error in zip(coefficients, errors, strict=True)
            ]
            left_endpoint = -height * scale * final
            right_endpoint = (height + 1) * scale * final
            signed_lower = sum(min(0, c) for c in exact_coefficients) + min(
                left_endpoint, right_endpoint
            )
            signed_upper = sum(max(0, c) for c in exact_coefficients) + max(
                left_endpoint, right_endpoint
            )
            signed_maximum = max(signed_maximum, -signed_lower, signed_upper)

    box_passes = mode != "signed" and box_maximum < scale
    signed_passes = mode != "box" and signed_maximum < denominator
    accepted = {
        "either": box_passes or signed_passes,
        "box": box_passes,
        "signed": signed_passes,
    }[mode]
    demand(accepted, f"binary support bound is inconclusive in {mode} mode")
    return {
        "first": first,
        "last": last,
        "prime": cutoff,
        "bits": bits,
        "lattice_dimension": size,
        "binary_coordinates": dimension,
        "residual_limit": residual_limit,
        "box_passes": box_passes if mode != "signed" else None,
        "signed_passes": signed_passes if mode != "box" else None,
        "box_ratio_upper_billionths": (
            (10**9 * box_maximum + scale - 1) // scale if mode != "signed" else None
        ),
        "signed_ratio_upper_billionths": (
            (10**9 * signed_maximum + denominator - 1) // denominator
            if mode != "box"
            else None
        ),
        "assignment_masks_enumerated": 0,
    }


def main() -> None:
    """Read an integer basis, verify it independently and report exact scope."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basis", type=Path, nargs="?", default=DEFAULT_BASIS)
    parser.add_argument("--mode", choices=("either", "box", "signed"), default="either")
    args = parser.parse_args()
    started = perf_counter()
    result = verify(args.basis, args.mode)
    result["elapsed_seconds"] = round(perf_counter() - started, 6)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
