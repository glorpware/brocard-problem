"""Check the complete support search against independent finite constructions."""

import runpy
from itertools import combinations
from math import factorial, prod
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIMARY: dict[str, Any] = runpy.run_path(
    str(ROOT / "scripts/distances/smooth_pairs.py")
)
INDEPENDENT: dict[str, Any] = runpy.run_path(
    str(ROOT / "scripts/distances/smooth_pairs_independent.py")
)


def test_included_products_match_all_subsets() -> None:
    """Exact suffix pruning respects both sides of every strict boundary."""
    blocks = [(2, 3), (3, 2), (5, 1), (7, 1)]
    products = [
        prod(prime**exponent for prime, exponent in subset)
        for size in range(len(blocks) + 1)
        for subset in combinations(blocks, size)
    ]
    for lower in range(1, prod(q**e for q, e in blocks) + 1):
        actual = sorted(
            value for value, _ in PRIMARY["large_supported_parts"](blocks, lower)
        )
        assert actual == sorted(value for value in products if value > lower)


@pytest.mark.parametrize("bound", [2, 3, 5, 10, 20])
def test_full_support_transcripts_agree(bound: int) -> None:
    """Different valuations, subset searches and power tests agree completely."""
    first = PRIMARY["classify"](bound)
    second = INDEPENDENT["scan"](bound)
    assert first["solutions"] == second["solutions"]
    assert first["support_candidates"] == second["candidate_supports"]
    assert first["support_transcript_sha256"] == second["support_transcript_sha256"]

    # Recompute the certificate integer from the factorial itself; neither
    # enumerator does this division when constructing its incremental tail.
    rough = factorial(first["tail_start"])
    for prime in first["primes"]:
        while rough % prime == 0:
            rough //= prime
    assert rough == int(first["tail_rough_part"])
    assert rough >= int(first["tail_cap"])


@pytest.mark.parametrize("bound", [-1, 0, 1])
def test_invalid_prime_bounds_are_rejected(bound: int) -> None:
    """A prime ceiling below two does not enter the finite-bound routine."""
    with pytest.raises(ValueError, match="at least 2"):
        PRIMARY["classify"](bound)
