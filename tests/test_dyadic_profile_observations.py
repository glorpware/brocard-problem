"""Tests for the A11 observation script: literal factorials and trial division."""

# --- Imports --- #
import math
import runpy
from pathlib import Path
from typing import Any

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
SCRIPT: dict[str, Any] = runpy.run_path(
    str(ROOT / "scripts/arithmetic/dyadic_profile_observations.py")
)
ORACLE_INDEX_LIMIT = 40
ORACLE_COVERAGE_LIMIT = 400

# --- Independent oracles --- #


################################################################
def trial_primes(limit: int) -> list[int]:
    """Return the primes up to `limit` by trial division."""
    primes = []
    for candidate in range(2, limit + 1):
        if all(candidate % divisor for divisor in range(2, math.isqrt(candidate) + 1)):
            primes.append(candidate)
    return primes


################################################################
def literal_valuation(n: int, prime: int) -> int:
    """Return v_p(n!) by dividing the literal factorial."""
    value = math.factorial(n)
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


################################################################
def empty_cells_by_definition(n: int, scales: int) -> int:
    """Count the cells (T/(k+1), T/k] without a prime, testing k*p <= T < (k+1)*p."""
    modulus = 1 << scales
    largest_index = modulus * n // 2
    primes = trial_primes(n)
    empty = 0
    for quotient in range(modulus, 2 * modulus):
        holds_prime = False
        for prime in primes:
            if quotient * prime <= largest_index < (quotient + 1) * prime:
                holds_prime = True
        if not holds_prime:
            empty += 1
    return empty


# --- Tests --- #


################################################################
def test_block_valuations_match_literal_factorials() -> None:
    """Profiles and valuations agree with divisions of the literal factorials."""
    for n in range(2, ORACLE_INDEX_LIMIT + 1):
        for scales in (1, 2, 3):
            expected: list[list[tuple[int, int]]] = [[] for _ in range(1 << scales)]
            for prime in trial_primes(n):
                code = 0
                for exponent in range(scales):
                    code = 2 * code + literal_valuation(n << exponent, prime) % 2
                expected[code].append((prime, literal_valuation(n, prime)))
            assert SCRIPT["block_valuations"](n, scales) == expected


################################################################
def test_block_shares_hand_computed() -> None:
    """4! = 2^3 * 3 has only odd exponents; 6! = 2^4 * 3^2 * 5 has one, at 5."""
    assert SCRIPT["block_shares"](4, 1) == [0.0, 1.0]
    even_share, odd_share = SCRIPT["block_shares"](6, 1)
    assert odd_share == pytest.approx(math.log(5) / math.log(720))
    assert even_share + odd_share == pytest.approx(1.0)


################################################################
def test_admissible_range_boundary() -> None:
    """2^118 lies between 74^19 and 75^19, and 2^158 between 318^19 and 319^19."""
    assert 74**19 < 2**118 < 75**19
    assert not SCRIPT["is_admissible"](74, 1)
    assert SCRIPT["is_admissible"](75, 1)
    assert 318**19 < 2**158 < 319**19
    assert not SCRIPT["is_admissible"](318, 2)
    assert SCRIPT["is_admissible"](319, 2)


################################################################
def test_missing_cells_hand_computed() -> None:
    """For n = 8, s = 1 the cells are (2, 8/3] and (8/3, 4]; only (8/3, 4] has a prime.

    The table of pi(x) for x <= 8 is written out by hand.
    """
    counts = SCRIPT["prime_counts"](8)
    assert counts == [0, 0, 1, 2, 2, 3, 3, 4, 4]
    assert SCRIPT["missing_cells_by_counts"](8, 1, counts) == 1
    assert SCRIPT["missing_cells_by_primes"](8, 1, [2, 3, 5, 7]) == 1


################################################################
def test_missing_cells_match_the_definition() -> None:
    """Both methods agree with the defining inequalities, empty cells included."""
    counts = SCRIPT["prime_counts"](ORACLE_COVERAGE_LIMIT)
    primes = trial_primes(ORACLE_COVERAGE_LIMIT)
    some_cell_empty = False
    for n in range(4, ORACLE_COVERAGE_LIMIT + 1, 7):
        for scales in (1, 2, 3, 4):
            expected = empty_cells_by_definition(n, scales)
            some_cell_empty = some_cell_empty or expected > 0
            assert SCRIPT["missing_cells_by_counts"](n, scales, counts) == expected
            assert SCRIPT["missing_cells_by_primes"](n, scales, primes) == expected
    assert some_cell_empty


################################################################
def test_coverage_summary_small_range() -> None:
    """Up to 400 the admissible pairs are (n, 1) for n >= 75 and (n, 2) for n >= 319."""
    summary = SCRIPT["coverage_summary"](ORACLE_COVERAGE_LIMIT)
    assert summary["admissible_pairs"] == (400 - 75 + 1) + (400 - 319 + 1)
    assert summary["largest_modulus"] == 4
    assert summary["pairs_with_empty_cell_by_counts"] == []
    assert summary["largest_scale_pairs_with_empty_cell_by_primes"] == []
    assert summary["pairs_with_prime_square_not_above_T"] == []
