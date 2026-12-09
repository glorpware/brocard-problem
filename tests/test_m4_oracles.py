"""Check the four M4 classifiers against oracles that share none of their code.

The gap and smooth-base programs in scripts/distances/ come in pairs that use the
same cutoffs and filters. These tests replace the sibling program as the oracle:
an enumerator with no prefilter and no jump, solutions built from a chosen base,
the candidate rule recomputed from its definition, and all subsets of prime blocks.
"""

# --- Imports --- #
import hashlib
import random
import runpy
from collections.abc import Iterator
from itertools import combinations
from math import factorial, gcd, prod
from pathlib import Path
from typing import Any

import pytest

# --- Configuration --- #

# -- Paths -- #
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts" / "distances"

# -- Programs under test -- #
# runpy returns each script's globals as dict[str, Any]: the scripts are not a package.
GAP_PRIMARY: dict[str, Any] = runpy.run_path(str(SCRIPTS / "gap_pairs.py"))
GAP_INDEPENDENT: dict[str, Any] = runpy.run_path(
    str(SCRIPTS / "gap_pairs_independent.py")
)
SMOOTH_PRIMARY: dict[str, Any] = runpy.run_path(str(SCRIPTS / "smooth_pairs.py"))
SMOOTH_INDEPENDENT: dict[str, Any] = runpy.run_path(
    str(SCRIPTS / "smooth_pairs_independent.py")
)

# -- Limits -- #
GAP_BOUND = 5
ORACLE_INDEX_LIMIT = 40
REJECTION_INDEX_LIMIT = 30
REJECTION_GAP_LIMIT = 8
SMOOTH_PRIME_BOUNDS = (2, 3, 5, 7, 10, 20)

# -- Constructed solutions -- #
CONSTRUCTION_SEED = 20261209
CONSTRUCTION_BASES = range(2, 21)
CONSTRUCTION_FIRST_EXPONENTS = range(1, 8)
CONSTRUCTION_EXPONENT_GAPS = range(1, 4)
DIVISORS_PER_POWER_PAIR = 6

# -- Types -- #
Representation = tuple[int, int, int, int]
Solution = tuple[int, int, int, int, int, int]
Constructed = tuple[int, int, Representation]


# --- Oracles --- #


