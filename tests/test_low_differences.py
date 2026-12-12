"""Check signed products, shared factors and the monic square root expansion."""

# --- Imports --- #
import runpy
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/low_differences.py"
LOW = runpy.run_path(str(SCRIPT))


# --- Tests --- #


################################################################
def test_signed_relation() -> None:
    """At F=72 the only nonempty square uses indices 3, 4, 6 and 8."""
    # The other indices have private primes 71, 17, 47 and 23.
    # Valuations at 7 and 2 tie 3, 4 and 8 together. The sign forces 6.
    rows = LOW["prime_rows"](72, 8)
    expected = {0, 0b10101100}
    assert LOW["direct_relations"](72, 8) == expected
    assert LOW["parity_relations"](rows, 8) == expected
    del rows[-1]
    assert LOW["parity_relations"](rows, 8) == {0, 32, 140, 172}


################################################################
def test_zero_difference() -> None:
    """At the endpoint 5²=F there is no squareclass for the last term."""
    for method in ("direct_relations", "prime_rows"):
        with pytest.raises(ArithmeticError, match="negative differences"):
            LOW[method](25, 5)
    with pytest.raises(ArithmeticError, match="negative differences"):
        LOW["private_part"](25, 1, 5)


################################################################
def test_two_private_certificates() -> None:
    """Repeated division removes shared powers and retains private small primes."""
    # At t=1 the other differences share 2³ with 2⁸·7.
    assert LOW["private_part"](1 + 2**8 * 7, 1, 3) == 7
    # 119=7·17 is coprime to 116, 111, 104 and 95, even though 7 ≤ 2·5.
    assert LOW["private_part"](120, 1, 5) == 119
    assert LOW["strip_small_factors"](119, 10) == 17


################################################################
def test_monic_root() -> None:
    """For (X-1)(X-9), the polynomial part of four times the root is 4X-20."""
    assert LOW["root_by_recursion"]([9, -10, 1]) == [-20, 4]
    assert LOW["root_by_catalan"]((1, 3)) == [-20, 4]
    LOW["check_expansion"]((1, 3))


################################################################
def test_corrupt_expansion(monkeypatch: pytest.MonkeyPatch) -> None:
    """The square recurrence must reject a wrong constant in the binomial form."""
    check = LOW["check_expansion"]
    monkeypatch.setitem(check.__globals__, "root_by_catalan", lambda _: [-19, 4])
    with pytest.raises(ArithmeticError, match="forms disagree"):
        check((1, 3))


################################################################
def test_missing_table(monkeypatch: pytest.MonkeyPatch) -> None:
    """A replay that skips the small cases cannot certify their counts."""
    main = LOW["main"]
    monkeypatch.setitem(main.__globals__, "SMALL_INDICES", ())
    with pytest.raises(ArithmeticError, match="small table"):
        main()
