"""Exhaustive small-subset oracles for factorial prime-power capacity bounds."""

import ast
import json
import runpy
import subprocess
import sys
from itertools import combinations
from math import factorial, isqrt, prod
from pathlib import Path
from typing import Any

import pytest

REPOSITORY = Path(__file__).resolve().parents[1]
SCRIPT = REPOSITORY / "scripts" / "arithmetic" / "factor_capacity.py"
DATA = REPOSITORY / "docs" / "data" / "r4-factor-capacity.json"


def load_script() -> dict[str, Any]:
    """Load the capacity script without executing its command-line entry point."""
    return runpy.run_path(str(SCRIPT))


def exhaustive_bounds(n: int) -> tuple[int | None, int | None, int | None]:
    """Factor n!/4 directly and enumerate every subset of its complete blocks."""
    remaining = factorial(n) // 4
    blocks = []
    divisor = 2
    while remaining > 1:
        block = 1
        while remaining % divisor == 0:
            block *= divisor
            remaining //= divisor
        if block > 1:
            blocks.append(block)
        divisor += 1
    target = isqrt(factorial(n) // 4)
    best: list[int | None] = [None, None, None]
    for count in range(len(blocks) + 1):
        for chosen in combinations(blocks, count):
            value = prod(chosen)
            if value < target:
                continue
            if best[0] is None:
                best[0] = count
            parity_slot = 1 if value % 2 == 0 else 2
            if best[parity_slot] is None:
                best[parity_slot] = count
    return best[0], best[1], best[2]


def test_both_methods_match_exhaustive_subsets() -> None:
    """The bounds through 30 are exact minima over every permissible subset."""
    capacity = load_script()
    for n in range(4, 31):
        expected = exhaustive_bounds(n)
        for method in ("analyze_legendre", "analyze_dynamic"):
            row = capacity[method](n)
            actual = (
                row["each_factor_min_prime_count"],
                row["even_factor_min_prime_count"],
                row["odd_factor_min_prime_count"],
            )
            assert actual == expected, (n, method)


def test_dynamic_comparison_handles_square_boundaries() -> None:
    """The strict (x+1)²>N comparison reproduces floor(sqrt(N)) at boundaries."""
    dynamic = load_script()["dynamic_count"]
    assert dynamic([2], 8) == 1
    assert dynamic([2], 9) is None
    assert dynamic([], 3) == 0
    assert dynamic([], 4) is None
    assert dynamic([5, 3], 30, 2, 1) == 2
    assert dynamic([3, 5], 30, 2, 1) == 2


def test_committed_capacity_rows_reproduce() -> None:
    """Two complete methods reproduce all thirteen recorded indices through 10000."""
    capacity = load_script()
    actual = capacity["survey"](list(capacity["DEFAULT_INDICES"]))
    assert actual == json.loads(DATA.read_text(encoding="utf-8"))
    excluded = [
        row["n"] for row in actual["rows"] if row["excluded_by_support_counts_alone"]
    ]
    assert excluded == [6, 8]
    for n in (4, 5, 7):
        row = capacity["analyze_legendre"](n)
        assert not row["excluded_by_support_counts_alone"]


def test_capacity_disagreement_cannot_be_recorded() -> None:
    """A wrong second computation causes an error before verified output exists."""
    survey = load_script()["survey"]
    survey.__globals__["analyze_dynamic"] = lambda n: {}
    with pytest.raises(ValueError, match="capacity methods differ at n=4"):
        survey([4])


def test_verification_has_no_removable_asserts() -> None:
    """The production checks remain present when Python is run with -O."""
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    assert not any(isinstance(node, ast.Assert) for node in ast.walk(tree))


@pytest.mark.parametrize("method", ["analyze_legendre", "analyze_dynamic"])
def test_small_factorial_indices_are_refused(method: str) -> None:
    """The normalization n!/4 with positive 2-block is used only for n>=4."""
    with pytest.raises(ValueError, match="at least 4"):
        load_script()[method](3)


def test_index_order_is_canonical() -> None:
    """Unordered valid inputs produce increasing rows and a stable certificate."""
    survey = load_script()["survey"]
    assert survey([8, 4, 7]) == survey([4, 7, 8])


@pytest.mark.parametrize(
    ("indices", "message"),
    [([], "at least one"), ([4, 4], "duplicate"), ([4, -1], "at least 4")],
)
def test_invalid_index_lists_fail_before_computation(
    indices: list[int], message: str
) -> None:
    """Empty, repeated or out-of-domain indices cannot enter a data certificate."""
    with pytest.raises(ValueError, match=message):
        load_script()["survey"](indices)


@pytest.mark.parametrize("indices", [("4", "4"), ("4", "-1")])
def test_cli_refuses_invalid_indices_without_writing(
    indices: tuple[str, str], tmp_path: Path
) -> None:
    """The CLI reports a usage error and writes no output for invalid requests."""
    output = tmp_path / "invalid.json"
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--indices", *indices, "--output", str(output)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "error:" in result.stderr
    assert not output.exists()
