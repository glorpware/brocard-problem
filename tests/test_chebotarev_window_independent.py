"""Check the independent witness certificate against the original quartic."""

import runpy
from pathlib import Path

import pytest

independent = runpy.run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "scripts/arithmetic/chebotarev_window_independent.py"
    )
)


def test_zero_is_a_square_and_small_exceptions_are_preserved() -> None:
    """The square factor in p+2 must not create a spurious prime witness."""
    rows = independent["scan"](13, 37)
    assert rows == [(5, 13), (7, 19), (13, 37)]
    assert independent["canonical_rows"](rows) == b"5,13\n7,19\n13,37\n"


def test_witnesses_against_original_quartic_residues() -> None:
    """Every reported witness excludes the original equation modulo its prime."""
    for p, q in independent["scan"](1000, 1000):
        assert all((w * w + p + 1) ** 2 % q != 1 for w in range(q))


def test_incomplete_witness_search_fails() -> None:
    """An insufficient witness bound cannot produce a complete-looking report."""
    with pytest.raises(ValueError, match=r"p=13.*coverage is incomplete"):
        independent["scan"](13, 31)