################################################################
def floor_root(value: int, exponent: int) -> int:
    """Return the largest integer whose exponent-th power is at most value."""
    low = 0
    high = 1 << (value.bit_length() // exponent + 1)
    while high - low > 1:
        middle = (low + high) // 2
        if middle**exponent <= value:
            low = middle
        else:
            high = middle
    return low


################################################################
def strip_power(value: int, base: int) -> tuple[int, int]:
    """Divide value by base as often as possible; return the rest and the count."""
    count = 0
    while value % base == 0:
        value //= base
        count += 1
    return value, count


################################################################
# Every upper exponent is tried and nothing is skipped: for D = b^k - b^i with
# 1 <= i < k, (b-1)^k < D < b^k, so the base is floor(D^(1/k)) + 1.
def direct_representations(first: int, difference: int) -> list[Representation]:
    """List every (p, b, i, d) with first + p = b^i and difference = b^(i+d) - b^i."""
    found = []
    for upper_exponent in range(2, difference.bit_length() + 1):
        base = floor_root(difference, upper_exponent) + 1
        first_power = base**upper_exponent - difference
        if first_power <= first:
            continue
        rest, first_exponent = strip_power(first_power, base)
        if rest == 1 and 1 <= first_exponent < upper_exponent:
            found.append(
                (
                    first_power - first,
                    base,
                    first_exponent,
                    upper_exponent - first_exponent,
                )
            )
    return sorted(found)


################################################################
def prime_factors(value: int) -> dict[int, int]:
    """Factor a positive integer by trial division."""
    factors: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        factors[value] = factors.get(value, 0) + 1
    return factors


################################################################
def is_prime(value: int) -> bool:
    """Return whether value is prime, by trial division."""
    return value >= 2 and prime_factors(value) == {value: 1}


################################################################
# A solution with any first number F, not only a factorial: choose the base and
# both exponents, then F as a divisor of D = b^i (b^d - 1) below b^i, and R = 1 + D/F.
def constructed_solutions() -> Iterator[Constructed]:
    """Yield (F, R, (p, b, i, d)) with F + p = b^i and F*R + p = b^(i+d)."""
    generator = random.Random(CONSTRUCTION_SEED)
    for base in CONSTRUCTION_BASES:
        for first_exponent in CONSTRUCTION_FIRST_EXPONENTS:
            for exponent_gap in CONSTRUCTION_EXPONENT_GAPS:
                first_power = base**first_exponent
                difference = first_power * (base**exponent_gap - 1)
                blocks = prime_factors(difference)
                for _ in range(DIVISORS_PER_POWER_PAIR):
                    first = 1
                    for prime, exponent in blocks.items():
                        first *= prime ** generator.randint(0, exponent)
                    if first >= first_power:
                        continue
                    ratio = 1 + difference // first
                    shift = first_power - first
                    yield first, ratio, (shift, base, first_exponent, exponent_gap)


################################################################
def filters_accept(first: int, ratio: int) -> bool:
    """Return whether all four valuation filters of the gap programs keep (F, R)."""
    valuations = prime_factors(first)
    ordered = sorted(valuations.items())
    accepted = True
    # The primary program calls its filters only when F >= R.
    if first >= ratio:
        accepted &= bool(GAP_PRIMARY["forced_possible"](first, ratio, ordered))
        accepted &= bool(GAP_PRIMARY["weighted_possible"](first, ratio, ordered))
    accepted &= bool(GAP_INDEPENDENT["weighted_possible"](valuations, first, ratio))
    accepted &= bool(
        GAP_INDEPENDENT["forced_valuation_possible"](valuations, first, ratio)
    )
    return accepted


################################################################
# The rule both gap programs apply before any other filter: keep (n, t) when
# n! < R (first exponent one is possible) or when the primes in (n/2, n] that do
# not divide R - 1 have product below R - 1 (a larger first exponent is possible).
def candidate_rows(index_bound: int, gap_bound: int) -> list[tuple[int, int]]:
    """List the (n, t) pairs the candidate rule keeps, from its definition."""
    rows = []
    for n in range(1, index_bound):
        first = factorial(n)
        interval_primes = [q for q in range(n // 2 + 1, n + 1) if is_prime(q)]
        interval_product = prod(interval_primes)
        ratio = 1
        for gap in range(1, gap_bound + 1):
            ratio *= n + gap
            omitted = interval_product // gcd(interval_product, ratio - 1)
            if first < ratio or omitted < ratio - 1:
                rows.append((n, gap))
    return rows


################################################################
# Every nonempty set of full prime-power blocks of D = n! (R - 1) on the allowed
# primes is formed, with no rough-part or smooth-part shortcut. A set whose
# product Q exceeds n! is a support row; it is a solution when Q = b^i and
# 1 + D/Q = b^d for one base, found by taking every root of Q.
def smooth_oracle(
    prime_bound: int, index_bound: int
) -> tuple[list[tuple[int, int, int]], list[Solution]]:
    """Return every support row (n, t, Q) and every solution for n < index_bound."""
    primes = [q for q in range(2, prime_bound + 1) if is_prime(q)]
    rows = []
    solutions = []
    for n in range(1, index_bound):
        first = factorial(n)
        ratio = 1
        for gap in range(1, prime_bound):
            ratio *= n + gap
            difference = first * (ratio - 1)
            blocks = []
            for prime in primes:
                _, exponent = strip_power(difference, prime)
                if exponent:
                    blocks.append(prime**exponent)
            for size in range(1, len(blocks) + 1):
                for chosen in combinations(blocks, size):
                    first_power = prod(chosen)
                    if first_power <= first:
                        continue
                    rows.append((n, gap, first_power))
                    target = 1 + difference // first_power
                    shift = first_power - first
                    for base, i, d in common_base_powers(first_power, target):
                        solutions.append((n, gap, shift, base, i, d))
    return sorted(rows), sorted(solutions)


################################################################
def common_base_powers(first_power: int, target: int) -> list[tuple[int, int, int]]:
    """List (b, i, d) for every base b >= 2 with first_power = b^i and target = b^d."""
    found = []
    for first_exponent in range(1, first_power.bit_length() + 1):
        base = floor_root(first_power, first_exponent)
        if base < 2 or base**first_exponent != first_power:
            continue
        rest, exponent_gap = strip_power(target, base)
        if rest == 1 and exponent_gap >= 1:
            found.append((base, first_exponent, exponent_gap))
    return found


# --- Fixtures --- #


################################################################
# Any: the scripts return their JSON record as dict[str, object].
@pytest.fixture(scope="module")
def gap_results() -> tuple[dict[str, Any], dict[str, Any]]:
    """Run both gap classifiers once for GAP_BOUND."""
    return GAP_PRIMARY["classify"](GAP_BOUND), GAP_INDEPENDENT["classify"](GAP_BOUND)


# --- Tests --- #


################################################################
# Any: see gap_results.
def test_gap_classifiers_match_unfiltered_enumerator(
    gap_results: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    """Both gap classifiers find what a search with no prefilter and no jump finds."""
    expected = []
    for n in range(1, ORACLE_INDEX_LIMIT + 1):
        first = factorial(n)
        ratio = 1
        for gap in range(1, GAP_BOUND + 1):
            ratio *= n + gap
            for found in direct_representations(first, first * (ratio - 1)):
                expected.append((n, gap, *found))
    assert expected == [
        (2, 1, 2, 2, 2, 1),
        (3, 1, 3, 3, 2, 1),
        (4, 1, 8, 2, 5, 2),
        (5, 3, 81, 201, 1, 1),
    ]
    for result in gap_results:
        inside = [row for row in result["solutions"] if row[0] <= ORACLE_INDEX_LIMIT]
        assert inside == expected


################################################################
# Any: see gap_results.
def test_gap_candidates_match_the_rule_from_its_definition(
    gap_results: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    """Counts, largest indices and the transcript hash follow from the rule alone."""
    bound = GAP_INDEPENDENT["index_bound"](GAP_BOUND)
    rows = candidate_rows(bound, GAP_BOUND)
    counts = [0] * GAP_BOUND
    largest = [0] * GAP_BOUND
    transcript = hashlib.sha256()
    for n, gap in rows:
        counts[gap - 1] += 1
        largest[gap - 1] = n
        transcript.update(f"{n},{gap}\n".encode("ascii"))
    for result in gap_results:
        assert result["candidate_pairs_by_gap"] == counts
        assert result["largest_candidate_index_by_gap"] == largest
        assert result["candidate_transcript_sha256"] == transcript.hexdigest()


################################################################
def test_gap_filters_keep_constructed_solutions() -> None:
    """No valuation filter rejects a true solution; both searches return it."""
    cases = 0
    filtered_cases = 0
    for first, ratio, wanted in constructed_solutions():
        cases += 1
        filtered_cases += first >= ratio
        difference = first * (ratio - 1)
        assert filters_accept(first, ratio)
        expected = direct_representations(first, difference)
        assert wanted in expected
        assert GAP_PRIMARY["representations"](first, difference) == expected
        assert GAP_INDEPENDENT["pair_representations"](first, difference) == expected
    assert cases > 1000
    assert filtered_cases > 300


################################################################
def test_gap_filter_rejections_have_no_representation() -> None:
    """A factorial pair rejected by any filter has no solution in the direct search."""
    rejections = 0
    for n in range(1, REJECTION_INDEX_LIMIT + 1):
        first = factorial(n)
        ratio = 1
        for gap in range(1, REJECTION_GAP_LIMIT + 1):
            ratio *= n + gap
            if not filters_accept(first, ratio):
                rejections += 1
                assert direct_representations(first, first * (ratio - 1)) == []
    assert rejections > 0


################################################################
@pytest.mark.parametrize("prime_bound", SMOOTH_PRIME_BOUNDS)
def test_smooth_classifiers_match_all_block_subsets(prime_bound: int) -> None:
    """Both smooth-base programs agree with a search over every set of blocks."""
    primary = SMOOTH_PRIMARY["classify"](prime_bound)
    independent = SMOOTH_INDEPENDENT["scan"](prime_bound)
    # The cap (N+T-1)^T of M4.13 with N=8P^2 and T=P-1, from its definition: at
    # each program's tail start the part of n! free of primes up to P reaches it.
    index_limit = 8 * prime_bound**2
    gap_limit = prime_bound - 1
    cap = (index_limit + gap_limit - 1) ** gap_limit
    for tail_start in (primary["tail_start"], independent["tail_start"]):
        rough = factorial(tail_start)
        for prime in range(2, prime_bound + 1):
            if is_prime(prime):
                rough, _ = strip_power(rough, prime)
        assert rough >= cap
    index_bound = max(primary["tail_start"], independent["tail_start"])
    rows, solutions = smooth_oracle(prime_bound, index_bound)
    transcript = hashlib.sha256()
    for n, gap, first_power in rows:
        transcript.update(f"{n},{gap},{first_power}\n".encode("ascii"))
    assert primary["support_candidates"] == len(rows)
    assert independent["candidate_supports"] == len(rows)
    assert primary["support_transcript_sha256"] == transcript.hexdigest()
    assert independent["support_transcript_sha256"] == transcript.hexdigest()
    assert primary["solutions"] == solutions
    assert independent["solutions"] == solutions
