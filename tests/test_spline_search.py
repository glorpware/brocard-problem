"""Regression tests for the deterministic height search in C10.59."""

# --- Imports --- #
import json
import runpy
from pathlib import Path
from types import SimpleNamespace

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/analytic/spline_search.py"
SEARCH = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_moments_and_derivatives() -> None:
    """Check the lag derivatives by exact symmetric differences of quadratics."""
    moments = SEARCH["moments"]
    assert moments([1, 2]) == ([6, 4, 1], 4, 16, 448)
    half = [-3, 7, 13, 17]
    values = half + half[-2::-1]
    for k in range(len(values)):
        changes = SEARCH["changes"](values, [2, 2, 2, 1], k)
        for i, derivative in enumerate(changes):
            plus = half.copy()
            plus[i] += 1
            minus = half.copy()
            minus[i] -= 1
            assert 2 * derivative == moments(plus)[0][k] - moments(minus)[0][k]


################################################################
def test_descent_arithmetic() -> None:
    """Solve a signed system and check interpolation with zero at the next knot."""
    solve = SEARCH["solve"]
    assert solve([[2, -1], [-1, 2]], [5, -4]) == [2, -1]
    with pytest.raises(ArithmeticError, match="pivot at 1"):
        solve([[1, 1], [1, 1]], [0, 0])
    assert SEARCH["interpolate"]([2, 7]) == [8000, 16000, 30000, 50000, 70000]


################################################################
def test_short_schedule(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Keep the full stage schedule on a tiny seed and check the JSON interface."""
    settings = SEARCH["main"].__globals__
    toy = SimpleNamespace(run_path=lambda _: {"HALF": [1, 3, 5]})
    monkeypatch.setitem(settings, "runpy", toy)
    monkeypatch.setitem(settings, "LENGTHS", (4, 6))
    SEARCH["main"]()
    heights = json.loads(capsys.readouterr().out)
    assert len(heights) == 15
    assert heights[-1] == 100000
    assert SEARCH["score"](heights) > SEARCH["score"]([1, 3, 5])
