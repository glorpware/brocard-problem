"""Checks for C10.60 including signed profiles with vanishing integral."""

# --- Imports --- #
import json
import runpy
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/analytic/signed_spline.py"
SPLINE = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
@pytest.mark.parametrize("method", ["shifted", "squared"])
def test_small_profiles(method: str) -> None:
    """Check both moment rules against three short, symmetric examples."""
    certificate = SPLINE["Certificate"]
    evaluate = SPLINE[method]
    assert evaluate([1, -2, 1]) == certificate((6, -4, 1), 0, 8, 448)
    assert evaluate([0, 1, 0]) == certificate((1, 0, 0), 1, 2, 14)
    assert evaluate([0, 0, 0]) == certificate((0, 0, 0), 0, 0, 0)


################################################################
def test_full_profile() -> None:
    """Check the full integer certificate, its last short block and faults."""
    heights = SPLINE["read_heights"](SPLINE["DATA"])
    assert len(heights) == 459
    assert heights[228:231] == [99992, 100000, 99992]
    left = SPLINE["shifted"](heights)
    right = SPLINE["squared"](heights)
    verify = SPLINE["verify"]
    assert verify(left, right) > Fraction(81073054, 10**8)
    assert SPLINE["blocks"](left.lags)[-1] == 538010
    with pytest.raises(ValueError, match="symmetric"):
        SPLINE["squared"](heights[:-1])
    short = replace(left, lags=left.lags[:-1])
    with pytest.raises(ValueError, match="lag range"):
        verify(short, short)
    wrong = replace(right, cap=right.cap + 1)
    with pytest.raises(ArithmeticError, match="methods disagree"):
        verify(left, wrong)
    with pytest.raises(ArithmeticError, match="incorrect moments"):
        verify(wrong, wrong)
    unsigned = replace(left, lags=tuple(map(abs, left.lags)))
    with pytest.raises(ArithmeticError, match="signed control"):
        verify(unsigned, unsigned)


################################################################
def test_invalid_data(tmp_path: Path) -> None:
    """Reject malformed profiles including a boolean in an integer field."""
    path = tmp_path / "heights.json"
    path.write_text("[]")
    with pytest.raises(ValueError, match="230 heights"):
        SPLINE["read_heights"](path)
    path.write_text(json.dumps([0] * 229 + [True]))
    with pytest.raises(ValueError, match="integer height at 229"):
        SPLINE["read_heights"](path)
