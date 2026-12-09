"""Regression checks for the two strict conditions on a lattice certificate."""

import runpy
from pathlib import Path

import pytest


def test_strict_norm_bound_and_full_covolume(monkeypatch: pytest.MonkeyPatch) -> None:
    """A long basis for a proper sublattice cannot certify the ambient lattice."""
    directory = Path(__file__).resolve().parents[1] / "scripts/arithmetic"
    monkeypatch.syspath_prepend(str(directory))
    check = runpy.run_path(str(directory / "prefix_lattice_certificate.py"))[
        "minimum_squared_bound"
    ]
    basis = [[2, 0], [0, 2]]
    assert check(basis, 4, 3) == 4
    with pytest.raises(ValueError, match="short-vector bound"):
        check(basis, 4, 4)
    with pytest.raises(ValueError, match="wrong squared covolume"):
        check(basis, 2, 3)
