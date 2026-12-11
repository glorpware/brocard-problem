#!/usr/bin/env python3
"""Independently verify the explicit Padé triple cutoff's scalar certificate.

This checker uses only integer pairs, gcd reduction and cross multiplication.
It does not import Fraction, decimal arithmetic, the certificate producer, or
any mathematics code from the repository. Its inputs are the displayed rational
constants in D3-explicit-triple-cutoff.md, section 4.

The endpoint polynomial checks are identities and coefficient-positivity
certificates after B=u+3, not a sampled scan over B. The checker does not prove
the analytic Padé lemma or verify logarithmic/factorial assumptions by itself.

Run:
    python scripts/analysis/verify_pade_triple_budget.py --self-check
    python scripts/analysis/verify_pade_triple_budget.py --check CERTIFICATE.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import comb, gcd
from pathlib import Path

Pair = tuple[int, int]


def require(condition: bool, message: str) -> None:
    """Raise on failure even when Python assertions are disabled."""
    if not condition:
        raise ValueError(message)


def ratio(numerator: int, denominator: int = 1) -> Pair:
    """Normalize an integer numerator and positive integer denominator."""
    require(denominator != 0, "Zero denominator")
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    common = gcd(numerator, denominator)
    return numerator // common, denominator // common


def add(a: Pair, b: Pair) -> Pair:
    """Add two integer-pair rational numbers."""
    return ratio(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def sub(a: Pair, b: Pair) -> Pair:
    """Subtract two integer-pair rational numbers."""
    return ratio(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def mul(a: Pair, b: Pair) -> Pair:
    """Multiply two integer-pair rational numbers."""
    return ratio(a[0] * b[0], a[1] * b[1])


def less(a: Pair, b: Pair) -> bool:
    """Compare by exact integer cross multiplication."""
    return a[0] * b[1] < b[0] * a[1]


def total(*values: Pair) -> Pair:
    """Sum a finite list of integer-pair rational numbers."""
    result = ratio(0)
    for value in values:
        result = add(result, value)
    return result


def polynomial_product(a: list[int], b: list[int]) -> list[int]:
    """Multiply integer coefficient lists in ascending degree."""
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def translate_polynomial(coefficients: list[int], shift: int) -> list[int]:
    """Compute coefficients of P(u+shift) by the integer binomial formula."""
    translated = [0] * len(coefficients)
    for power, coefficient in enumerate(coefficients):
        for degree in range(power + 1):
            translated[degree] += (
                coefficient * comb(power, degree) * shift ** (power - degree)
            )
    return translated


def compute_values() -> dict[str, Pair]:
    """Recompute the certificate values from the proof's rational inputs."""
    height = total(
        ratio(1, 288),
        ratio(49, 45000),
        ratio(1, 90000 * 576),
        mul(ratio(15, 64), ratio(1001, 1000)),
    )
    prefactor = total(
        ratio(1),
        ratio(6, 25),
        ratio(201, 1000),
        ratio(1, 1000),
        ratio(1, 1000),
    )
    decay = mul(ratio(44, 15), ratio(191, 192))
    first_exponent = sub(
        add(mul(ratio(29, 20), ratio(343, 1000)), ratio(1, 10000)),
        ratio(499, 1000),
    )
    net_decay = sub(ratio(35, 12), ratio(29, 20))
    second_exponent = sub(ratio(501, 1000), mul(net_decay, ratio(342, 1000)))
    root_lower = sub(ratio(1, 2), ratio(1, 2 * 576))
    rank_log_bound = mul(mul(ratio(201, 1000), ratio(1, 3)), ratio(2, 576))
    return {
        "height": height,
        "height_slack": sub(ratio(6, 25), height),
        "prefactor": prefactor,
        "prefactor_slack": sub(ratio(29, 20), prefactor),
        "decay": decay,
        "decay_slack": sub(decay, ratio(35, 12)),
        "first_exponent": first_exponent,
        "second_exponent": second_exponent,
        "root_lower": root_lower,
        "root_lower_slack": sub(root_lower, ratio(499, 1000)),
        "rank_log_bound": rank_log_bound,
        "rank_log_slack": sub(ratio(1, 1000), rank_log_bound),
        "initial_degree_second_exponent": sub(
            ratio(501, 1000), mul(net_decay, ratio(339, 1000))
        ),
    }


