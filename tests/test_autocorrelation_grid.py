"""Finite integer inputs, translated residuals and failure cases for C10.58."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = (
    Path(__file__).resolve().parents[1] / "scripts/analytic/autocorrelation_grid.py"
)
GRID = runpy.run_path(str(SCRIPT))
P = 10**20


# --- Tests --- #


################################################################
@pytest.mark.parametrize("method", ["direct", "polynomial"])
def test_signed_residuals(method: str) -> None:
    """Test signs on either side of the origin and a packed carry boundary."""
    residuals = GRID[method]
    z = [3, -1, 7, 4, -8]
    assert residuals(z, [], 1) == [3 * P]
    expected = [3 * P + 23, -P - 9, 7 * P + 11, 4 * P - 17, -8 * P + 13]
    assert residuals(z, [2, -3], 5) == expected
    assert residuals([0, 0], [-P], 2) == [0, 0]
    assert residuals([-1, 0], [2**79 - P], 2) == [-P, 2**79 - P]


################################################################
def test_full_grid() -> None:
    """Check every residual and the reported extrema including the final lag."""
    lags, rows = GRID["generate"]()
    assert len(lags) == 13284
    assert len(rows) == 529
    assert lags[-1] == -46638257307850387326
    assert GRID["verify"](lags, rows) == GRID["Bounds"](
        295282673459294443988516,
        759031969295024656220108347079785729653952,
        127499042923100859054463931,
    )
    with pytest.raises(ValueError, match="grid size"):
        GRID["verify"](lags[:-1], rows)
    with pytest.raises(ValueError, match="number of rows"):
        GRID["verify"](lags, rows[:-1])
    lags[0] -= 1
    with pytest.raises(ValueError, match="diagonal"):
        GRID["check_lags"](lags)
    with pytest.raises(ValueError, match="initial lag"):
        GRID["check_intervals"](lags)
    lags[0] += 1
    # This corruption stays in the box but crosses the residual bound.
    lags[-1] -= 10**8 + 1
    with pytest.raises(ArithmeticError, match="large residual at row 528"):
        GRID["verify"](lags, rows)
    lags[-1] = (13283 - 128) * (P // 128) + 1
    with pytest.raises(ArithmeticError, match="lag 13283 outside"):
        GRID["check_lags"](lags)
    with pytest.raises(ArithmeticError, match="interval violation at 13283"):
        GRID["check_intervals"](lags)


################################################################
def test_reject_corrupt_rows(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject shape, size, pivot and residual failures and method disagreement."""
    lags, rows = GRID["generate"]()
    verify = GRID["verify"]
    rows[1] = []
    with pytest.raises(ValueError, match="length of row 1"):
        verify(lags, rows)
    rows[1] = [3000 * P]
    with pytest.raises(ArithmeticError, match="row norm too large at 1"):
        verify(lags, rows)
    rows[1] = [-100 * P]
    with pytest.raises(ArithmeticError, match="small pivot at row 1"):
        verify(lags, rows)
    rows[1] = [0]
    with pytest.raises(ArithmeticError, match="large residual at row 1"):
        verify(lags, rows)
    monkeypatch.setitem(verify.__globals__, "polynomial", lambda *_: [0])
    with pytest.raises(ArithmeticError, match="disagree at row 0"):
        verify(lags, rows)
