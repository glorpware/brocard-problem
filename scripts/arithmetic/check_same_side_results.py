"""Compare T4's two complete lattice runs and verify the extremal witness.

This checks stored output consistency, direct modular membership of both
extremal rows, their determinant and reduced-basis inequalities, and hashes
of the reproducibility inputs. It does not replace the two exhaustive runs.
Use --write to regenerate docs/data/T4-reproduction.json after both sweeps.
"""

import argparse
import hashlib
import json
from fractions import Fraction
from math import comb, factorial, isqrt
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "docs" / "data"
PRIMARY = DATA / "T4-same-side-primary-100000.json"
AUDIT = DATA / "T4-same-side-audit-100000.json"
SCALARS = DATA / "T4-height-comparisons.json"
MANIFEST = DATA / "T4-reproduction.json"


def require(test: bool, message: str) -> None:
    """Raise also under Python's optimized execution mode."""
    if not test:
        raise ValueError(message)


def load(path: Path) -> dict[str, Any]:
    """Read one complete output object, rejecting nonobjects."""
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"not a JSON object: {path}")
    return obj


def main() -> None:
    """Check domain, outputs and witness, then compare or write the manifest."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    primary, audit, scalars = load(PRIMARY), load(AUDIT), load(SCALARS)
    limit, first, bits = 100000, 100, 67
    exponent = 1 << bits
    depth_value = factorial(first) // 4
    depth_2 = (depth_value & -depth_value).bit_length() - 1
    depth_3 = 0
    while depth_value % 3 == 0:
        depth_value //= 3
        depth_3 += 1
    require((depth_2, depth_3) == (95, 48), "incorrect factorial depths")
    count = 9590
    for result in (primary, audit):
        require(result["prime_limit"] == limit, "wrong prime limit")
        require(result["prime_count"] == count, "wrong prime count")
        require(result["pair_count"] == comb(count, 2), "wrong pair count")
    require(primary["first_index"] == audit["start_n"] == first, "wrong start")
    require(
        primary["binary_factorial_depth"] == audit["depth_2"] == depth_2,
        "wrong 2-depth",
    )
    require(
        primary["ternary_factorial_depth"] == audit["depth_3"] == depth_3,
        "wrong 3-depth",
    )
    require(primary["exponent_bits"] == bits, "wrong primary exponent")
    require(int(audit["exponent_bound"]) == exponent, "wrong audit exponent")
    require(
        primary["passes"] is True and primary["failed_pair_count"] == 0,
        "primary failed",
    )
    require(audit["failed_certificates"] == 0, "audit failed")
    require(not primary["failure_examples"], "unexpected failure examples")
    require(
        scalars["passed"] == len(scalars["checks"]) == 46, "incomplete scalar checks"
    )
    minimum = int(primary["minimum_squared_norm"])
    require(
        minimum == int(audit["minimum_squared_norm_diagnostic"]), "minimum disagreement"
    )
    box = 2 * exponent**2
    require(minimum > box == int(primary["squared_box_bound"]), "box not excluded")
    margin = audit["minimum_determinant_margin"]
    determinant_margin = Fraction(int(margin["numerator"]), int(margin["denominator"]))
    require(determinant_margin > 1, "audit margin not strict")
    p, q = map(int, primary["minimizing_primes"])
    require(5 <= p < q <= limit, "extremal pair outside domain")
    for prime in (p, q):
        require(all(prime % d for d in range(2, isqrt(prime) + 1)), "nonprime witness")
    x, y = map(int, primary["minimizing_vector"])
    u, v = map(int, primary["minimizing_second_vector"])
    modulus_2, modulus_3 = 2 ** (depth_2 + 1), 3**depth_3
    require(int(primary["binary_square_modulus"]) == modulus_2, "wrong binary modulus")
    require(
        int(primary["ternary_square_modulus"]) == modulus_3, "wrong ternary modulus"
    )
    require(
        int(primary["crt_log_modulus"]) == 2 ** (depth_2 - 2) * 3 ** (depth_3 - 1),
        "wrong CRT modulus",
    )
    for a, b in ((x, y), (u, v)):
        for modulus in (modulus_2, modulus_3):
            require(
                pow(p, 2 * a, modulus) * pow(q, 2 * b, modulus) % modulus == 1,
                "witness fails direct modular test",
            )
    require(x * x + y * y == minimum <= u * u + v * v, "incorrect witness norm")
    require(2 * abs(x * u + y * v) <= minimum, "basis is not reduced")
    require(
        abs(x * v - y * u) == int(primary["minimizing_lattice_index"]),
        "wrong witness determinant",
    )
    sources = [
        ROOT / "scripts" / "arithmetic" / name
        for name in (
            "same_side_support_lattice.cpp",
            "audit_same_side_support.cpp",
            "smooth_height_certificates.py",
            "check_same_side_results.py",
        )
    ]
    hashes = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [*sources, PRIMARY, AUDIT, SCALARS]
    }
    report = {
        "base_commit": "560e24a4f789da5a76ce2b73696b039e8d1effcf",
        "research_date": "2026-12-10",
        "domain": {"prime_ceiling": limit, "first_index": first, "exponent_bits": bits},
        "prime_count": count,
        "pair_count": comb(count, 2),
        "primary_failures": 0,
        "audit_failures": 0,
        "common_minimum_squared_norm": str(minimum),
        "minimum_norm_to_box_squared_ratio": str(Fraction(minimum, box)),
        "minimum_determinant_margin": str(determinant_margin),
        "extremal_basis_verified_by_direct_modular_powers": True,
        "scalar_comparisons": scalars["passed"],
        "sha256": hashes,
    }
    rendered = json.dumps(report, indent=2) + "\n"
    if args.write:
        MANIFEST.write_text(rendered, encoding="utf-8")
    else:
        require(MANIFEST.read_text(encoding="utf-8") == rendered, "manifest mismatch")
    print(rendered, end="")


if __name__ == "__main__":
    main()
