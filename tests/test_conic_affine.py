"""Adversarial controls for the affine lift of the factorial order rows."""

# --- Imports --- #
from pathlib import Path
from runpy import run_path

import pytest

# --- Configuration --- #
API = run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/modular/conic_affine.py")
)
POINTS = API["POINTS"]


# --- Tests --- #


################################################################
def test_dyadic_denominator() -> None:
    """The denominator is halved in this maximal order, changing the sign at 37."""
    beta = (9, 1, 4)
    assert POINTS["denominator"](33, beta) == 2
    assert API["quartic"](33, beta, 37, True) == -1
    assert API["trace_sign"](3, beta, 37) == -1
    rows = API["Rows"](33, (3, 11), (37,), ())
    assert API["solve_columns"](rows, 3, beta) == {1}
    assert pow(2, 18, 37) == 36


################################################################
def test_depth_matters() -> None:
    """A first-level square at 73 does not extend to the second level."""
    rows = API["Rows"](2, (2,), (), (73,))
    roots = {73: {k * k % 73: k for k in range(1, 37)}}
    assert 2 in roots[73]
    assert API["solve_rows"](rows, (2, 1, 1), roots) == set()
    assert API["solve_columns"](rows, 2, (2, 1, 1)) == set()


################################################################
def test_affine_replay() -> None:
    """Include the prime with both attainable outputs at a nonsolution."""
    data = API["replay"](736)
    assert data[4, 0, 3] == data[5, 0, 6] == data[7, 1, 14] == {1}
    assert data[22, 0, 42] == {1, 11}
    for u, count, last, assignments in ((0, 24, 123, 27), (1, 103, 474, 109)):
        retained = [(n, v) for (n, h, _), v in data.items() if h == u and v]
        assert len(retained) == count
        assert max(n for n, _ in retained) == last
        assert sum(len(v) for _, v in retained) == assignments


################################################################
def test_bad_rational_point() -> None:
    """A corrupted certificate must never be treated as an empty affine space."""
    with pytest.raises(ArithmeticError, match="input norm"):
        POINTS["unit_point"](2, 2, (3, 1, 1), (73,))
    with pytest.raises(ArithmeticError, match="wrong conic"):
        API["solve_columns"](API["Rows"](2, (2,), (), (73,)), 2, (2, 1, 2))


################################################################
def test_inert_prime() -> None:
    """Directly compare the two sign calculations in a nonsplit algebra."""
    # D=2 is inert at 3. The rational point has norm 1.
    beta = (3, 2, 1)
    assert API["quartic"](2, beta, 3, False) == -1
    assert API["trace_sign"](1, beta, 3) == -1
