"""Independent checks of the smooth-base omitted-block enumeration."""

import runpy
from itertools import combinations
from math import prod
from pathlib import Path
from typing import Any

SCRIPT: dict[str, Any] = runpy.run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "scripts/distances/smooth_pairs_independent.py"
    )
)


def factor_blocks(number: int) -> list[tuple[int, int, int]]:
    """Factor a small test integer by trying every possible divisor."""
    result = []
    prime = 2
    while number > 1:
        exponent = 0
        while number % prime == 0:
            number //= prime
            exponent += 1
        if exponent:
            result.append((prime, exponent, prime**exponent))
        prime += 1
    return result


def brute_common_bases(first: int, second: int) -> list[tuple[int, int, int]]:
    """Test every possible base directly without prime valuations."""
    result = []
    for base in range(2, min(first, second) + 1):
        left, i = base, 1
        while left < first:
            left *= base
            i += 1
        if left != first:
            continue
        right, d = base, 1
        while right < second:
            right *= base
            d += 1
        if right == second:
            result.append((base, i, d))
    return result


def test_omitted_products_match_exhaustive_subsets() -> None:
    """Strict cutoff conversion and product masks retain every allowed subset."""
    blocks = [(2, 3, 8), (3, 2, 9), (5, 1, 5), (7, 1, 7)]
    all_subsets = [
        (prod(blocks[index][2] for index in subset), sum(1 << j for j in subset))
        for size in range(len(blocks) + 1)
        for subset in combinations(range(len(blocks)), size)
    ]
    for limit in range(401):
        expected = sorted(item for item in all_subsets if item[0] <= limit)
        assert sorted(SCRIPT["omitted_products"](blocks, limit)) == expected


def test_primitive_root_matches_direct_common_base_search() -> None:
    """Every common base, including proper-power bases, is recovered exactly."""
    for first in range(2, 81):
        blocks = factor_blocks(first)
        for second in range(2, 81):
            expected = brute_common_bases(first, second)
            assert SCRIPT["common_base_representations"](blocks, 0, second) == expected
    assert SCRIPT["common_base_representations"](
        [(2, 12, 4096), (3, 6, 729)], 0, 12**4
    ) == [(12, 6, 4), (144, 3, 2)]


def test_full_hundred_smooth_transcript() -> None:
    """The independent full search reproduces the primary support transcript."""
    result = SCRIPT["scan"](100)
    assert result["solutions"] == [
        (2, 1, 2, 2, 2, 1),
        (3, 1, 3, 3, 2, 1),
        (4, 1, 8, 2, 5, 2),
        (5, 3, 81, 201, 1, 1),
    ]
    assert result["candidate_pairs"] == 1195
    assert result["candidate_supports"] == 8619
    assert result["support_sha256"] == (
        "9b9b3444ec4ad345080a5e29014db7d9b710ccd294895f84738319cf5e5b82f2"
    )
    assert result["support_transcript_sha256"] == (
        "74775e4ca6e1cf00136ab14ffc1ef81e87093aa7398745ab6375d70c0075fd1b"
    )
    assert result["rough_factorial_at_tail"] >= result["tail_cap"]
