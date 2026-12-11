#!/usr/bin/env python3
"""Finite, independent checks for weighted-sign packing and integer covers.

All packing arithmetic uses exact fractions. The synthetic sign systems do
not use factorials or Brocard data. The dyadic checks inspect block endpoints,
not every integer in a dyadic range. Natural-log bounds use an exact rational
series with an explicit remainder; no floating-point logarithm is used.

The JSON output records the finite scope checked here. These computations do
not establish an unrestricted arithmetic hypothesis or constitute a formal
proof of the general packing theorem.

Run from the repository root:
    python3 scripts/arithmetic/verify_c8_brown_packing.py
"""

# --- Imports --- #
import json
from fractions import Fraction
from itertools import combinations, product

# --- Helpers --- #


################################################################
def check_packing_bound(
    rows: int,
    total_weight: Fraction | int,
    aligned_weight: Fraction | int,
    pair_bound: Fraction | int,
) -> Fraction:
    """Check both packing inequalities and the parity-aware integer bound."""
    total_weight = Fraction(total_weight)
    aligned_weight = Fraction(aligned_weight)
    pair_bound = Fraction(pair_bound)
    assert rows >= 0
    assert total_weight >= aligned_weight >= 0
    assert pair_bound < aligned_weight
    denominator = aligned_weight - pair_bound
    ratio = (total_weight - pair_bound) / denominator
    integer_bound = max(1, 2 * (ratio // 2))
    assert rows <= integer_bound
    assert rows * denominator <= total_weight - pair_bound
    if rows >= 3 and rows % 2:
        assert (rows + 1) * denominator <= total_weight - pair_bound
    return ratio


################################################################
def parity_equality_examples() -> list[dict[str, object]]:
    """Check all Gram entries in equality examples with 2 through 10 rows."""
    cases = []
    for rows in range(2, 11):
        free_weight = rows - 1 if rows % 2 == 0 else rows
        columns = []
        for negative_rows in combinations(range(rows), rows // 2):
            column = [1] * rows
            for row in negative_rows:
                column[row] = -1
            columns.append(tuple(column))
        weight = Fraction(free_weight, len(columns))
        total_weight = Fraction(1 + free_weight)
        gram = [
            [
                Fraction(1)
                + sum(
                    (weight * column[i] * column[j] for column in columns),
                    Fraction(0),
                )
                for j in range(rows)
            ]
            for i in range(rows)
        ]
        assert all(gram[i][i] == total_weight for i in range(rows))
        assert all(gram[i][j] == 0 for i in range(rows) for j in range(i))
        assert all(sum(column) == rows % 2 for column in columns)
        sum_norm_squared = sum(
            (entry for gram_row in gram for entry in gram_row), Fraction(0)
        )
        assert sum_norm_squared == rows * rows + (rows % 2) * free_weight
        ratio = check_packing_bound(rows, total_weight, 1, 0)
        assert ratio == rows + rows % 2
        cases.append(
            {
                "rows": rows,
                "free_columns": len(columns),
                "total_weight": str(total_weight),
                "aligned_weight": "1",
                "pair_inner_product": "0",
                "packing_ratio": str(ratio),
            }
        )
    return cases


################################################################
# Reuse each exact Gram matrix across every subset of its sign patterns.
def exhaustive_small_sign_systems() -> dict[str, object]:
    """Enumerate every subset of each of four small free-sign pattern sets."""
    cases = []
    admissible_total = 0
    subsets_total = 0
    for free_weights in ((1, 1), (1, 2, 3), (2, 3, 5), (1, 1, 1, 1)):
        weights = tuple(map(Fraction, free_weights))
        aligned_weight = Fraction(3)
        total_weight = aligned_weight + sum(weights, Fraction(0))
        sign_rows = list(product((-1, 1), repeat=len(weights)))
        gram = [
            [
                aligned_weight
                + sum(
                    (a * x * y for a, x, y in zip(weights, row, other, strict=False)),
                    Fraction(0),
                )
                for other in sign_rows
            ]
            for row in sign_rows
        ]
        assert all(gram[i][i] == total_weight for i in range(len(sign_rows)))
        admissible = 0
        tested_subsets = 0
        for mask in range(1, 1 << len(sign_rows)):
            selected = [i for i in range(len(sign_rows)) if mask & (1 << i)]
            if len(selected) < 2:
                continue
            tested_subsets += 1
            pair_bound = max(gram[i][j] for i, j in combinations(selected, 2))
            if pair_bound >= aligned_weight:
                continue
            check_packing_bound(len(selected), total_weight, aligned_weight, pair_bound)
            admissible += 1
        admissible_total += admissible
        subsets_total += tested_subsets
        cases.append(
            {
                "free_weights": list(free_weights),
                "free_sign_patterns": len(sign_rows),
                "subsets_with_at_least_two_rows": tested_subsets,
                "subsets_with_pair_bound_below_aligned_weight": admissible,
            }
        )
    assert admissible_total == 66
    assert subsets_total == 66024
    return {
        "aligned_weight": 3,
        "cases": cases,
        "subsets_with_at_least_two_rows": subsets_total,
        "admissible_subsets": admissible_total,
    }


################################################################
def rational_log_two_bounds(terms: int = 24) -> tuple[Fraction, Fraction]:
    """Bound log(2) using 2*sum((1/3)^(2k+1)/(2k+1)).

    After `terms` terms, bound every remaining odd denominator below by
    2*terms+1 and sum the resulting geometric series. This gives a strict
    rational upper bound on the positive remainder.
    """
    assert terms >= 1
    x = Fraction(1, 3)
    lower = 2 * sum(
        (x ** (2 * k + 1) / (2 * k + 1) for k in range(terms)),
        Fraction(0),
    )
    remainder_bound = 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    upper = lower + remainder_bound
    assert Fraction(693, 1000) < lower < upper < Fraction(694, 1000)
    return lower, upper


################################################################
def check_integer_cover(start: int, span: int, h: int) -> tuple[int, int]:
    """Inspect each block's two endpoints; never enumerate covered points."""
    assert start >= 64
    assert span >= 1
    assert h >= 0
    length = h + 1
    end = start + span - 1
    blocks = (span + length - 1) // length
    previous_end = start - 1
    total_cardinality = 0
    for block in range(blocks):
        base = start + block * length
        difference = min(h, end - base)
        assert base == previous_end + 1
        assert 0 <= difference <= h
        previous_end = base + difference
        assert previous_end <= end
        total_cardinality += difference + 1
    assert previous_end == end
    assert total_cardinality == span
    remainder_length = span - (blocks - 1) * length
    assert 1 <= remainder_length <= length
    assert total_cardinality == (blocks - 1) * length + remainder_length
    return blocks, remainder_length


################################################################
# Both full and truncated covers need the same certified floor per exponent.
def dyadic_endpoint_checks() -> dict[str, object]:
    """Check full covers for j=6..24 and six or fewer truncated spans each."""
    log_lower, log_upper = rational_log_two_bounds()
    cases = []
    full_blocks_total = 0
    truncated_covers_total = 0
    truncated_blocks_total = 0
    for exponent in range(6, 25):
        start = 1 << exponent
        scale = 10 * (exponent + 1)
        # The same integer floor at both interval endpoints certifies h exactly.
        floor_lower = Fraction(start, 1) // (scale * log_upper)
        floor_upper = Fraction(start, 1) // (scale * log_lower)
        assert floor_lower == floor_upper
        h = floor_lower
        length = h + 1
        assert h * scale * log_upper <= start
        assert length * scale * log_lower > start
        assert (exponent + 1) * log_lower > 1
        # x/log(2x) is increasing for x>=start because log(2*start)>1.
        # Thus the certified h<=start/(10*log(2*start)) also suffices for
        # every later block base in this dyadic interval.
        blocks, last_length = check_integer_cover(start, start, h)
        assert blocks - 1 < scale * log_lower
        full_blocks_total += blocks
        truncated_spans = sorted(
            {
                span
                for span in (1, length - 1, length, length + 1, start - 1)
                if 1 <= span < start
            }
        )
        for span in truncated_spans:
            truncated_blocks, _ = check_integer_cover(start, span, h)
            assert truncated_blocks <= blocks
            truncated_covers_total += 1
            truncated_blocks_total += truncated_blocks
        cases.append(
            {
                "exponent": exponent,
                "h": h,
                "full_range_blocks": blocks,
                "last_block_cardinality": last_length,
                "truncated_spans_checked": truncated_spans,
            }
        )
    assert len(cases) == 19
    return {
        "first_exponent": 6,
        "last_exponent": 24,
        "full_dyadic_ranges": len(cases),
        "full_range_blocks_inspected": full_blocks_total,
        "truncated_covers": truncated_covers_total,
        "truncated_blocks_inspected": truncated_blocks_total,
        "log_two_series_terms": 24,
        "covered_points_enumerated": 0,
        "cases": cases,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Check boundary sizes and print the synthetic packing diagnostics."""
    # Explicitly exercise the empty and singleton cases, including M=w.
    for rows in (0, 1):
        assert check_packing_bound(rows, 1, 1, 0) == 1
    result = {
        "scope": "Finite synthetic sign-system and integer-block checks only",
        "arithmetic": "Exact integers and fractions; rational logarithm bounds",
        "factorial_or_brocard_data_used": False,
        "empty_and_singleton_cases": 2,
        "parity_equality_examples": parity_equality_examples(),
        "exhaustive_sign_subsets": exhaustive_small_sign_systems(),
        "dyadic_endpoint_checks": dyadic_endpoint_checks(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
