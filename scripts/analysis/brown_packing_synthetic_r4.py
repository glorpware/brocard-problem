#!/usr/bin/env python3
"""Exact synthetic checks for an aligned-coordinate weighted sign bound.

This program contains no factorial computation and constructs no Brown solutions.
It exhausts small synthetic weighted sign systems, checks equality constructions,
and checks the integer block construction in the accompanying packing note.
Numerical enumeration supplies finite evidence, not the proof of the theorem.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations, product
from math import comb

# --- Helpers --- #


################################################################
def inner(
    left: tuple[int, ...], right: tuple[int, ...], weights: tuple[int, ...]
) -> int:
    """Compute the weighted inner product of two sign vectors."""
    return sum(
        weight * a * b for weight, a, b in zip(weights, left, right, strict=False)
    )


################################################################
def integer_cap(total: int, aligned: int, ceiling: Fraction) -> int:
    """Largest universally feasible K, allowing arbitrary residual coordinates."""
    if aligned <= 0 or total < aligned or ceiling >= aligned:
        raise ValueError("Require 0 < aligned <= total and ceiling < aligned")
    bound = Fraction(total - ceiling, aligned - ceiling)
    return max(1, 2 * (bound.numerator // (2 * bound.denominator)))


################################################################
def check_system(
    rows: tuple[tuple[int, ...], ...],
    weights: tuple[int, ...],
    ceiling: Fraction,
) -> None:
    """Validate the aligned coordinate and verify the integer packing cap."""
    if not weights or any(weight <= 0 for weight in weights):
        raise ValueError("All coordinate weights must be positive")
    if any(
        len(row) != len(weights) or any(sign not in (-1, 1) for sign in row)
        for row in rows
    ):
        raise ValueError("Rows must have one sign per coordinate")
    if rows and any(row[0] != rows[0][0] for row in rows):
        raise ValueError("The designated coordinate must already be aligned")
    total = sum(weights)
    aligned = weights[0]
    cap = integer_cap(total, aligned, ceiling)
    k = len(rows)
    if not rows:
        return

    pairs = tuple(combinations(rows, 2))
    products = tuple(inner(left, right, weights) for left, right in pairs)
    if any(value > ceiling for value in products):
        raise ValueError("A pair exceeds the supplied inner-product ceiling")

    column_sums = tuple(
        sum(row[column] for row in rows) for column in range(len(weights))
    )
    square_of_sum = sum(
        weight * value * value
        for weight, value in zip(weights, column_sums, strict=False)
    )
    assert square_of_sum == k * total + 2 * sum(products)
    assert square_of_sum <= k * total + k * (k - 1) * ceiling
    assert square_of_sum >= k * k * aligned + (total - aligned if k % 2 else 0)
    assert k <= Fraction(total - ceiling, aligned - ceiling)
    assert k <= cap
    if k > 1 and k % 2:
        assert k <= Fraction(total - aligned, aligned - ceiling)

    # This independent calculation counts differing signs, rather than column sums.
    distances = tuple(
        sum(
            weight for weight, a, b in zip(weights, left, right, strict=False) if a != b
        )
        for left, right in pairs
    )
    assert all(2 * distance >= total - ceiling for distance in distances)
    assert sum(distances) <= (k * k // 4) * (total - aligned)
    assert k * (k - 1) * (total - ceiling) <= 4 * (k * k // 4) * (total - aligned)


################################################################
def exhaustive_small_systems() -> dict[str, int]:
    """Count admissible subsets for small weight profiles."""
    profiles = subsets = admitted = singletons = 0
    for residual_coordinates in range(4):
        universe = tuple(
            (1, *signs) for signs in product((-1, 1), repeat=residual_coordinates)
        )
        for weights in product((1, 2, 3), repeat=residual_coordinates + 1):
            profiles += 1
            pair_products = {
                (i, j): inner(universe[i], universe[j], weights)
                for i, j in combinations(range(len(universe)), 2)
            }
            for size in range(1, len(universe) + 1):
                for indices in combinations(range(len(universe)), size):
                    subsets += 1
                    rows = tuple(universe[index] for index in indices)
                    if size == 1:
                        ceiling = Fraction(weights[0] - 1)
                        singletons += 1
                    else:
                        ceiling = Fraction(
                            max(
                                pair_products[pair] for pair in combinations(indices, 2)
                            )
                        )
                    if ceiling >= weights[0]:
                        continue
                    check_system(rows, weights, ceiling)
                    admitted += 1
    return {
        "positive_integer_weight_profiles": profiles,
        "nonempty_row_subsets_examined": subsets,
        "admissible_systems_checked": admitted,
        "singleton_systems_checked": singletons,
    }


################################################################
def balanced_equality_examples() -> dict[str, int]:
    """Check codes built from every balanced sign column."""
    examples = columns_checked = 0
    for k in range(2, 13):
        plus_sets = tuple(combinations(range(k), k // 2))
        column_count = comb(k, k // 2)
        assert len(plus_sets) == column_count
        rows = tuple(
            (1, *tuple(1 if row in plus else -1 for plus in plus_sets))
            for row in range(k)
        )
        weights = (column_count,) + (1,) * column_count
        residual = column_count
        ceiling = Fraction(column_count) - Fraction(
            residual, k - 1 if k % 2 == 0 else k
        )
        check_system(rows, weights, ceiling)
        assert all(
            inner(left, right, weights) == ceiling
            for left, right in combinations(rows, 2)
        )
        assert k * (k - 1) * (sum(weights) - ceiling) == 4 * (k * k // 4) * residual
        if k % 2 == 0:
            assert integer_cap(sum(weights), weights[0], ceiling) == k
        else:
            assert Fraction(sum(weights) - weights[0], weights[0] - ceiling) == k
        examples += 1
        columns_checked += column_count
    return {"equality_examples": examples, "balanced_residual_columns": columns_checked}


################################################################
def boundary_and_negative_controls() -> dict[str, int]:
    """Exercise degenerate systems and reject invalid inputs."""
    check_system((), (1,), Fraction(0))
    check_system(((1,),), (1,), Fraction(0))
    check_system(((-1,),), (1,), Fraction(0))
    rejected = 0
    for rows, weights, ceiling in (
        (((1, 1), (1, -1), (-1, 1), (-1, -1)), (1, 1), Fraction(0)),
        (((1, 1), (1, -1)), (1, 1), Fraction(1)),
        (((1, 1), (1, -1)), (1, 1), Fraction(-1)),
    ):
        try:
            check_system(rows, weights, ceiling)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("A deliberately invalid hypothesis was accepted")

    # The odd-K refinement is false for even K: M=2, w=1, E=0 admits two rows.
    even_example = ((1, 1), (1, -1))
    check_system(even_example, (1, 1), Fraction(0))
    assert len(even_example) > Fraction(2 - 1, 1 - 0)
    return {
        "empty_or_singleton_controls": 3,
        "invalid_hypotheses_rejected": rejected,
        "even_parity_control": 1,
    }


################################################################
def dyadic_blocks(j: int, upper: int | None = None) -> tuple[tuple[int, int], ...]:
    """Return (N,H) for the disjoint integer windows [N,N+H]."""
    if j < 6:
        raise ValueError("The proved window estimates start at 64")
    lower = 1 << j
    end = min((lower << 1) - 1, (lower << 1) - 1 if upper is None else upper)
    if end < lower:
        return ()
    h = lower // (7 * (j + 1))
    length = h + 1
    return tuple(
        (start, min(start + h, end) - start) for start in range(lower, end + 1, length)
    )


################################################################
def integer_block_checks(max_shell: int) -> dict[str, int]:
    """Check disjoint coverage of complete and clipped dyadic shells."""
    block_count = cases = singleton_last_blocks = empty_cases = 0
    for j in range(6, max_shell + 1):
        lower = 1 << j
        shell_end = (lower << 1) - 1
        h = lower // (7 * (j + 1))
        length = h + 1
        for upper in sorted(
            {
                lower - 2,
                lower - 1,
                lower,
                lower + h,
                lower + length,
                shell_end - 1,
                shell_end,
                shell_end + 1,
            }
        ):
            cases += 1
            end = min(upper, shell_end)
            blocks = dyadic_blocks(j, upper)
            if end < lower:
                assert not blocks
                empty_cases += 1
                continue
            assert blocks[0][0] == lower
            assert blocks[-1][0] + blocks[-1][1] == end
            assert len(blocks) == (end - lower) // length + 1
            assert len(blocks) <= 7 * (j + 1)
            next_start = lower
            cardinality = 0
            for start, width in blocks:
                assert start == next_start
                assert 0 <= width <= h
                assert start >= lower >= 64
                # Exact anchor certificate; admissibility then follows from
                # 10*log(2) < 7 and monotonicity proved in the companion note.
                assert 7 * (j + 1) * width <= lower
                cardinality += width + 1
                next_start = start + width + 1
                block_count += 1
            assert cardinality == end - lower + 1
            singleton_last_blocks += blocks[-1][1] == 0
    return {
        "largest_dyadic_exponent": max_shell,
        "endpoint_cases": cases,
        "blocks_checked": block_count,
        "empty_cases": empty_cases,
        "singleton_final_blocks": singleton_last_blocks,
    }


################################################################
def parameter_checks(limit: int) -> dict[str, int]:
    """Verify the integer inequalities for each index through the limit."""
    for n in range(64, limit + 1):
        assert 4 * (n.bit_count() + 2) <= n
        # n/10 + 4 <= n/4, with both sides multiplied by 20.
        assert 2 * n + 80 <= 5 * n
    assert 1 + Fraction(7, 10) + Fraction(49, 200) + Fraction(343, 6000) > 2
    return {
        "integer_parameter_values_checked": max(0, limit - 63),
        "maximum_parameter": limit,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the packing and block diagnostics for the chosen bounds."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-shell", type=int, default=60)
    parser.add_argument("--parameter-limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if args.max_shell < 6 or args.parameter_limit < 64:
        parser.error("Use max-shell >= 6 and parameter-limit >= 64")
    report = {
        "scope": (
            "Exact synthetic packing and integer block checks; no "
            "factorial or Brown-solution computation"
        ),
        "exhaustive": exhaustive_small_systems(),
        "sharpness": balanced_equality_examples(),
        "controls": boundary_and_negative_controls(),
        "blocks": integer_block_checks(args.max_shell),
        "parameters": parameter_checks(args.parameter_limit),
        "failures": 0,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
