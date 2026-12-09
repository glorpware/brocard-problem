"""Verify unrestricted-base searches against finite exhaustive constructions."""

import runpy
from math import factorial, prod
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIMARY: dict[str, Any] = runpy.run_path(str(ROOT / "scripts/distances/gap_pairs.py"))
INDEPENDENT: dict[str, Any] = runpy.run_path(
    str(ROOT / "scripts/distances/gap_pairs_independent.py")
)


def test_difference_representations_against_exhaustive_bases() -> None:
    """Every power difference <=1000, including alternate bases, is recovered."""
    reference: dict[int, list[tuple[int, int, int, int]]] = {}
    for base in range(2, 34):
        for first_exponent in range(1, 10):
            for exponent_gap in range(1, 11 - first_exponent):
                power = base**first_exponent
                difference = power * (base**exponent_gap - 1)
                if difference <= 1000:
                    reference.setdefault(difference, []).append(
                        (power - 1, base, first_exponent, exponent_gap)
                    )
    for difference in range(1, 1001):
        assert PRIMARY["representations"](1, difference) == sorted(
            reference.get(difference, [])
        )


def test_polynomial_inverse_boundaries() -> None:
    """The inverse preserves both sides of each exact polynomial threshold."""
    for exponent in range(2, 11):
        for base in range(2, 31):
            threshold = base**exponent - base
            assert PRIMARY["inverse_power_difference"](threshold, exponent) == base
            assert (
                PRIMARY["inverse_power_difference"](threshold + 1, exponent)
                == base + 1
            )
    for exponent in [2, 3, 7, 31]:
        for base in [2**80 + 257, 10**60 + 1]:
            threshold = base**exponent - base
            assert PRIMARY["inverse_power_difference"](threshold - 1, exponent) == base
            assert PRIMARY["inverse_power_difference"](threshold, exponent) == base
            assert (
                PRIMARY["inverse_power_difference"](threshold + 1, exponent)
                == base + 1
            )


@pytest.mark.parametrize("filter_name", ["forced_possible", "weighted_possible"])
def test_valuation_rejections_against_unfiltered_search(filter_name: str) -> None:
    """Each valuation rejection must have no exact power representation."""
    primes = PRIMARY["primes_below"](31)
    rejections = 0
    for n in range(1, 31):
        first = factorial(n)
        valuations = PRIMARY["factorial_exponents"](n, primes)
        assert prod(prime**exponent for prime, exponent in valuations) == first
        ratio = 1
        for gap in range(1, 11):
            ratio *= n + gap
            if not PRIMARY[filter_name](first, ratio, valuations):
                rejections += 1
                assert not INDEPENDENT["pair_representations"](
                    first, first * (ratio - 1)
                )
    assert rejections > 0


@pytest.mark.parametrize("gap_bound", [1, 3, 5])
def test_independent_complete_gap_searches_agree(gap_bound: int) -> None:
    """Different cutoffs, prime tables and inversions give identical transcripts."""
    first = PRIMARY["classify"](gap_bound)
    second = INDEPENDENT["classify"](gap_bound)
    for field in [
        "solutions",
        "candidate_pairs_by_gap",
        "largest_candidate_index_by_gap",
        "candidate_transcript_sha256",
    ]:
        assert first[field] == second[field]


@pytest.mark.parametrize("bound", [-1, 0])
def test_invalid_gap_bounds(bound: int) -> None:
    """Reject nonpositive gap domains before constructing a prime table."""
    with pytest.raises(ValueError, match="positive"):
        PRIMARY["classify"](bound)
