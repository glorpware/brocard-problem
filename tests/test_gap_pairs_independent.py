"""Independent checks of the unrestricted-base bounded-gap classifier."""

import runpy
from math import factorial
from pathlib import Path
from typing import Any

import pytest

SCRIPT: dict[str, Any] = runpy.run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "scripts/distances/gap_pairs_independent.py"
    )
)


def brute_representations(first: int, difference: int) -> list[tuple[int, ...]]:
    """Search all bases and their powers directly for a small difference."""
    results = []
    for base in range(2, difference + 1):
        first_power = base
        first_exponent = 1
        while first_power <= difference:
            if first_power > first:
                upper_power = first_power * base
                exponent_gap = 1
                while upper_power - first_power <= difference:
                    if upper_power - first_power == difference:
                        results.append(
                            (
                                first_power - first,
                                base,
                                first_exponent,
                                exponent_gap,
                            )
                        )
                    upper_power *= base
                    exponent_gap += 1
            first_power *= base
            first_exponent += 1
    return sorted(results)


def test_root_boundary_values() -> None:
    """Exact powers and their two neighbors identify off-by-one root errors."""
    for base in [2, 3, 7, 17, 256, 10001, 2**600 + 3]:
        for exponent in [2, 3, 5, 11, 33]:
            power = base**exponent
            assert SCRIPT["floor_root"](power - 1, exponent) == base - 1
            assert SCRIPT["floor_root"](power, exponent) == base
            assert SCRIPT["floor_root"](power + 1, exponent) == base


def test_log_boundary_values() -> None:
    """Integer-log jumps stop exactly after the repeated-base interval."""
    for base in [2, 3, 5, 63, 64, 65, 1024]:
        for exponent in [1, 2, 3, 7, 31]:
            power = base**exponent
            assert SCRIPT["floor_log"](power - 1, base) == exponent - 1
            assert SCRIPT["floor_log"](power, base) == exponent
            assert SCRIPT["floor_log"](power + 1, base) == exponent


def test_pair_enumerator_matches_exhaustive_bases() -> None:
    """The exponent-driven method recovers every small direct-power result."""
    for first in range(1, 13):
        for difference in range(1, 161):
            assert SCRIPT["pair_representations"](
                first, difference
            ) == brute_representations(first, difference)


def test_proper_power_base_descriptions_are_retained() -> None:
    """One shift may have several valid base/exponent descriptions."""
    result = SCRIPT["pair_representations"](1, 4096 - 64)
    assert (63, 2, 6, 6) in result
    assert (63, 4, 3, 3) in result
    assert (63, 8, 2, 2) in result
    assert (63, 64, 1, 1) in result


def test_weighted_rejections_against_unfiltered_enumerator() -> None:
    """Every rejected small factorial pair has no unfiltered representation."""
    valuations: dict[int, int] = {}
    rejections = 0
    for n in range(1, 41):
        remaining = n
        divisor = 2
        while remaining > 1:
            while remaining % divisor == 0:
                remaining //= divisor
                valuations[divisor] = valuations.get(divisor, 0) + 1
            divisor += 1
        first = factorial(n)
        ratio = 1
        for gap in range(1, 9):
            ratio *= n + gap
            if not SCRIPT["weighted_possible"](valuations, first, ratio):
                rejections += 1
                assert SCRIPT["pair_representations"](first, first * (ratio - 1)) == []
    assert rejections > 0


def test_forced_valuation_rejections_against_unfiltered_enumerator() -> None:
    """Each prime-block rejection is checked against the unrestricted solver."""
    valuations: dict[int, int] = {}
    rejections = 0
    for n in range(1, 41):
        remaining = n
        divisor = 2
        while remaining > 1:
            while remaining % divisor == 0:
                remaining //= divisor
                valuations[divisor] = valuations.get(divisor, 0) + 1
            divisor += 1
        first = factorial(n)
        ratio = 1
        for gap in range(1, 9):
            ratio *= n + gap
            if not SCRIPT["forced_valuation_possible"](valuations, first, ratio):
                rejections += 1
                assert SCRIPT["pair_representations"](first, first * (ratio - 1)) == []
    assert rejections > 0


def test_complete_three_gap_classification() -> None:
    """The rigorous finite domain classifies all base supports for t<=3."""
    result = SCRIPT["classify"](3)
    assert result["strict_index_bound"] == 563
    assert result["candidate_pairs_by_gap"] == [9, 18, 25]
    assert result["solutions"] == [
        (2, 1, 2, 2, 2, 1),
        (3, 1, 3, 3, 2, 1),
        (4, 1, 8, 2, 5, 2),
        (5, 3, 81, 201, 1, 1),
    ]


def test_invalid_domains_are_rejected() -> None:
    """Zero or negative bounds cannot silently produce vacuous certificates."""
    for bound in [0, -1]:
        with pytest.raises(ValueError, match="positive"):
            SCRIPT["classify"](bound)
    for value, exponent in [(0, 3), (3, 0), (-1, 2)]:
        with pytest.raises(ValueError, match="positive"):
            SCRIPT["floor_root"](value, exponent)
    for first, difference in [(0, 2), (2, 0), (-1, 2)]:
        with pytest.raises(ValueError, match="positive"):
            SCRIPT["pair_representations"](first, difference)
    for value, base in [(0, 2), (2, 1)]:
        with pytest.raises(ValueError, match="positive"):
            SCRIPT["floor_log"](value, base)
