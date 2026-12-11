#!/usr/bin/env python3
"""Exact synthetic checks for the aligned weighted-sign packing inequality.

The packing tests use only integer signs and rational coordinate weights.  The
separate Decimal diagnostics check the integer block construction; no factorial
values or Brocard-solution data are used anywhere in this file.

Run from the repository: python3 scripts/analytic/check_sign_packing.py
"""

# --- Imports --- #
from __future__ import annotations

import json
import math
from collections.abc import Sequence
from decimal import ROUND_FLOOR, Decimal, localcontext
from fractions import Fraction as Q
from itertools import combinations, product

# --- Helpers --- #


################################################################
def inner(a: tuple[int, ...], b: tuple[int, ...], weights: Sequence[Q]) -> Q:
    """Compute the weighted inner product of two sign rows."""
    return sum((w * x * y for w, x, y in zip(weights, a, b, strict=False)), Q(0))


################################################################
def universal_cap(total: Q, aligned: Q, error: Q) -> int:
    """Round the aligned packing bound down with the parity correction."""
    delta = aligned - error
    assert delta > 0
    return max(1, 2 * math.floor((total - error) / (2 * delta)))


################################################################
def verify(rows: Sequence[tuple[int, ...]], weights: Sequence[Q], error: Q) -> bool:
    """Verify all claimed inequalities for one admissible rational instance."""
    assert weights
    assert all(w >= 0 for w in weights)
    assert all(len(row) == len(weights) for row in rows)
    assert all(x in (-1, 1) for row in rows for x in row)
    assert len({row[0] for row in rows}) <= 1
    k = len(rows)
    total, aligned = sum(weights, Q(0)), weights[0]
    tail, delta = total - aligned, aligned - error
    assert delta > 0
    ips = [inner(rows[i], rows[j], weights) for i in range(k) for j in range(i)]
    assert all(ip <= error for ip in ips)

    # This identity is checked by direct coordinate sums and direct pair sums.
    norm = sum(
        (w * sum(row[j] for row in rows) ** 2 for j, w in enumerate(weights)), Q(0)
    )
    assert norm == k * total + 2 * sum(ips, Q(0))
    assert norm >= k * k * aligned + (k % 2) * tail
    assert norm <= k * total + k * (k - 1) * error

    # A single division-free inequality includes the empty and singleton cases.
    lhs = k * (k - 1) * (total - error)
    rhs = 4 * (k * k // 4) * tail
    assert lhs <= rhs
    if k:
        assert k * delta <= total - error
    if k >= 2 and k % 2 == 0:
        assert (k - 1) * delta <= tail
    if k >= 3 and k % 2:
        assert k * delta <= tail
    assert k <= universal_cap(total, aligned, error)
    return lhs == rhs


################################################################
def balanced_rows(k: int, aligned: Q, tail: Q) -> tuple[list[tuple[int, ...]], list[Q]]:
    """Every balanced cut is one coordinate, with equal rational weight."""
    assert k >= 2
    cuts = list(combinations(range(k), k // 2))
    weight = tail / len(cuts)
    cut_sets = [set(cut) for cut in cuts]
    rows = [tuple([1] + [1 if i in cut else -1 for cut in cut_sets]) for i in range(k)]
    return rows, [aligned] + [weight] * len(cuts)


################################################################
# The valid error levels depend on both the chosen subset and its weights.
def exhaustive_small_instances() -> dict[str, object]:
    """Check every admissible subset in up to three residual dimensions."""
    checked = 0
    admissible_families = 0
    for d in range(4):
        universe = [(1, *signs) for signs in product((-1, 1), repeat=d)]
        for raw_weights in product((1, 2, 3), repeat=d + 1):
            weights = list(map(Q, raw_weights))
            for mask in range(1 << len(universe)):
                rows = [row for i, row in enumerate(universe) if mask >> i & 1]
                if len(rows) < 2:
                    errors = [weights[0] - Q(1), weights[0] - Q(7, 3)]
                else:
                    largest = max(
                        inner(a, b, weights) for a, b in combinations(rows, 2)
                    )
                    if largest >= weights[0]:
                        continue
                    errors = [largest, (largest + weights[0]) / 2]
                admissible_families += 1
                for error in errors:
                    verify(rows, weights, error)
                    checked += 1
    return {
        "admissible_families": admissible_families,
        "exact_inequality_checks": checked,
        "residual_dimensions": [0, 1, 2, 3],
        "positive_integer_weights": [1, 2, 3],
    }


################################################################
def equality_examples() -> dict[str, object]:
    """Construct balanced cuts attaining the packing inequality."""
    examples = []
    for k in range(2, 11):
        aligned = Q(1)
        tail = Q(k - 1 if k % 2 == 0 else k)
        error = Q(0)
        rows, weights = balanced_rows(k, aligned, tail)
        assert verify(rows, weights, error)
        assert all(inner(a, b, weights) == error for a, b in combinations(rows, 2))
        examples.append(
            {
                "rows": k,
                "coordinates": len(weights),
                "M": str(aligned + tail),
                "w": str(aligned),
                "E": str(error),
                "sharp_inequality_equality": True,
                "ordinary_gram_bound_equality": k % 2 == 0,
            }
        )

    # The odd-parity improvement is strict here: the ordinary bound permits 5,
    # whereas every sign family has at most 4 rows.  Four rows are attainable.
    rows, weights = balanced_rows(4, Q(1), Q(4))
    verify(rows, weights, Q(0))
    assert universal_cap(Q(5), Q(1), Q(0)) == 4

    # Nonzero E and negative E also attain the ordinary even-row bound.
    for tail, error in [(Q(3, 2), Q(1, 2)), (Q(6), Q(-1))]:
        rows, weights = balanced_rows(4, Q(1), tail)
        assert verify(rows, weights, error)

    return {
        "balanced_cut_equalities": examples,
        "strict_parity_example": {
            "M": 5,
            "w": 1,
            "E": 0,
            "ordinary_cap": 5,
            "sharp_cap": 4,
        },
        "additional_even_equalities": [
            {"K": 4, "M": "5/2", "w": "1", "E": "1/2"},
            {"K": 4, "M": "7", "w": "1", "E": "-1"},
        ],
    }


################################################################
# Each parameter triple sets its own row count and balanced construction.
def cap_attainment_grid() -> dict[str, int]:
    """Test attainment of the integer cap across a rational parameter grid."""
    checked = 0
    rows: Sequence[tuple[int, ...]]
    for aligned in map(Q, (0, 1, 3)):
        for delta in (Q(1, 3), Q(1), Q(2)):
            error = aligned - delta
            for tail in (delta * Q(j, 2) for j in range(19)):
                k = universal_cap(aligned + tail, aligned, error)
                if k == 1:
                    rows, weights = [(1, 1)], [aligned, tail]
                else:
                    rows, weights = balanced_rows(k, aligned, tail)
                verify(rows, weights, error)
                checked += 1
    return {
        "parameter_triples": checked,
        "every_universal_integer_cap_attained": True,
        "includes_zero_tail_and_zero_aligned_weight": True,
    }


################################################################
def edge_cases() -> dict[str, object]:
    """Test small families, zero weights and the non-strict error boundary."""
    count = 0
    rows: Sequence[tuple[int, ...]]
    for rows in ([], [(1,)], [(-1,)]):
        verify(rows, [Q(2)], Q(1))
        count += 1
    for rows in ([], [(1, -1, 1)]):
        verify(rows, [Q(1), Q(0), Q(3)], Q(-5))
        count += 1
    # E=w does not give a finite cap: any even size has a balanced construction.
    boundary_sizes = [2, 4, 6, 8, 10]
    for k in boundary_sizes:
        rows, weights = balanced_rows(k, Q(1), Q(1))
        assert all(inner(a, b, weights) <= Q(1) for a, b in combinations(rows, 2))
    return {
        "empty_singleton_checks": count,
        "E_equals_w_unbounded_family_demonstrations": boundary_sizes,
    }


################################################################
# Use one decimal context for endpoints, local caps and the final bound.
def block_diagnostic(endpoint: int) -> dict[str, object]:
    """Diagnostic only: the report supplies the proof for every real endpoint."""
    with localcontext() as ctx:
        ctx.prec = 70
        ln2 = Decimal(2).ln()
        start = 64
        block_count = 0
        local_cap_sum = 0
        minimum_fractional_distance = Decimal(1)
        final = None
        while start <= endpoint:
            n = Decimal(start)
            length_bound = n / (10 * (2 * n).ln())
            h = int(length_bound.to_integral_value(rounding=ROUND_FLOOR))
            fractional = length_bound - h
            minimum_fractional_distance = min(
                minimum_fractional_distance, fractional, 1 - fractional
            )
            stop = min(endpoint, start + h)
            next_start = start + h + 1
            assert h >= 1
            assert stop >= start
            assert Decimal(stop - start) <= length_bound
            assert stop == endpoint or next_start == stop + 1
            w = (n - start.bit_count() - 2) * ln2
            e = Decimal(stop - start) * (2 * n).ln() + 4 * ln2
            assert w >= n / 2
            assert e <= n / 4
            local_cap = (
                int(((4 * n.ln() - 1) / 2).to_integral_value(rounding=ROUND_FLOOR)) * 2
            )
            assert local_cap >= 1
            local_cap_sum += min(stop - start + 1, local_cap)
            if stop < endpoint:
                potential_increment = (
                    Decimal(40)
                    / 3
                    * ((2 * Decimal(next_start)).ln() ** 3 - (2 * n).ln() ** 3)
                )
                assert Decimal(local_cap) <= potential_increment
            block_count += 1
            final = {
                "start": start,
                "end": stop,
                "full_window_H": h,
                "actual_H": stop - start,
                "is_truncated": stop < start + h,
            }
            start = next_start
        x = Decimal(endpoint)
        proved_bound_above_63 = (
            Decimal(40) / 3 * ((2 * x).ln() ** 3 - Decimal(128).ln() ** 3)
            + 4 * x.ln()
            - 1
        )
        assert local_cap_sum <= proved_bound_above_63
        return {
            "endpoint": endpoint,
            "blocks": block_count,
            "sum_of_integer_local_caps_including_cardinality_cap": local_cap_sum,
            "proved_real_bound_above_63": str(proved_bound_above_63),
            "last_block": final,
            "minimum_floor_boundary_distance": str(minimum_fractional_distance),
        }


################################################################
# A single endpoint tracks continuity across both block and shell boundaries.
def dyadic_block_diagnostic(endpoint: int) -> dict[str, object]:
    """Verify coverage and sum local caps shell by shell."""
    with localcontext() as ctx:
        ctx.prec = 70
        a = Decimal(2).ln()
        j = 6
        previous_end = 63
        block_count = 0
        covered = 0
        cap_sum = 0
        final = None
        while 2**j <= endpoint:
            base = 2**j
            shell_end = min(2 * base - 1, endpoint)
            width_bound = Decimal(base) / (10 * Decimal(2 * base).ln())
            h = int(width_bound.to_integral_value(rounding=ROUND_FLOOR))
            length = h + 1
            start = base
            shell_count = 0
            while start <= shell_end:
                stop = min(start + length - 1, shell_end)
                n = Decimal(start)
                assert start == previous_end + 1
                assert 0 <= stop - start <= h
                assert Decimal(stop - start) <= n / (10 * (2 * n).ln())
                w = (n - start.bit_count() - 2) * a
                e = Decimal(stop - start) * (2 * n).ln() + 4 * a
                assert w >= n / 2
                assert e <= n / 4
                local_cap = (
                    int(((4 * n.ln() - 1) / 2).to_integral_value(rounding=ROUND_FLOOR))
                    * 2
                )
                cap_sum += min(stop - start + 1, local_cap)
                covered += stop - start + 1
                block_count += 1
                shell_count += 1
                previous_end = stop
                final = {
                    "shell_exponent": j,
                    "shell_base": base,
                    "shell_end": shell_end,
                    "start": start,
                    "end": stop,
                    "full_window_H": h,
                    "actual_H": stop - start,
                    "is_truncated": stop < start + h,
                }
                start += length
            assert shell_count == (shell_end - base + 1 + length - 1) // length
            assert shell_count < 10 * Decimal(2 * base).ln() + 1
            j += 1
        assert previous_end == endpoint
        assert covered == endpoint - 63
        return {
            "endpoint": endpoint,
            "blocks": block_count,
            "covered_integer_indices": covered,
            "sum_of_integer_local_caps_including_cardinality_cap": cap_sum,
            "last_block": final,
        }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print rational packing checks and decimal block diagnostics."""
    report = {
        "arithmetic": "exact Fraction for packing; Decimal(70) for block diagnostics",
        "factorial_or_Brocard_solution_data_used": False,
        "exhaustive": exhaustive_small_instances(),
        "equality": equality_examples(),
        "cap_attainment": cap_attainment_grid(),
        "edge_cases": edge_cases(),
        "block_diagnostics": [
            block_diagnostic(n) for n in (64, 65, 66, 127, 128, 1000, 10**6, 10**12)
        ],
        "dyadic_block_diagnostics": [
            dyadic_block_diagnostic(n)
            for n in (64, 65, 66, 127, 128, 1000, 10**6, 10**12)
        ],
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
