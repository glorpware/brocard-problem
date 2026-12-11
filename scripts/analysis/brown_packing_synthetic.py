#!/usr/bin/env python3
"""Exact checks for the weighted sign packing argument; no factorial search.

Run: python3 scripts/analysis/brown_packing_synthetic.py
All decisions use integers or fractions.  The two packing checks use,
respectively, Gram sums and weighted Hamming distances.
"""

# --- Imports --- #
import json
from collections import Counter
from collections.abc import Sequence
from fractions import Fraction as Q
from itertools import combinations, product

# --- Helpers --- #


################################################################
def log_interval(x: Q, terms: int = 48) -> tuple[Q, Q]:
    """Rational bounds for log(x), x a positive rational >= 1."""
    x = Q(x)
    power = 0
    while x >= 2:
        x /= 2
        power += 1

    ################################################################
    def core(y: Q) -> tuple[Q, Q]:
        """Bound the reduced logarithm by a series and its tail."""
        z = (y - 1) / (y + 1)
        lo = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q(0))
        tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
        return lo, lo + tail

    lo, hi = core(x)
    two_lo, two_hi = core(Q(2))
    return lo + power * two_lo, hi + power * two_hi


LN2_LO, LN2_HI = log_interval(Q(2), 64)


################################################################
def floor_q(value: Q) -> int:
    """Round a rational down to an integer."""
    return value.numerator // value.denominator


################################################################
def ceil_q(value: Q) -> int:
    """Round a rational up to an integer."""
    return -floor_q(-value)


################################################################
def inner(weights: Sequence[Q], left: Sequence[int], right: Sequence[int]) -> Q:
    """Compute the weighted inner product of two sign vectors."""
    return sum((w * a * b for w, a, b in zip(weights, left, right, strict=False)), Q(0))


