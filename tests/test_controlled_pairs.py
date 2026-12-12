"""Check order bounds, exact pair counts and failures of stronger implications."""

# --- Imports --- #
import sys
from dataclasses import replace
from math import factorial, isqrt, prod
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import controlled_pairs as controlled
finally:
    sys.path.pop(0)

# --- Independent arithmetic checks --- #


################################################################
def factor_small(target: int) -> dict[int, int]:
    """Factor a small integer directly by repeated exact division."""
    result: dict[int, int] = {}
    divisor = 2
    while target > 1:
        while target % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            target //= divisor
        divisor += 1
    return result


################################################################
def eligible_product(d: int, factors: dict[int, int]) -> int:
    """Use the original equation for y modulo a possible odd divisor of x."""
    capacity = 1
    for p, e in factors.items():
        if p > 2 and any((d * y * y + 1) % p == 0 for y in range(p)):
            capacity *= p ** (e // 2)
    return capacity


################################################################
def test_exponent_bound_constants() -> None:
    """Check all starting values and the four short factorial intervals in (1)."""
    for q, a in ((2, 5), (3, 3), (5, 2)):
        power = q ** (a - 1)
        assert 7**power > 2**power * (2 * a * q) ** a
    for q, a in ((2, 2), (2, 3), (2, 4), (3, 2)):
        power = 2 * q**a
        assert 7**power > 2**power * 4 * (factorial(2 * a * q - 1) + 1)


################################################################
def test_extrema_over_all_even_radicands() -> None:
    """Check both uniform bounds by enumerating every possible t through n=10."""
    for row in controlled.sweep(10, 10):
        target = factorial(row.n)
        factors = factor_small(target)
        assert dict(row.valuations) == factors
        lower = []
        capacities = []
        for t in range(1, isqrt(target) + 1):
            d, remainder = divmod(target, t * t)
            if remainder or d % 2:
                continue
            support = prod(p**e for p, e in factors.items() if d % p == 0)
            blocks = [p**e for p, e in factors.items() if d % p == 0 and p > 2]
            lower.append(support // max(blocks, default=1))
            capacities.append(eligible_product(d, factors))
        assert min(lower) == row.bounds.lower
        assert max(capacities) == row.bounds.capacity


################################################################
def actual_deletions(c: int, factors: dict[int, int]) -> list[tuple[int, int, int]]:
    """Enumerate g squared dividing C and try each odd prime loss in turn."""
    support = factor_small(c)
    divisors = [1]
    for p, e in support.items():
        old = divisors.copy()
        for i in range(1, e // 2 + 1):
            divisors.extend(g * p**i for g in old)
    results = []
    for g in divisors:
        d = c // g**2
        if d % 2:
            continue
        deleted = sum(d % p != 0 for p in support)
        mass = prod(p**e for p, e in factors.items() if d % p == 0)
        lower = mass
        for p, e in factors.items():
            if p != 2 and d % p == 0:
                lower = min(lower, mass // p**e)
        results.append((deleted, lower, eligible_product(d, factors)))
    return results


################################################################
def test_sorted_extrema_at_each_deletion_count() -> None:
    """Check (11) including repeated conductor primes and the empty list."""
    for n in (4, 7, 9, 10, 26, 54, 112, 113, 240, 241, 500):
        target = factorial(n)
        c = target // factorial(n // 2) ** 2
        factors = factor_small(target)
        kernel = prod(p for p, e in factors.items() if e % 2)
        mass = prod(p**e for p, e in factors.items() if c % p == 0)
        required = [p**e for p, e in factors.items() if p != 2 and e % 2]
        largest = max(required, default=1)
        optional = []
        eligible = []
        for p, e in factors.items():
            if p == 2 or e % 2 or c % p:
                continue
            optional.append(p**e)
            if pow(-kernel, (p - 1) // 2, p) == 1:
                eligible.append(p ** (e // 2))
        optional.sort(reverse=True)
        eligible.sort(reverse=True)
        optional.append(1)
        observed = actual_deletions(c, factors)
        for j, next_block in enumerate(optional):
            lost = prod(optional[:j]) * max(largest, next_block)
            capacity = eligible_product(c, factors) * prod(eligible[:j])
            assert min(b for cost, b, _ in observed if cost <= j) == mass // lost
            assert max(k for cost, _, k in observed if cost <= j) == capacity


################################################################
def check_synthetic(target: int) -> controlled.Bounds:
    """Evaluate both order tests on a factored nonfactorial target."""
    factors = factor_small(target)
    tables = controlled.square_tables(max(factors))
    units = {p: target // p**e % p for p, e in factors.items()}
    direct = controlled.direct_bounds(target, factors)
    assert direct == controlled.cumulative_bounds(target, factors, tables, units)
    return direct


################################################################
def test_real_square_at_the_capacity_boundary() -> None:
    """At F=288 the second power of 3+2 sqrt(2) attains equality."""
    target = 17**2 - 1
    assert target == 2 * 12**2 == 18 * 4**2
    bounds = check_synthetic(target)
    assert bounds.capacity == 3
    assert not bounds.excludes_square
    assert bounds.excludes_odd
    pair = controlled.direct_pair(0, target, factor_small(target), 18, 3)
    assert pair.index_bound == 2
    assert pair.unresolved == (2,)
    assert pair.blocks == ((3, 1),)
    assert not pair.excludes_square
    assert pair.index_bound == controlled.torus_bound(3, 2)


################################################################
def test_real_cube_after_removing_a_ramified_three() -> None:
    """The first return of 5+2 sqrt(6) gives index three with unchanged support."""
    target = 485**2 - 1
    assert target == 6 * 198**2 == 54 * 66**2
    assert 5**2 - 6 * 2**2 == 1
    assert 5 * (4 * 5**2 - 3) == 485
    assert (2, 2 * 5 * 2, (4 * 5**2 - 1) * 2) == (2, 20, 198)
    bounds = check_synthetic(target)
    assert bounds.largest == 3**5
    assert bounds.lower == 8
    assert not bounds.excludes_odd


################################################################
def test_sixth_power_and_two_removals() -> None:
    """At a nonfactorial target neither single removal has even relative index."""
    x, y = 1, 0
    coefficients = []
    for _ in range(6):
        x, y = 3 * x + 4 * y, 2 * x + 3 * y
        coefficients.append(y)
    assert (x, y) == (19601, 13860)
    assert y == 33 * 420 == 3 * 4620 == 9 * 1540
    for conductor, first in ((3, 2), (9, 6), (11, 6), (33, 6)):
        hits = [i for i, t in enumerate(coefficients, 1) if t % conductor == 0]
        assert hits[0] == first
    assert 1540 % 6
    # At conductor three alone the top exponent is three, costing one digit.
    assert coefficients[1] % 3 == 0
    assert coefficients[1] % 9
    assert y % 9 == 0
    assert y % 27


################################################################
def test_seven_needs_the_odd_radicand() -> None:
    """The actual square root at seven lies in the order with radicand 35."""
    row = controlled.direct(7, [2, 3, 5, 7], 7)
    assert row.bounds.excludes_square
    assert 6**2 - 35 == 1
    assert 71 == 2 * 6**2 - 1
    assert 71**2 - 1 == factorial(7) == 12**2 * 35 == 6**2 * 140
    assert row.pairs == ()
    for y in range(1, 6):
        value = 140 * y**2 + 1
        assert isqrt(value) ** 2 != value


################################################################
@pytest.mark.parametrize(
    ("n", "p", "x", "y", "depth"),
    [(16, 3, 13311, 352, 3), (26, 5, 645, 1, 1)],
)
def test_actual_index_two(n: int, p: int, x: int, y: int, depth: int) -> None:
    """Reconstruct both actual indices and the passing and failing depths in L7."""
    scale = factorial(n // 2)
    d = factorial(n) // (p * scale) ** 2
    assert x * x == 1 + d * y * y
    for t in range(1, y):
        value = 1 + d * t * t
        assert isqrt(value) ** 2 != value
    coefficient = 2 * x * y
    assert y % p
    assert coefficient % p == 0
    assert factor_small(coefficient)[p] == depth
    assert factor_small(p * scale)[p] == 3
    assert coefficient != p * scale
    row = controlled.direct(n, controlled.trial_primes(n), n)
    pair = next(pair for pair in row.pairs if pair.p == p)
    assert pair.excludes_square
    assert pair.index_bound == 2
    assert pair.coarse_passes == (n == 16)


# --- Cross-checks and reporting --- #


################################################################
def test_original_experiment_and_restricted_products() -> None:
    """Recover the published H counts and enumerate the unresolved square tests."""
    pairs = controlled.audit(500, 500)
    assert len(pairs) == 834
    assert sum(row.index_bound == 1 for row in pairs) == 57
    assert sum(row.coarse_passes for row in pairs) == 826
    even = [row for row in pairs if row.index_bound % 2 == 0]
    assert len(even) == 428
    assert all(row.excludes_square for row in even)
    old = [(row.n, row.p, row.unresolved) for row in pairs if row.unresolved]
    assert old == [(26, 5, (2,)), (113, 3, (2,)), (240, 5, (2,)), (241, 5, (2,))]
    for row in pairs:
        assert row.tested == tuple(factor_small(row.index_bound))
        if row.unresolved or row.n <= 40:
            factors = factor_small(factorial(row.n))
            assert row.capacity == eligible_product(row.d, factors)


################################################################
@pytest.mark.parametrize(("limit", "pairs"), [(8, 3), (4, 5)])
def test_bad_ranges(limit: int, pairs: int) -> None:
    """Reject an empty or overlong pair interval."""
    with pytest.raises(ValueError, match="pair_limit"):
        controlled.audit(limit, pairs)


################################################################
def test_missed_pair_is_fatal() -> None:
    """Suppress the first pair on one side and ensure the mismatch is detected."""
    with (
        patch.object(controlled, "carry_pairs", return_value=()),
        pytest.raises(ArithmeticError, match="disagreement at n=9"),
    ):
        controlled.audit(10, 10)


################################################################
def test_shared_inconclusive_result_is_fatal() -> None:
    """Even matching incomplete checks must stop the run."""
    row = controlled.direct(4, [2, 3], 4)
    bad = replace(row, bounds=replace(row.bounds, excludes_odd=False))
    with (
        patch.object(controlled, "sweep", return_value=iter([bad])),
        patch.object(controlled, "direct", return_value=bad),
        pytest.raises(ArithmeticError, match="inconclusive uniform"),
    ):
        controlled.audit(4, 4)


################################################################
@pytest.mark.parametrize("reason", ["character", "square test", "odd prime"])
def test_shared_pair_failure_is_fatal(reason: str) -> None:
    """Distinguish a wrong character from inconclusive prime tests."""
    rows = list(controlled.sweep(9, 9))
    (pair,) = rows[-1].pairs
    if reason == "character":
        pair = replace(pair, capacity=pair.capacity * pair.p)
    elif reason == "square test":
        pair = replace(pair, excludes_square=False)
    else:
        pair = replace(pair, unresolved=(3,))
    rows[-1] = replace(rows[-1], pairs=(pair,))
    with (
        patch.object(controlled, "sweep", return_value=iter(rows)),
        patch.object(controlled, "direct", side_effect=rows),
        pytest.raises(ArithmeticError, match=reason),
    ):
        controlled.audit(9, 9)


################################################################
def test_report(capsys: pytest.CaptureFixture[str]) -> None:
    """Include the first old residual and continue the uniform scan one step."""
    with (
        patch.object(controlled, "ORDER_LIMIT", 27),
        patch.object(controlled, "PAIR_LIMIT", 26),
    ):
        controlled.main()
    output = capsys.readouterr().out
    assert "n=4..27 both uniform tests passed at 24" in output
    assert "unresolved=1" in output
    assert "26 5 2 ((3, 5), (5, 3)) 62 89" in output
