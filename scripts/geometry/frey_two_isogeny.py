#!/usr/bin/env python3
"""Exact explicit-catalogue checks for the factorial Frey 2-isogeny component.

This producer uses the closed coefficient formulae in the research note. The
independent verifier enumerates all rational kernels without this catalogue.
No floating-point arithmetic, elliptic-curve package, or project import is used.
"""

# --- Imports --- #
import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import (
    Any,  # Heterogeneous JSON rows contain model labels, counts and lists.
)


# --- Arithmetic checks --- #
################################################################
def square_root(value: int) -> int | None:
    """Return an exact nonnegative square root if it exists."""
    if value < 0:
        return None
    root = isqrt(value)
    return root if root * root == value else None


################################################################
def j_invariant(quadratic: int, linear: int) -> Fraction:
    """Return j of y^2=x^3+quadratic*x^2+linear*x."""
    denominator = linear**2 * (quadratic**2 - 4 * linear)
    if denominator == 0:
        raise ValueError("singular model")
    return Fraction(256 * (quadratic**2 - 3 * linear) ** 3, denominator)


################################################################
def catalogue(signed_even: int) -> list[tuple[str, int, int]]:
    """List the explicit models, permitting a common quadratic twist."""
    if signed_even == 0 or signed_even % 32:
        raise ValueError("A must be a nonzero multiple of 32")
    a = signed_even
    upper = a + 1 if a > 0 else -a
    models = [
        ("central", 1 - a, -a),
        ("at_zero", 2 * (a - 1), (a + 1) ** 2),
        ("at_A", -2 * (2 * a + 1), 1),
        ("at_minus_one", 2 * (a + 2), a**2),
    ]
    t = square_root(upper)
    if t is not None:
        models.extend(
            [
                ("square_minus", 2 * (t * t - 6 * t + 1), (t + 1) ** 4),
                ("square_plus", 2 * (t * t + 6 * t + 1), (t - 1) ** 4),
            ]
        )
        s = square_root(t)
        if s is not None:
            left, right = (s - 1) ** 4, (s + 1) ** 4
            models.extend(
                [
                    ("fourth_minus", 2 * (right - 2 * left), right**2),
                    ("fourth_plus", 2 * (left - 2 * right), left**2),
                ]
            )
    return models


################################################################
def record(signed_even: int) -> dict[str, Any]:
    """Produce a canonical mathematical row for an admissible A."""
    a = signed_even
    upper = a + 1 if a > 0 else -a
    t = square_root(upper)
    s = square_root(t) if t is not None else None
    category = (
        "nonsquare"
        if t is None
        else "square_not_fourth"
        if s is None
        else "fourth_power"
    )
    models = catalogue(a)
    values = sorted(j_invariant(b, c) for _, b, c in models)
    if len(set(values)) != len(values):
        raise AssertionError(("coincident j-values", a))
    magnitudes = sorted(value.denominator for value in values)
    full_two = sum(square_root(b * b - 4 * c) is not None for _, b, c in models)
    expected = {
        "nonsquare": (4, 1),
        "square_not_fourth": (6, 2),
        "fourth_power": (8, 3),
    }[category]
    if (len(values), full_two) != expected:
        raise AssertionError(("wrong component shape", a, full_two))
    return {
        "A": a,
        "upper": upper,
        "class_expected": category,
        "vertex_count": len(values),
        "full_two_vertex_count": full_two,
        "j_values": [[str(v.numerator), str(v.denominator)] for v in values],
        "discriminant_magnitudes": [str(v) for v in magnitudes],
        "maximum_discriminant": str(max(magnitudes)),
    }


