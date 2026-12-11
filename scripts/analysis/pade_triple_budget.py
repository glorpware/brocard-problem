#!/usr/bin/env python3
"""Produce exact rational budgets for the explicit exponent-64 triple cutoff.

This is a finite certificate of the scalar constants in
docs/research/D3-explicit-triple-cutoff.md, not an exhaustive factorial
search or a proof of its analytic hypotheses. The independent checker
uses integer pairs and cross-multiplication rather than Fraction.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from typing import TypedDict

# --- Types --- #


################################################################
class Certificate(TypedDict):
    """Exact rational pairs and the inequalities checked for the cutoff."""

    schema: str
    values: dict[str, list[int]]
    checks: dict[str, bool]
    scope: str


# --- Helpers --- #


################################################################
def certificate() -> Certificate:
    """Derive all recorded rational values from the displayed proof inputs."""
    height = Q(1, 288) + Q(49, 45000) + Q(1, 90000 * 576)
    height += Q(15, 64) * Q(1001, 1000)
    prefactor = 1 + Q(6, 25) + Q(201, 1000) + 2 * Q(1, 1000)
    decay = Q(44, 15) * Q(191, 192)
    first = Q(29, 20) * Q(343, 1000) + Q(1, 10000) - Q(499, 1000)
    second = Q(501, 1000) - (Q(35, 12) - Q(29, 20)) * Q(342, 1000)
    root_lower = Q(1, 2) - Q(1, 2 * 576)
    rank_log = Q(201, 1000) * Q(1, 3) * Q(2, 576)
    initial_second = Q(501, 1000) - (Q(35, 12) - Q(29, 20)) * Q(339, 1000)
    values = {
        "height": height,
        "height_slack": Q(6, 25) - height,
        "prefactor": prefactor,
        "prefactor_slack": Q(29, 20) - prefactor,
        "decay": decay,
        "decay_slack": decay - Q(35, 12),
        "first_exponent": first,
        "second_exponent": second,
        "root_lower": root_lower,
        "root_lower_slack": root_lower - Q(499, 1000),
        "rank_log_bound": rank_log,
        "rank_log_slack": Q(1, 1000) - rank_log,
        "initial_degree_second_exponent": initial_second,
    }
    checks = {
        "height_below_6_over_25": height < Q(6, 25),
        "prefactor_below_29_over_20": prefactor < Q(29, 20),
        "decay_above_35_over_12": decay > Q(35, 12),
        "first_exponent_equals_minus_31_over_20000": first == -Q(31, 20000),
        "second_exponent_equals_minus_3_over_5000": second == -Q(3, 5000),
        "root_lower_above_499_over_1000": root_lower > Q(499, 1000),
        "rank_log_below_1_over_1000": rank_log < Q(1, 1000),
        "initial_conservative_budget_fails": initial_second > 0,
    }
    if not all(checks.values()):
        raise ArithmeticError("A required scalar inequality failed")
    return {
        "schema": "pade-triple-budget-v1",
        "values": {
            key: [value.numerator, value.denominator] for key, value in values.items()
        },
        "checks": checks,
        "scope": (
            "Finite rational arithmetic in the exponent-64 written proof. "
            "No factorial enumeration or Lean build. The positive initial budget "
            "only rejects that conservative parameter envelope, not the theorem "
            "or a potentially sharper analysis of the original degree choice."
        ),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Write or reproduce the deterministic scalar certificate."""
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--output", type=Path)
    group.add_argument("--check", type=Path)
    args = parser.parse_args()
    result = certificate()
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    elif args.check:
        if args.check.read_text() != text:
            raise ArithmeticError("Certificate differs from exact recomputation")
    else:
        print(text, end="")
    if args.output or args.check:
        print(
            json.dumps(
                {
                    "result": "passed",
                    "checks": len(result["checks"]),
                    "certificate": str(args.output or args.check),
                },
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
