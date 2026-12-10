"""Verify binary-aware CRT interval certificates with exact integer arithmetic.

No package outside the standard library is required. Discovery is separate from
verification; the JSON contains only the endpoints, cutoff, scale and row basis.
See branches/R-binary-interval-certificates.md for the two support inequalities.
"""

import argparse
import json
import sys
from math import factorial, isqrt, prod
from pathlib import Path
from time import perf_counter
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prefix_lattice_certificate import rounded_weights
from prefix_lattice_dual import scaled_inverse
from prefix_root_cutoffs import factorial_blocks, primes_through

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/data/r3-binary-basis-50-64.json"


def require(condition: bool, message: str) -> None:
    """Reject invalid input or an unsuccessful sufficient condition."""
    if not condition:
        raise ValueError(message)


def analyze(path: Path, mode: str = "either") -> dict[str, Any]:
    """Validate the lattice and compute exact support tests without enumeration."""
    require(mode in ("box", "signed", "either"), "unknown certificate mode")
    data = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(data, dict), "certificate must be a JSON object")
    require(
        set(data) == {"first", "last", "prime", "bits", "basis"},
        "unexpected or missing certificate fields",
    )
    first, last, cutoff, bits = (data[k] for k in ("first", "last", "prime", "bits"))
    require(
        all(type(v) is int for v in (first, last, cutoff, bits)),
        "header fields must be integers, not booleans",
    )
    require(4 <= first <= last and 3 <= cutoff <= first and bits > 0, "invalid range")
    blocks = [q for _, q in factorial_blocks(first, primes_through(cutoff))]
    size = len(blocks)
    dimension = size - 1
    basis = data["basis"]
    require(isinstance(basis, list) and len(basis) == size, "wrong basis dimension")
    for row in basis:
        require(
            isinstance(row, list)
            and len(row) == size
            and all(type(v) is int for v in row),
            "invalid basis row",
        )
    modulus = prod(blocks)
    endpoint_factorial = factorial(last)
    height = (isqrt(endpoint_factorial + 1) - 1) // 2
    scale = 1 << bits
    require(scale * (height + 1) <= modulus, "scale exceeds modulus/endpoint height")
    weights = rounded_weights(blocks, modulus, scale)
    for row in basis:
        pairing = sum(u * w for u, w in zip(row[:-1], weights, strict=True))
        require((row[-1] - pairing) % scale == 0, "row outside the CRT lattice")
    determinant, columns = scaled_inverse(basis)
    require(determinant == scale, "wrong lattice covolume")
    for j, column in enumerate(columns):
        for i, row in enumerate(basis):
            require(
                sum(u * c for u, c in zip(row, column, strict=True))
                == scale * (i == j),
                "inverse matrix identity failed",
            )
    radius = 1 + dimension // 2
    budget = dimension + radius * radius
    result: dict[str, Any] = {
        "first": first,
        "last": last,
        "prime": cutoff,
        "bits": bits,
        "dimension": size,
        "binary_coordinates": dimension,
        "assignment_masks_visited": 0,
        "modulus_bits": modulus.bit_length(),
        "height_bits": height.bit_length(),
        "candidate_budget": budget,
        "old_dual_lower": scale * scale
        // max(sum(c * c for c in column) for column in columns),
    }
    passes: list[str] = []
    if mode in ("box", "either"):
        lower = [
            sum(min(0, c) for c in column[:-1]) - radius * abs(column[-1])
            for column in columns
        ]
        upper = [
            sum(max(0, c) for c in column[:-1]) + radius * abs(column[-1])
            for column in columns
        ]
        largest = max(max(upper), -min(lower))
        if largest < scale:
            passes.append("box")
        result.update(
            box_passes=largest < scale,
            box_lower=lower,
            box_upper=upper,
            box_margin=scale - largest,
            box_ratio_ceiling_billionths=(10**9 * largest + scale - 1) // scale,
        )
    if mode in ("signed", "either"):
        # rho_i = M*w_i - T*e_i is the exact signed rounding numerator.
        residues = [
            (modulus // q) * pow(modulus // q, -1, q) for q in blocks[1:]
        ]
        errors = [
            modulus * w - scale * e
            for w, e in zip(weights, residues, strict=True)
        ]
        largest = 0
        for column in columns:
            z = column[-1]
            adjusted = [
                modulus * c + z * error
                for c, error in zip(column[:-1], errors, strict=True)
            ]
            lower = sum(min(0, a) for a in adjusted) + scale * min(
                -height * z, (height + 1) * z
            )
            upper = sum(max(0, a) for a in adjusted) + scale * max(
                -height * z, (height + 1) * z
            )
            largest = max(largest, -lower, upper)
        limit = modulus * scale
        if largest < limit:
            passes.append("signed")
        result.update(
            signed_passes=largest < limit,
            signed_ratio_ceiling_billionths=(10**9 * largest + limit - 1) // limit,
        )
    result["passing_modes"] = passes
    return result


def verify(path: Path, mode: str = "either") -> dict[str, Any]:
    """Certify the entire inclusive interval, or raise ValueError."""
    result = analyze(path, mode)
    require(bool(result["passing_modes"]), "binary support bound is inconclusive")
    return result


def main() -> None:
    """Check a committed or supplied certificate and report exact scope and cost."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?", default=DEFAULT)
    parser.add_argument("--mode", choices=("box", "signed", "either"), default="either")
    parser.add_argument(
        "--json", action="store_true", help="include exact box endpoints"
    )
    args = parser.parse_args()
    started = perf_counter()
    try:
        result = verify(args.certificate, args.mode)
    except (ValueError, KeyError, TypeError, IndexError, OSError) as error:
        parser.exit(1, f"certificate rejected: {error}\n")
    result["elapsed_seconds"] = perf_counter() - started
    if args.json:
        print(json.dumps(result, sort_keys=True))
        return
    print(f"certified every index {result['first']} through {result['last']} inclusive")
    print(
        f"dimension {result['dimension']}; "
        f"binary coordinates {result['binary_coordinates']}; "
        f"scale bits {result['bits']}; "
        f"passing tests {','.join(result['passing_modes'])}"
    )
    print(
        f"assignment masks visited: 0; "
        f"elapsed {result['elapsed_seconds']:.6f} seconds"
    )


if __name__ == "__main__":
    main()