################################################################
def parity_maxima(a: int) -> tuple[list[int], list[str]]:
    """Evaluate the closed maximum formula independently of j cancellation."""
    b = a + 1 if a > 0 else -a
    initial = abs(a) * abs(a + 1) ** 4 // 16
    candidates, labels = [initial], ["M0"]
    t = square_root(b)
    if t is not None:
        if t % 2 == 0:
            first = t * (t - 1) ** 2 * (t + 1) ** 8 // 4
        else:
            halves = [(t - 1) // 2, (t + 1) // 2]
            even = next(v for v in halves if v % 2 == 0)
            odd = next(v for v in halves if v % 2)
            first = t * even**2 * odd**8 // 16
        candidates.append(first)
        labels.append("M1")
        s = square_root(t)
        if s is not None:
            if s % 2 == 0:
                second = s * (s * s + 1) * (s - 1) ** 4 * (s + 1) ** 16 // 2
            else:
                halves = [(s - 1) // 2, (s + 1) // 2]
                even = next(v for v in halves if v % 2 == 0)
                odd = next(v for v in halves if v % 2)
                second = s * (s * s + 1) * even**4 * odd**16 // 32
            candidates.append(second)
            labels.append("M2")
    return candidates, labels


################################################################
def sample_indices(k_limit: int, t_limit: int, s_limit: int) -> list[int]:
    """Build the stated finite experiment, deduplicating overlapping families."""
    result = {sign * 32 * k for k in range(1, k_limit + 1) for sign in (-1, 1)}
    for exponent, limit in [(2, t_limit), (4, s_limit)]:
        for base in range(2, limit + 1):
            upper = base**exponent
            a = upper - 1 if upper % 2 else -upper
            if a % 32 == 0:
                result.add(a)
    return sorted(result)


################################################################
def run(
    k_limit: int, t_limit: int, s_limit: int
) -> tuple[dict[str, object], list[dict[str, Any]]]:
    """Run the exact catalogue and parity-formula comparison."""
    digest = hashlib.sha256()
    counts: Counter[str] = Counter()
    winners: Counter[str] = Counter()
    rows = []
    examples = {
        -32,
        32,
        -64,
        224,
        -256,
        2400,
        4095,
        -4096,
        1023**2 - 1,
        1025**2 - 1,
        2047**4 - 1,
        2049**4 - 1,
    }
    selected = []
    for a in sample_indices(k_limit, t_limit, s_limit):
        row = record(a)
        candidates, labels = parity_maxima(a)
        if max(candidates) != int(row["maximum_discriminant"]):
            raise AssertionError(("maximum formula fails", a, candidates, row))
        best = ",".join(
            label
            for label, value in zip(labels, candidates, strict=False)
            if value == max(candidates)
        )
        counts[row["class_expected"]] += 1
        winners[row["class_expected"] + ":" + best] += 1
        digest.update(
            (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode()
        )
        rows.append(row)
        if a in examples:
            selected.append(row)
    report = {
        "method": "explicit model catalogue and independent parity maximum formula",
        "parameters": {"k_limit": k_limit, "t_limit": t_limit, "s_limit": s_limit},
        "case_count": len(rows),
        "class_counts": dict(sorted(counts.items())),
        "maximum_winner_counts": dict(sorted(winners.items())),
        "canonical_rows_sha256": digest.hexdigest(),
        "examples": selected,
    }
    return report, rows


# --- Entry point --- #
################################################################
def main() -> None:
    """Write deterministic summary data, optionally retaining all exact rows."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k-limit", type=int, default=256)
    parser.add_argument("--t-limit", type=int, default=4096)
    parser.add_argument("--s-limit", type=int, default=4096)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--full-output", type=Path)
    args = parser.parse_args()
    if min(args.k_limit, args.t_limit, args.s_limit) < 1:
        parser.error("limits must be positive")
    report, rows = run(args.k_limit, args.t_limit, args.s_limit)
    serialized = json.dumps(report, sort_keys=True, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized)
    else:
        print(serialized, end="")
    if args.full_output:
        args.full_output.parent.mkdir(parents=True, exist_ok=True)
        args.full_output.write_text(
            json.dumps({"cases": rows}, sort_keys=True, indent=2) + "\n"
        )


if __name__ == "__main__":
    main()
