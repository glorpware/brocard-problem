"""Protect the signed autocorrelations and nested square-root certificates."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
KERNEL = runpy.run_path(str(SCRIPTS / "analytic/signed_rank_kernel.py"))
JETS = runpy.run_path(str(SCRIPTS / "approximation/square_root_jets.py"))


# --- Tests --- #


################################################################
def test_profile() -> None:
    """Check the exact signed moments and boundary markers."""
    half = KERNEL["HALF"]
    assert KERNEL["moments"](half + half[-2::-1]) == (
        3772416400,
        144642660,
        2730638790132,
    )
    KERNEL["main"]()


################################################################
@pytest.mark.parametrize("values", [[0, 0], [1, -2, 3], [0, -2, 1, 0], [7, 0, -7, 7]])
def test_signed_digits(values: list[int]) -> None:
    """Exercise ties, interior zeros and non-symmetric input."""
    assert KERNEL["packed"](values) == KERNEL["direct"](values)


################################################################
def test_corrupt_moments(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject a spurious final digit."""
    moments = KERNEL["moments"]
    monkeypatch.setitem(moments.__globals__, "packed", lambda _: [5, 3])
    with pytest.raises(ArithmeticError, match="Autocorrelation"):
        moments([1, 2])


################################################################
def test_minor_bounds() -> None:
    """Check strict, repeated and odd factorial ratios."""
    assert JETS["check_minors"]((1, 2)) == 15
    assert JETS["check_prefixes"]((1, 2, 8)) == (8, 7)
    JETS["check_controls"]()


################################################################
def test_corrupt_prefix(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject a broken series even when its leading coefficient is unchanged."""
    check = JETS["check_prefixes"]
    monkeypatch.setitem(check.__globals__, "rational_minors", lambda _: [1, 0])
    with pytest.raises(ArithmeticError, match="Independent prefix"):
        check((1, 2))
