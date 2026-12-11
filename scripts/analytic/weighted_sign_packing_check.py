#!/usr/bin/env python3
"""Exact, factorial-independent checks of weighted aligned sign packing.

Uses only rational arithmetic from the Python standard library.  The exhaustive
part checks every subset of the 8 sign rows on 3 residual coordinates, for all
residual weights in {0, 1, 2}^3 and aligned weights in {0, 1, 4}.

The balanced-column constructions certify sharpness of both parity cases.
These finite checks supplement the proof in packing-review.md; they are not a
proof of the general theorem or of any assertion about Brown numbers.
"""

# --- Imports --- #
import json
from collections.abc import Sequence
from fractions import Fraction as Q
from itertools import combinations, product

# --- Helpers --- #


################################################################
def inner(x: tuple[int, ...], y: tuple[int, ...], weights: Sequence[Q]) -> Q:
    """Compute the weighted inner product of two sign rows."""
    return sum((w * a * b for w, a, b in zip(weights, x, y, strict=False)), Q(0))


################################################################
def sharp_maximum(total: Q, aligned: Q, ceiling: Q) -> int:
    """Compute the largest size permitted by the parity bound."""
    assert total >= aligned >= 0
    assert ceiling < aligned
    ratio = (total - ceiling) / (aligned - ceiling)
    return max(1, 2 * (ratio // 2))


################################################################
def check(
    rows: Sequence[tuple[int, ...]], weights: Sequence[Q | int], ceiling: Q | int
) -> tuple[Q, Q, Q]:
    """Check assumptions and both versions of the energy inequality exactly."""
    rational_weights = tuple(map(Q, weights))
    ceiling = Q(ceiling)
    k = len(rows)
    assert all(w >= 0 for w in rational_weights)
    assert all(len(row) == len(rational_weights) for row in rows)
    assert all(value in (-1, 1) for row in rows for value in row)
    assert all(row[0] == 1 for row in rows)
    aligned, total = rational_weights[0], sum(rational_weights, Q(0))
    assert ceiling < aligned
    pairs = [
        inner(rows[i], rows[j], rational_weights)
        for i in range(k)
        for j in range(i + 1, k)
    ]
    assert all(value <= ceiling for value in pairs)
    energy = sum(
        (w * sum(row[j] for row in rows) ** 2 for j, w in enumerate(rational_weights)),
        Q(0),
    )
    assert energy == k * total + 2 * sum(pairs, Q(0))
    lower = aligned * k * k + (k % 2) * (total - aligned)
    upper = k * total + k * (k - 1) * ceiling
    assert lower <= energy <= upper
    delta, residual = aligned - ceiling, total - aligned
    assert (k - k % 2) * residual >= k * (k - 1) * delta
    if k:
        assert k <= (total - ceiling) / delta
    if k >= 3 and k % 2:
        assert k <= residual / delta
    assert k <= sharp_maximum(total, aligned, ceiling)
    return energy, lower, upper


################################################################
def balanced_rows(
    k: int, aligned: Q = Q(3), residual: Q = Q(7)
) -> tuple[list[tuple[int, ...]], list[Q], Q]:
    """Give every balanced (or nearest-balanced) sign column equal weight."""
    assert k >= 2
    columns = list(combinations(range(k), k // 2))
    column_sets = list(map(set, columns))
    rows = [
        tuple([1] + [1 if i in column else -1 for column in column_sets])
        for i in range(k)
    ]
    weights = [Q(aligned)] + [Q(residual) / len(columns)] * len(columns)
    divisor = k - 1 if k % 2 == 0 else k
    ceiling = Q(aligned) - Q(residual) / divisor
    return rows, weights, ceiling


################################################################
# Count eligible masks once even when they admit two test ceilings.
def exhaustive_small() -> dict[str, int]:
    """Test all eligible subsets in three residual dimensions."""
    residual_rows = list(product((-1, 1), repeat=3))
    checked = eligible_subsets = 0
    for residual_weights in product((0, 1, 2), repeat=3):
        for aligned in (0, 1, 4):
            weights = (Q(aligned), *map(Q, residual_weights))
            for mask in range(1 << len(residual_rows)):
                rows = [
                    (1, *residual_rows[i])
                    for i in range(len(residual_rows))
                    if mask >> i & 1
                ]
                ceilings: tuple[Q, ...]
                if len(rows) < 2:
                    ceilings = (Q(aligned) - 1,)
                else:
                    best_ceiling = max(
                        inner(x, y, weights) for x, y in combinations(rows, 2)
                    )
                    if best_ceiling >= aligned:
                        continue
                    ceilings = (best_ceiling, (best_ceiling + aligned) / 2)
                eligible_subsets += 1
                for ceiling in ceilings:
                    check(rows, weights, ceiling)
                    checked += 1
    return {
        "weight_choices": 81,
        "subsets_per_weight_choice": 256,
        "eligible_subsets": eligible_subsets,
        "exact_ceiling_checks": checked,
    }


################################################################
def sharpness() -> list[dict[str, object]]:
    """Check balanced-column equality and the sharp cap for each parity."""
    cases = []
    for k in range(2, 13):
        rows, weights, ceiling = balanced_rows(k)
        energy, lower, upper = check(rows, weights, ceiling)
        assert energy == lower == upper
        assert all(inner(x, y, weights) == ceiling for x, y in combinations(rows, 2))
        maximum = sharp_maximum(sum(weights, Q(0)), weights[0], ceiling)
        assert maximum == (k if k % 2 == 0 else k + 1)
        if k % 2:
            next_rows, next_weights, next_ceiling = balanced_rows(k + 1)
            assert next_ceiling == ceiling
            check(next_rows, next_weights, ceiling)
        cases.append(
            {
                "rows": k,
                "residual_columns": len(weights) - 1,
                "pair_ceiling": str(ceiling),
                "sharp_maximum_for_these_scalars": int(maximum),
            }
        )
    return cases


################################################################
def parity_and_boundary_cases() -> dict[str, object]:
    """Check the parity improvement and the need for a strict ceiling."""
    # The unrefined ratio permits 3, but sign parity forces at most 2.
    assert (Q(3) - 0) / (Q(1) - 0) == 3
    assert sharp_maximum(Q(3), Q(1), Q(0)) == 2
    check([(1, 1), (1, -1)], [1, 2], 0)
    # Empty families, single rows, no residual mass, and a zero aligned weight.
    check([], [5, 0], 4)
    check([(1, -1)], [5, 0], 4)
    check([(1, 1), (1, -1)], [0, 3], -2)
    assert sharp_maximum(Q(5), Q(5), Q(4)) == 1
    # The strict inequality E < a is essential. Orthogonal Hadamard rows
    # have pair inner products exactly a for arbitrarily large powers of 2,
    # while a=3, residual mass=7, and total mass=10 remain fixed.
    hadamard = [[1]]
    orders = []
    for _ in range(5):
        order = len(hadamard)
        rows = [(1, *row) for row in hadamard]
        weights = [Q(3)] + [Q(7, order)] * order
        assert sum(weights) == 10
        assert all(inner(x, y, weights) == 3 for x, y in combinations(rows, 2))
        orders.append(order)
        hadamard = [row + row for row in hadamard] + [
            row + [-value for value in row] for row in hadamard
        ]
    return {
        "parity_example": {
            "M": 3,
            "a": 1,
            "E": 0,
            "ordinary_ratio": 3,
            "sharp_maximum": 2,
        },
        "E_equals_a_unbounded_family_orders": orders,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the weighted sign checks as JSON."""
    result = {
        "status": "all exact checks passed",
        "arithmetic": "fractions.Fraction; no factorial input",
        "exhaustive": exhaustive_small(),
        "balanced_column_equalities": sharpness(),
        "boundary_cases": parity_and_boundary_cases(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
