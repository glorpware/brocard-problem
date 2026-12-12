"""Check the two-root square criterion, parity rows and private valuations."""

# --- Imports --- #
import runpy
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/paired_probes.py"
PAIRED = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_signed_norm_root() -> None:
    """The root 1 + 2√3 has norm -11, so only the negative choice works."""
    assert PAIRED["algebra_square"](13, 4, 3)
    # In the split case D=9, the two evaluations are 4 and 16.
    assert PAIRED["algebra_square"](10, -2, 9)
    # A norm square can instead have two negative coordinates.
    assert not PAIRED["algebra_square"](-10, -2, 9)


################################################################
def test_nonempty_relation() -> None:
    """For M²=115 the product H₂H₈ equals (85+2M)²."""
    expected = ({0, 3}, {0, 3})
    assert PAIRED["direct_masks"](114, (2, 8)) == expected
    assert PAIRED["parity_masks"](114, 9, (2, 8)) == expected


################################################################
def test_four_norm_entries_split_into_pairs() -> None:
    """At n=12, four valuations at 13 equal one, with two per root."""
    offsets = (3, 4, 9, 10)
    f = 4 * factorial(12)
    for a in offsets:
        norm = (a * a + 1) ** 2 - (2 * a) ** 2 * (f + 1)
        assert norm % 13 == 0
        assert norm % 13**2 != 0
    norms, graph = PAIRED["parity_rows"](f, 12, offsets)
    assert norms[13] == 0b1111
    assert graph[13, 7] == 0b0101
    assert graph[13, 6] == 0b1010
    assert PAIRED["solve"]([graph[13, 7], graph[13, 6]], 4) == {0, 5, 10, 15}


################################################################
def test_private_powers() -> None:
    """Strip every shared power even if one gcd removes only a single copy."""
    assert PAIRED["private"](2**7 * 3**2 * 11**3, 6) == 11**3
    with pytest.raises(ArithmeticError, match="positive"):
        PAIRED["private"](-1, 6)


################################################################
def test_scaled_root() -> None:
    """The leading terms at offsets 2 and 3 give 576(24X-337/12)."""
    assert PAIRED["scaled_series"]((2, 3), 576) == [-16_176, 13_824]
    assert PAIRED["check_expansion"]((2, 3)) == 1
    with pytest.raises(ArithmeticError, match="integral scaled root"):
        PAIRED["scaled_series"]((2, 3), 1)


################################################################
def test_corrupt_expansion(monkeypatch: pytest.MonkeyPatch) -> None:
    """The independent rational recursion must detect a missing coefficient."""
    check = PAIRED["check_expansion"]
    monkeypatch.setitem(check.__globals__, "scaled_series", lambda *_: [0, 13_824])
    with pytest.raises(ArithmeticError, match="scaled coefficients"):
        check((2, 3))


################################################################
def test_missing_table(monkeypatch: pytest.MonkeyPatch) -> None:
    """Running no small cases must fail even if the remaining methods agree."""
    main = PAIRED["main"]
    monkeypatch.setitem(main.__globals__, "SMALL_INDICES", ())
    with pytest.raises(ArithmeticError, match="small table"):
        main()
