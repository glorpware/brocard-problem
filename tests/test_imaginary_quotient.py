"""Verify the two class-group algorithms including orientation and subgroup size."""

# --- Imports --- #
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
M = run_path(str(ROOT / "scripts/arithmetic/imaginary_quotient.py"))
V = run_path(str(ROOT / "scripts/arithmetic/verify_pell_plateau_expansion.py"))
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19]


# --- Composition and orientation --- #


################################################################
def test_mixed_basis() -> None:
    """Exercise sign ties and rational content on a nonprincipal order-three class."""
    x, y, z = (2, 1, 3), (2, -1, 3), (1, 1, 6)
    assert M["normalize"](3, 1, 2) == y
    assert M["canonical"](-23, 2, 9) == x
    assert M["compose"](-23, x, y) == z
    assert M["power"](-23, x, 2) == y
    assert M["power"](-23, x, 3) == z
    assert M["normalize"](4, -4, 7) == (4, 4, 7)
    assert M["canonical"](-15, 2, -1) == (2, 1, 2)
    assert M["normalize"](2, -1, 2) == (2, 1, 2)
    assert M["normalize"](1, 39, 386) == z
    with pytest.raises(ArithmeticError, match="basis"):
        M["canonical"](-23, 2, 2)
    with pytest.raises(ArithmeticError, match="positive definite"):
        M["normalize"](2, 4, 2)


################################################################
@pytest.mark.parametrize("disc", [-23, -59, -104, -231, -419, -4027])
def test_orientations(disc: int) -> None:
    """Both directions on every split line, including infinity and dyadic roots."""
    forms = V["reduced_imaginary"](disc)
    for p in PRIMES:
        directions = [r for r in range(2 * p) if (r * r - disc) % (4 * p) == 0]
        if len(directions) != 2:
            continue
        for sign in directions:
            ideal = M["canonical"](disc, p, sign)
            for form in forms:
                other = M["neighbor"](form, p, sign)
                assert other == M["compose"](disc, form, ideal)
                assert M["neighbor"](other, p, -sign) == form
    with pytest.raises(ArithmeticError, match="oriented"):
        M["neighbor"](forms[0], 3, 1 - disc % 2)


# --- Quotient size and arithmetic controls --- #


################################################################
def test_two_different_groups_of_order_nine() -> None:
    """One generator suffices at -419, while two are needed at -4027."""
    for disc, prefix in (
        (-419, ((3, 1), (5, 1), (7, 1), (13, 1))),
        (-4027, ((13, 3), (17, 1), (19, 1))),
    ):
        assert len(V["reduced_imaginary"](disc)) == 9
        assert M["project"](disc, 9, PRIMES) == (9, prefix)
        assert M["walk"](disc, 9, 19) == (9, prefix)
    with pytest.raises(ArithmeticError, match="exceeds"):
        M["project"](-419, 3, PRIMES)
    with pytest.raises(ArithmeticError, match="exceeds"):
        M["walk"](-419, 3, 19)


################################################################
def test_cubic_positive_controls() -> None:
    """Exercise exact integer roots rather than testing only root-free factorials."""
    for z in range(4, 111, 2):
        f = z * z * (z - 3) // 4
        for offset in (-1, 0, 1):
            assert M["integral_root"](f + offset) == (offset == 0)
            assert M["shifted_cube"](f + offset) == (offset == 0)


################################################################
def test_audited_prefix(capsys: pytest.CaptureFixture[str]) -> None:
    """Check a surviving triadic class and the new obstruction at eleven."""
    rows = M["collect"](19, recount=True)
    by_n = {row.n: row for row in rows}
    assert by_n[17].initial == 3
    assert by_n[17].steps == ()
    assert by_n[11].steps == ((2, 1), (5, 1))
    M["report"](rows)
    assert "S-class survivors [17, 18]" in capsys.readouterr().out
    with pytest.raises(ArithmeticError, match="range"):
        M["collect"](51, recount=False)
    with pytest.raises(ArithmeticError, match="discriminant"):
        M["solve"](11, 12, -230)
    with (
        patch.dict(M["solve"].__globals__, {"walk": lambda *_args: (3, ())}),
        pytest.raises(ArithmeticError, match="subgroup disagreement"),
    ):
        M["solve"](11, 12, -231)


# --- Local characters --- #


################################################################
def test_lift_depths() -> None:
    """Distinguish all three first-failure levels in the strict test."""
    program = run_path(str(ROOT / "scripts/arithmetic/imaginary_units.py"))
    for d, n, levels in [
        (24310, 17, ((3,),)),
        (12155, 18, ((), (3,))),
        (35830670759, 48, ((), (), (3,))),
    ]:
        assert program["compare"](n, d) == levels
    with pytest.raises(ArithmeticError, match="wrong d"):
        program["compare"](48, 7)
    with pytest.raises(ArithmeticError, match="integer order"):
        program["enclosed"](5)


################################################################
def test_local_powers() -> None:
    """Exercise local roots of unity and both residues of three in a quadratic ring."""
    program = run_path(str(ROOT / "scripts/arithmetic/imaginary_units.py"))
    for d in (2, 3, 6, 7, 10, 15):
        unit = program["enclosed"](d)
        assert unit == program["fundamental"](d)
        for p in (2, 3, 5, 7, 13, 19):
            for a in (1, 2):
                direct = program["possible"](d, unit, p, a)
                assert direct == program["local"](d, unit, p, a)
                cube = program["repeated"](d, *unit, a, 3 ** (a + 1) * p)
                assert program["possible"](d, cube, p, a)
                assert program["local"](d, cube, p, a)


################################################################
def test_cli(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Run both programs over the complete range with the certified class numbers."""
    for name in ("imaginary_quotient", "imaginary_units"):
        monkeypatch.setattr("sys.argv", [name])
        run_path(str(ROOT / f"scripts/arithmetic/{name}.py"), run_name="__main__")
    output = capsys.readouterr().out
    assert "rows 42 sha256 a9815abd" in output
    assert "49 35830670759 (54, 80) ((), (), (3,))" in output