def verify_internal(values: dict[str, Pair]) -> dict[str, object]:
    """Check exact displayed values, strict margins and endpoint identities."""
    identities = {
        "height": ratio(12398599, 51840000),
        "prefactor": ratio(1443, 1000),
        "decay": ratio(2101, 720),
        "first_exponent": ratio(-31, 20000),
        "second_exponent": ratio(-3, 5000),
        "rank_log_bound": ratio(67, 288000),
        "initial_degree_second_exponent": ratio(19, 5000),
    }
    for label, expected in identities.items():
        require(values[label] == expected, f"Displayed value failed: {label}")
    for label in (
        "height_slack",
        "prefactor_slack",
        "decay_slack",
        "root_lower_slack",
        "rank_log_slack",
    ):
        require(less(ratio(0), values[label]), f"Nonpositive margin: {label}")
    for label in ("first_exponent", "second_exponent"):
        require(less(values[label], ratio(0)), f"Error does not decay: {label}")
    require(
        less(ratio(0), values["initial_degree_second_exponent"]),
        "The retained conservative failed budget is no longer positive",
    )

    # Exact denominator, square, rank and factorial-root rounding margins.
    square_envelope = mul(ratio(90001, 90000), ratio(90001, 90000))
    require(less(square_envelope, ratio(1001, 1000)), "Square envelope failed")
    rank_budget = add(ratio(1, 5), ratio(3, 10000))
    require(less(rank_budget, ratio(201, 1000)), "Rank budget failed")
    require(
        less(ratio(1, 90000 * 576), ratio(1, 1000)),
        "The separate log(2) prefactor bound failed",
    )
    require(
        less(ratio(1, 2 * 576 * 1_000_000), ratio(1, 1000)),
        "The upper Brown-root rounding bound failed",
    )
    require(less(ratio(1), ratio(31 * 10000, 20000)), "First error endpoint failed")
    require(less(ratio(1), ratio(3 * 10000, 5000)), "Second error endpoint failed")
    require(less(ratio(4, 10000), ratio(1)), "Final contradiction margin failed")

    # The height envelope's nonnegative difference is a positive multiple
    # of this polynomial when B>=3. Direct product vs expanded coefficients.
    height_factorization = [2 * c for c in polynomial_product([-3, 1], [3, 49])]
    require(height_factorization == [-18, -288, 98], "Height factorization failed")
    height_translated = translate_polynomial(height_factorization, 3)
    require(height_translated == [0, 300, 98], "Height translation failed")

    # Endpoint implications uniformly in every real B>=3, hence every
    # relevant integer B: translated coefficients are strictly positive.
    degree_endpoint = [-30000] + [0] * 5 + [16**8]
    gap_endpoint = [-10000, -10000] + [0] * 6 + [16**8]
    degree_translated = translate_polynomial(degree_endpoint, 3)
    gap_translated = translate_polynomial(gap_endpoint, 3)
    require(all(c > 0 for c in degree_translated), "Degree endpoint positivity failed")
    require(all(c > 0 for c in gap_translated), "Gap endpoint positivity failed")
    require((16 * 3) ** 8 > 1_000_000, "Smallest factorial endpoint failed")
    require(64 * 3 * 3 == 576, "Logarithmic baseline arithmetic failed")

    # A upper bound: m<=3d+2 gives A<=3d^2+3d+1; subtraction
    # from 3(d+1)^2 is 3d+2, positive for d>=1.
    square = polynomial_product([1, 1], [1, 1])
    a_upper_difference = [3 * x - y for x, y in zip(square, [1, 3, 3], strict=True)]
    require(a_upper_difference == [2, 3, 0], "A upper polynomial identity failed")
    # With m>=2d+2, 2A >= (2d+2)(2d+1)-3d(d+1)=d^2+3d+2.
    a_lower = polynomial_product([2, 2], [1, 2])
    a_lower = [x - y for x, y in zip(a_lower, [0, 3, 3], strict=True)]
    require(a_lower == [2, 3, 1], "A lower polynomial identity failed")

    return {
        "rational_identities_and_strict_margins": "passed",
        "height_factorization_low_to_high": height_factorization,
        "height_after_B_equals_u_plus_3": height_translated,
        "degree_endpoint_after_B_equals_u_plus_3": degree_translated,
        "gap_endpoint_after_B_equals_u_plus_3": gap_translated,
        "endpoint_translated_coefficients_strictly_positive": True,
        "A_upper_difference_low_to_high": a_upper_difference,
        "twice_A_lower_low_to_high": a_lower,
        "initial_degree_scope": (
            "The positive value diagnoses only the retained conservative "
            "budgets with d>=339n/1000; it does not refute the old theorem "
            "or the parameter choice with sharper estimates."
        ),
    }


def verify_certificate(path: Path, expected: dict[str, Pair]) -> str:
    """Read the separately produced JSON and compare all numerical values."""
    content = path.read_bytes()
    report = json.loads(content)
    require(report.get("schema") == "pade-triple-budget-v1", "Unexpected schema")
    actual = report.get("values")
    require(isinstance(actual, dict), "Missing values object")
    require(set(actual) == set(expected), "Value labels do not match checker scope")
    for label, target in expected.items():
        pair = actual[label]
        require(
            isinstance(pair, list)
            and len(pair) == 2
            and all(type(x) is int for x in pair)
            and pair[1] > 0,
            f"Malformed integer pair: {label}",
        )
        require(gcd(pair[0], pair[1]) == 1, f"Unreduced rational value: {label}")
        # Explicit cross multiplication verifies equality independently
        # of the producer's Fraction reduction.
        require(
            pair[0] * target[1] == target[0] * pair[1],
            f"Numerical mismatch: {label}",
        )
    checks = report.get("checks")
    require(isinstance(checks, dict) and bool(checks), "Missing producer checks")
    require(all(x is True for x in checks.values()), "Producer recorded a failed check")
    return hashlib.sha256(content).hexdigest()


def main() -> None:
    """Run independent integer checks and optionally compare a certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check", type=Path, help="Compare a Fraction-based producer report"
    )
    mode.add_argument(
        "--self-check", action="store_true", help="Run without a producer report"
    )
    args = parser.parse_args()
    values = compute_values()
    internal = verify_internal(values)
    result: dict[str, object] = {
        "schema": "pade-triple-budget-integer-verifier-v1",
        "result": "passed",
        "arithmetic": "integer pairs, gcd and exact cross multiplication",
        "verified_value_count": len(values),
        "values": values,
        "internal_checks": internal,
        "scope": (
            "Exact scalar and polynomial certificates only. No factorial "
            "enumeration, floating-point approximation, Lean build or "
            "verification of the general analytic theorem."
        ),
    }
    if args.check is not None:
        result["producer_certificate_sha256"] = verify_certificate(args.check, values)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
