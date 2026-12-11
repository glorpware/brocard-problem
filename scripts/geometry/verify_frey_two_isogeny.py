#!/usr/bin/env python3
"""Independently enumerate the rational 2-isogeny component of a Frey curve.

The input is E_A: y^2 = x(x-A)(x+1), where 32 divides nonzero A.
Every rational root of every discovered cubic supplies a degree-2 quotient.
The queue is exhausted: no prescribed depth or graph size establishes
completeness. Curves are identified by an exact Q-isomorphism test on c4,c6;
the j-invariant is only an indexing aid, so twists are not silently merged.

All arithmetic is integral or fractions.Fraction, using the standard library.
There is no import of the companion producer or its formula tables.
The interpretation of denominator(j) as |Delta_min| uses semistability of
the starting curve and invariance of its conductor under isogeny.

Primary inputs: Dokchitser--Dokchitser, arXiv:1208.5519v4, Theorem 2.2
(quotient formula) and Theorem 5.1(2) (multiplicative discriminants).
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, deque
from contextlib import nullcontext
from copy import deepcopy
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from typing import Any


# --- Arithmetic checks --- #
################################################################
def rational_square(value: Fraction) -> bool:
    """Decide squareness in Q without floating point."""
    if value < 0:
        return False
    return (
        isqrt(value.numerator) ** 2 == value.numerator
        and isqrt(value.denominator) ** 2 == value.denominator
    )


################################################################
def integer_root(value: int, degree: int) -> int:
    """Floor of a nonnegative integer's degree-th root."""
    if value < 0 or degree < 1:
        raise ValueError("invalid root")
    if value < 2:
        return value
    lower = 0
    upper = 1 << ((value.bit_length() + degree - 1) // degree)
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle**degree <= value:
            lower = middle
        else:
            upper = middle
    return lower if upper**degree > value else upper


################################################################
def rational_power(value: Fraction, degree: int) -> bool:
    """Check the numerator and denominator for exact powers."""
    if value < 0:
        return False
    return bool(
        integer_root(value.numerator, degree) ** degree == value.numerator
        and integer_root(value.denominator, degree) ** degree == value.denominator
    )


################################################################
def cubic_data(b: int, c: int) -> dict[str, Any]:
    """Invariants of y^2=x^3+b*x^2+c*x, independently expanded."""
    b2 = 4 * b
    b4 = 2 * c
    b6 = 0
    b8 = -(c * c)
    c4 = b2 * b2 - 24 * b4
    c6 = -(b2**3) + 36 * b2 * b4 - 216 * b6
    delta = -(b2 * b2) * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
    if delta == 0:
        raise ArithmeticError("singular cubic encountered")
    if c4**3 - c6**2 != 1728 * delta:
        raise AssertionError("invariant identity failed")
    return {
        "b": b,
        "c": c,
        "c4": c4,
        "c6": c6,
        "delta": delta,
        "j": Fraction(c4**3, delta),
    }


################################################################
def rational_roots(b: int, c: int) -> list[int]:
    """All rational roots of the monic integral cubic x(x^2+b*x+c)."""
    roots = [0]
    disc = b * b - 4 * c
    if disc >= 0:
        root = isqrt(disc)
        if root * root == disc:
            if (root - b) % 2:
                raise AssertionError("monic integer quadratic has nonintegral root")
            roots.extend([(-b - root) // 2, (-b + root) // 2])
    roots = sorted(set(roots))
    if len(roots) not in (1, 3):
        raise ArithmeticError("singular cubic or incomplete root enumeration")
    if any(r * (r * r + b * r + c) != 0 for r in roots):
        raise AssertionError("root substitution failed")
    return roots


################################################################
def quotient(b: int, c: int, root: int) -> dict[str, Any]:
    """Translate the selected root to zero, then apply the universal map."""
    if root * (root * root + b * root + c) != 0:
        raise ValueError("kernel is not a point of order two")
    translated_b = b + 3 * root
    translated_c = c + 2 * b * root + 3 * root * root
    return cubic_data(
        -2 * translated_b,
        translated_b * translated_b - 4 * translated_c,
    )


################################################################
def q_isomorphic(left: dict[str, Any], right: dict[str, Any]) -> bool:
    """Check existence of a rational scaling of short Weierstrass equations."""
    if left["j"] != right["j"]:
        return False
    a4, a6 = left["c4"], left["c6"]
    b4, b6 = right["c4"], right["c6"]
    if a4 == 0:
        return b4 == 0 and rational_power(Fraction(a6, b6), 6)
    if a6 == 0:
        return b6 == 0 and rational_power(Fraction(a4, b4), 4)
    if b4 == 0 or b6 == 0:
        return False
    # This candidate is u^2; both invariant equations must also hold.
    scale_squared = Fraction(a6 * b4, b6 * a4)
    return (
        rational_square(scale_squared)
        and Fraction(a4, b4) == scale_squared**2
        and Fraction(a6, b6) == scale_squared**3
    )


################################################################
def same_support(a: int, b: int) -> bool:
    """Compare prime support without factoring either integer."""
    if a < 1 or b < 1:
        raise ValueError("support needs positive integers")
    for first, second in ((a, b), (b, a)):
        while first > 1:
            common = gcd(first, second)
            if common == 1:
                return False
            first //= common
    return True


################################################################
def expected_class(upper: int) -> tuple[str, int]:
    """Classify the expected component by its upper factor."""
    root = isqrt(upper)
    if root * root != upper:
        return "nonsquare", 4
    fourth_root = isqrt(root)
    if fourth_root * fourth_root != root:
        return "square_not_fourth", 6
    return "fourth_power", 8


################################################################
def enumerate_component(a: int) -> dict[str, Any]:
    """Find the entire component by queue exhaustion and verify its prediction."""
    if a == 0 or a % 32:
        raise ValueError("A must be a nonzero multiple of 32")
    upper = a + 1 if a > 0 else -a
    expected, count_expected = expected_class(upper)
    initial = cubic_data(1 - a, -a)
    vertices = [initial]
    buckets: dict[Fraction, list[int]] = {initial["j"]: [0]}
    pending: deque[int] = deque([0])
    edges: set[tuple[int, int]] = set()
    base_product = abs(a * (a + 1))
    while pending:
        index = pending.popleft()
        vertex = vertices[index]
        roots = rational_roots(vertex["b"], vertex["c"])
        vertex["roots"] = roots
        for root in roots:
            target = quotient(vertex["b"], vertex["c"], root)
            target_index = None
            for candidate in buckets.get(target["j"], []):
                if q_isomorphic(target, vertices[candidate]):
                    target_index = candidate
                    break
            if target_index is None:
                target_index = len(vertices)
                vertices.append(target)
                buckets.setdefault(target["j"], []).append(target_index)
                pending.append(target_index)
            if target_index == index:
                raise AssertionError("unexpected rational self-2-isogeny")
            edges.add((min(index, target_index), max(index, target_index)))
            left_delta = vertex["j"].denominator
            right_delta = target["j"].denominator
            # At every multiplicative prime the valuations double or halve.
            if left_delta * right_delta != gcd(left_delta, right_delta) ** 3:
                raise AssertionError("local degree-two discriminant relation failed")
    # The graph has been exhausted before any expected-count assertions.
    for vertex in vertices:
        if not same_support(base_product, vertex["j"].denominator):
            raise AssertionError("semistable conductor support changed")
    if len(edges) != len(vertices) - 1:
        raise AssertionError("the exhausted component is not a tree")
    full_two_count = sum(len(v["roots"]) == 3 for v in vertices)
    if len(vertices) != count_expected:
        raise AssertionError(f"A={a}: count {len(vertices)} != {count_expected}")
    if full_two_count != (count_expected - 2) // 2:
        raise AssertionError(f"A={a}: unexpected number of full-two vertices")
    j_values = sorted(v["j"] for v in vertices)
    deltas = sorted(j.denominator for j in j_values)
    return {
        "A": a,
        "upper": upper,
        "class_expected": expected,
        "vertex_count": len(vertices),
        "full_two_vertex_count": full_two_count,
        "j_values": [[str(j.numerator), str(j.denominator)] for j in j_values],
        "discriminant_magnitudes": [str(delta) for delta in deltas],
        "maximum_discriminant": str(max(deltas)),
    }


################################################################
def parameter_values(
    linear_bound: int, square_bound: int, fourth_bound: int
) -> list[int]:
    """Collect the distinct parameters in the selected ranges."""
    values = {sign * 32 * k for k in range(1, linear_bound + 1) for sign in (-1, 1)}
    for exponent, limit in ((2, square_bound), (4, fourth_bound)):
        for parameter in range(2, limit + 1):
            upper = parameter**exponent
            a = upper - 1 if upper % 2 else -upper
            if a % 32 == 0:
                values.add(a)
    return sorted(values)


################################################################
def canonical_row(row: dict[str, Any]) -> str:
    """Serialize a stable comparison row."""
    return json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n"


################################################################
def run(args: argparse.Namespace) -> dict[str, Any]:
    """Traverse each component and accumulate its checksum."""
    values = (
        sorted(set(args.a))
        if args.a is not None
        else parameter_values(args.linear_bound, args.square_bound, args.fourth_bound)
    )
    digest = hashlib.sha256()
    class_counts: Counter[str] = Counter()
    vertex_counts: Counter[int] = Counter()
    full_two_counts: Counter[int] = Counter()
    examples: list[dict[str, Any]] = []
    example_values = {
        -4096,
        -256,
        -64,
        -32,
        32,
        224,
        2400,
        1046528,
        1050624,
        17557851463680,
        17626570956800,
    }
    with (
        Path(args.full_output).open("w", encoding="utf-8")
        if args.full_output
        else nullcontext()
    ) as full_output:
        for a in values:
            row = enumerate_component(a)
            serialized = canonical_row(row)
            digest.update(serialized.encode("utf-8"))
            class_counts[row["class_expected"]] += 1
            vertex_counts[row["vertex_count"]] += 1
            full_two_counts[row["full_two_vertex_count"]] += 1
            if a in example_values or args.a is not None:
                examples.append(row)
            if full_output is not None:
                full_output.write(serialized)
    return {
        "schema": "frey-two-isogeny-v1",
        "method": "independent_breadth_first_quotients",
        "parameters": {
            "k_limit": args.linear_bound,
            "t_limit": args.square_bound,
            "s_limit": args.fourth_bound,
            "explicit_A": sorted(set(args.a)) if args.a is not None else None,
        },
        "case_count": len(values),
        "class_counts": dict(sorted(class_counts.items())),
        "vertex_count_histogram": {str(k): v for k, v in sorted(vertex_counts.items())},
        "full_two_count_histogram": {
            str(k): v for k, v in sorted(full_two_counts.items())
        },
        "canonical_rows_sha256": digest.hexdigest(),
        "examples": examples,
        "checks": {
            "all_rational_two_kernels_exhausted": True,
            "exact_q_isomorphism_deduplication": True,
            "local_discriminant_edge_relations": True,
            "unchanged_conductor_prime_support": True,
            "predicted_graph_counts": True,
        },
    }


################################################################
def compare_summaries(report: dict[str, Any], producer: dict[str, Any]) -> None:
    """Compare mathematical output, ignoring implementation-specific metadata."""
    for key in (
        "case_count",
        "class_counts",
        "canonical_rows_sha256",
        "examples",
    ):
        if producer.get(key) != report[key]:
            raise AssertionError(f"producer mismatch in {key}")


################################################################
def compare_producer(report: dict[str, Any], producer_path: str) -> None:
    """Check the independent report against the catalogue."""
    producer = json.loads(Path(producer_path).read_text(encoding="utf-8"))
    compare_summaries(report, producer)


################################################################
def negative_controls() -> dict[str, bool]:
    """Guard against merging twists, missing duals, or accepting corrupt data.

    These controls use a separate one-curve fixture. All mutations act on deep
    copies, so neither a supplied producer file nor the computed report changes.
    """
    original = cubic_data(-31, -32)
    first = quotient(original["b"], original["c"], 0)
    double_dual = quotient(first["b"], first["c"], 0)
    if not q_isomorphic(original, double_dual):
        raise AssertionError("quotient followed by its dual was not identified")
    for twist in (2, -1):
        twisted = cubic_data(-31 * twist, -32 * twist * twist)
        if original["j"] != twisted["j"]:
            raise AssertionError("quadratic twist did not preserve j")
        if q_isomorphic(original, twisted):
            raise AssertionError(f"nontrivial twist {twist} was merged")

    row = enumerate_component(32)
    fixture: dict[str, Any] = {
        "case_count": 1,
        "class_counts": {row["class_expected"]: 1},
        "canonical_rows_sha256": hashlib.sha256(
            canonical_row(row).encode("utf-8")
        ).hexdigest(),
        "examples": [row],
    }
    unchanged = deepcopy(fixture)
    compare_summaries(fixture, deepcopy(fixture))
    for field in ("case_count", "canonical_rows_sha256", "examples"):
        corrupt = deepcopy(fixture)
        if field == "case_count":
            corrupt[field] += 1
        elif field == "canonical_rows_sha256":
            corrupt[field] = "0" * 64
        else:
            corrupt[field][0]["maximum_discriminant"] = "0"
        try:
            compare_summaries(fixture, corrupt)
        except AssertionError as error:
            if str(error) != f"producer mismatch in {field}":
                raise
        else:
            raise AssertionError(f"corruption of {field} was accepted")
    if fixture != unchanged:
        raise AssertionError("negative controls changed their source fixture")
    return {
        "quotient_followed_by_dual_identified": True,
        "positive_two_twist_same_j_but_not_q_isomorphic": True,
        "negative_one_twist_same_j_but_not_q_isomorphic": True,
        "corrupt_case_count_rejected": True,
        "corrupt_canonical_hash_rejected": True,
        "corrupt_example_maximum_rejected": True,
        "source_fixture_unchanged": True,
    }


# --- Entry point --- #
################################################################
def main() -> None:
    """Run controls and report component verification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", type=int, nargs="+", help="explicit signed A values")
    parser.add_argument("--linear-bound", "--k-limit", type=int, default=256)
    parser.add_argument("--square-bound", "--t-limit", type=int, default=4096)
    parser.add_argument("--fourth-bound", "--s-limit", type=int, default=4096)
    parser.add_argument("--output", help="write summary JSON here, otherwise stdout")
    parser.add_argument(
        "--full-output", help="also write canonical per-case JSONL rows"
    )
    parser.add_argument("--check-producer", help="compare exact summary and examples")
    args = parser.parse_args()
    if min(args.linear_bound, args.square_bound, args.fourth_bound) < 0:
        parser.error("bounds must be nonnegative")
    report = run(args)
    if args.check_producer:
        compare_producer(report, args.check_producer)
    report["negative_controls"] = negative_controls()
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