################################################################
def check_code(
    weights: Sequence[int | Q], rows: Sequence[Sequence[int]], e: int | Q
) -> None:
    """Verify the packing bound by Gram sums and disagreement counts."""
    rational_weights = tuple(map(Q, weights))
    e = Q(e)
    k, total, aligned = len(rows), sum(rational_weights), rational_weights[0]
    assert aligned > e
    assert all(w > 0 for w in rational_weights)
    assert all(len(row) == len(rational_weights) and row[0] == 1 for row in rows)
    assert all(sign in (-1, 1) for row in rows for sign in row)
    pairs = list(combinations(range(k), 2))
    pair_inner = [inner(rational_weights, rows[i], rows[j]) for i, j in pairs]
    assert all(value <= e for value in pair_inner)

    # First exact route: squared coordinate sums and Gram expansion.
    gram_sum = sum(
        (w * sum(row[c] for row in rows) ** 2 for c, w in enumerate(rational_weights)),
        Q(0),
    )
    assert gram_sum == k * total + 2 * sum(pair_inner)
    parity_lower = k * k * aligned + (k % 2) * (total - aligned)
    assert parity_lower <= gram_sum <= k * total + k * (k - 1) * e

    # Second route: count disagreements by pairs, then by columns.
    pair_distance = sum(
        (
            sum(
                (w for c, w in enumerate(rational_weights) if rows[i][c] != rows[j][c]),
                Q(0),
            )
            for i, j in pairs
        ),
        Q(0),
    )
    column_distance = sum(
        (
            w * (positive := sum(row[c] == 1 for row in rows)) * (k - positive)
            for c, w in enumerate(rational_weights)
        ),
        Q(0),
    )
    assert pair_distance == column_distance
    assert Q(k * (k - 1), 4) * (total - e) <= pair_distance
    assert column_distance <= (k * k // 4) * (total - aligned)

    if k:
        assert k * (aligned - e) <= total - e
    if k >= 3 and k % 2:
        assert k * (aligned - e) <= total - aligned
    even_bound = 2 * floor_q((total - e) / (2 * (aligned - e)))
    assert k <= max(1, even_bound)


################################################################
def balanced_code(k: int) -> dict[str, int | str]:
    """Construct a balanced code that attains the parity bound."""
    columns = list(combinations(range(k), k // 2))
    residual = k - 1 if k % 2 == 0 else k
    weights = [Q(1)] + [Q(residual, len(columns))] * len(columns)
    rows = [
        [1] + [1 if row in column else -1 for column in columns] for row in range(k)
    ]
    check_code(weights, rows, 0)
    assert all(
        inner(weights, rows[i], rows[j]) == 0 for i, j in combinations(range(k), 2)
    )
    return {
        "rows": k,
        "coordinates": len(weights),
        "M": 1 + residual,
        "w": 1,
        "E": 0,
        "saturates": "even" if k % 2 == 0 else "odd",
    }


################################################################
def exhaustive_profile(weights: tuple[int, ...]) -> dict[str, object]:
    """Count admissible subsets by size for fixed integer weights."""
    rows = [(1, *signs) for signs in product((-1, 1), repeat=len(weights) - 1)]
    count = len(rows)
    products = [
        [
            sum(w * a * b for w, a, b in zip(weights, left, right, strict=False))
            for right in rows
        ]
        for left in rows
    ]
    maxima: list[int | None] = [None] * (1 << count)
    valid: Counter[int] = Counter()
    for mask in range(1 << count):
        k = mask.bit_count()
        if k >= 2:
            low_bit = mask & -mask
            i = low_bit.bit_length() - 1
            rest = mask ^ low_bit
            candidates = [products[i][j] for j in range(count) if rest >> j & 1]
            previous = maxima[rest]
            if previous is not None:
                candidates.append(previous)
            e = max(candidates)
            maxima[mask] = e
            if e >= weights[0]:
                continue
        else:
            e = weights[0] - 1
        selected = [rows[j] for j in range(count) if mask >> j & 1]
        check_code(weights, selected, e)
        valid[k] += 1
    return {
        "weights": weights,
        "subsets_examined": 1 << count,
        "admissible_subsets_by_size": dict(sorted(valid.items())),
    }


################################################################
def finite_window_margins() -> dict[str, int]:
    """Locate the smallest packing margin using rational log bounds."""
    ratios = []
    for n in range(64, 128):
        log_lo, log_hi = log_interval(Q(2 * n))
        h_lo, h_hi = floor_q(Q(n, 10) / log_hi), floor_q(Q(n, 10) / log_lo)
        assert h_lo == h_hi
        coefficient = n - n.bit_count() - 6
        lo = coefficient * LN2_LO - h_lo * log_hi
        hi = coefficient * LN2_HI - h_lo * log_lo
        assert lo >= Q(n, 2)
        ratios.append((lo / n, hi / n, n, h_lo))
    worst = min(ratios)
    assert all(worst[1] < item[0] for item in ratios if item[2] != worst[2])
    scale = 10**12
    return {
        "N_min": 64,
        "N_max": 127,
        "all_w_minus_E_at_least_N_over_2": True,
        "smallest_ratio_at_N": worst[2],
        "maximal_H_there": worst[3],
        "ratio_lower_scaled_1e12": floor_q(worst[0] * scale),
        "ratio_upper_scaled_1e12": ceil_q(worst[1] * scale),
    }


################################################################
def closed_blocks() -> dict[str, int]:
    """Check endpoint coverage for clipped dyadic intervals."""
    intervals = 0
    blocks_checked = 0
    singleton_last = 0
    for exponent in range(6, 61):
        base = 1 << exponent
        lo = Q(base, 10 * (exponent + 1)) / LN2_HI
        hi = Q(base, 10 * (exponent + 1)) / LN2_LO
        assert floor_q(lo) == floor_q(hi)
        width = floor_q(lo)
        stride = width + 1
        lengths = {
            1,
            min(stride, base),
            min(stride + 1, base),
            max(1, base // 3),
            base - 1,
            base,
        }
        for length in sorted(lengths):
            endpoint = base + length - 1
            count = (length + stride - 1) // stride
            assert count <= ceil_q(10 * (exponent + 1) * LN2_HI)
            previous = base - 1
            covered = 0
            for r in range(count):
                left = base + r * stride
                right = min(base + (r + 1) * stride - 1, endpoint)
                assert left == previous + 1
                assert left <= right <= endpoint
                assert right - left <= width
                covered += right - left + 1
                previous = right
                blocks_checked += 1
            assert previous == endpoint
            assert covered == length
            if (length - 1) % stride == 0:
                singleton_last += 1
            intervals += 1
    return {
        "dyadic_exponents_min": 6,
        "dyadic_exponents_max": 60,
        "clipped_intervals": intervals,
        "closed_blocks": blocks_checked,
        "intervals_ending_in_singleton": singleton_last,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print the packing, margin and interval diagnostics as JSON."""
    check_code([5, 2, 3], [], -4)
    check_code([5, 2, 3], [[1, 1, 1]], -4)
    report = {
        "arithmetic": (
            "integers and fractions only; no factorial values or Brown search"
        ),
        "empty_and_singleton_cases": "passed",
        "saturating_codes": [balanced_code(k) for k in range(2, 11)],
        "exhaustive_profiles": [
            exhaustive_profile(weights)
            for weights in ((1, 1, 1, 1), (2, 1, 1, 1, 1), (3, 1, 2, 3, 4))
        ],
        "finite_window_margins": finite_window_margins(),
        "closed_dyadic_blocks": closed_blocks(),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
