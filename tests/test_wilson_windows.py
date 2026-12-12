"""Check Wilson row boundaries and reflected exclusions at both signs."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/modular/wilson_windows.py"
WINDOWS = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_short_wilson_rows() -> None:
    """Modulo 13, the nonzero squares are 1, 3, 4, 9, 10 and 12."""
    # The successors in descending order n=12,...,4 are 0,2,7,12,8,10,6,4,12.
    expected = [False, True, True, False, True, False, True, False, False]
    for method in ("direct", "wilson"):
        assert WINDOWS[method](3) == []
        assert WINDOWS[method](5) == [False]
        assert WINDOWS[method](13) == expected
    assert WINDOWS["longest_run"](expected) == 2
    assert WINDOWS["check_wilson"]([3, 5, 13]) == (10, 2)


################################################################
def test_strict_shift_boundaries() -> None:
    """For p=13 the two restrictions give indices 4 through 11."""
    for method in ("reflected_reduction", "reflected_direct"):
        assert WINDOWS[method](5) == {}
        assert WINDOWS[method](7) == {}
        assert set(WINDOWS[method](13)) == set(range(-2, 6))


################################################################
def test_zero_discriminant() -> None:
    """At r=-1 mod 5 there is no quartic root, but the ordinary square is zero."""
    roots = {0: 0, 1: 1, 4: 2}
    assert WINDOWS["quadratic_method"](-1, 5, roots) == (False, True)
    assert WINDOWS["quadratic_method"](0, 5, roots) == (False, False)


################################################################
def test_two_sided_exclusion() -> None:
    """At 137 a quartic root for +18 defeats the exclusion even though -18 fails."""
    WINDOWS["check_examples"]()
    for method in ("reflected_reduction", "reflected_direct"):
        assert WINDOWS[method](137)[3] == (18, False, False)
        assert WINDOWS[method](53)[3].strict
        pair = WINDOWS[method](313)
        assert pair[4].strict
        assert pair[-4].strict
    assert WINDOWS["check_reflected"]([53, 137, 313])[-1] == [(313, 4)]


################################################################
def test_first_witness_not_just_any(monkeypatch: pytest.MonkeyPatch) -> None:
    """A later prime cannot replace the first witness 29 at index 12."""
    check = WINDOWS["check_examples"]
    monkeypatch.setitem(check.__globals__, "WILSON_CONTROLS", ((12, 31),))
    with pytest.raises(ArithmeticError, match="first witness 12 29"):
        check()


################################################################
def test_incomplete_prime_list(monkeypatch: pytest.MonkeyPatch) -> None:
    """Trial division detects a sieve that silently omitted a prime."""
    main = WINDOWS["main"]
    monkeypatch.setitem(main.__globals__, "sieve", lambda _: [2, 3, 7])
    with pytest.raises(ArithmeticError, match="prime list"):
        main()


################################################################
def test_wrong_reflected_coefficient(monkeypatch: pytest.MonkeyPatch) -> None:
    """Enumeration of factorial residues detects a corrupted shift coefficient."""
    check = WINDOWS["check_reflected"]
    monkeypatch.setitem(check.__globals__, "coefficient", lambda *_: 1)
    with pytest.raises(ArithmeticError, match="reflected rows 13"):
        check([13])
