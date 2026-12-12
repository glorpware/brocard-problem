"""Check Wilson clumps against small factorials and literal word counts."""

# --- Imports --- #
import re
import runpy
from collections import Counter
from itertools import product
from math import factorial
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/analytic/wilson_clumps.py"
CLUMPS = runpy.run_path(str(SCRIPT))
BROWN_PAIRS = ((4, 5), (5, 11), (7, 71))


# --- Arithmetic controls --- #


################################################################
def test_known_squares_and_nonresidues() -> None:
    """Modulo 11 the six successors at n=9,...,4 are 2,6,3,6,0,3."""
    words = CLUMPS["checked_words"](11, 6)
    assert words == {11: "--+-0+", 13: "--+-+-", 17: "++++++", 19: "--++++"}
    for n, m in BROWN_PAIRS:
        assert factorial(n) + 1 == m**2
        assert words[11][9 - n] == ("0" if m == 11 else "+")
    sample = CLUMPS["census"](words, 6, 2)
    assert sample.frequencies == {0: 1, 1: 3}
    assert sample.sites == {(1, 0): 3}
    assert sample.overlapping_words == 3


################################################################
def test_prefix_dependencies() -> None:
    """Repeated rows forbid a start at 2, and a square forbids five from 3."""
    assert factorial(1) * (factorial(1) + 1) == factorial(2) * (factorial(2) - 1)
    assert 42 * 30 * 35 == 210**2
    for i, row in ((3, 42), (5, 30 * 22**2), (7, 35 * (12 * 71) ** 2)):
        assert factorial(i) * (factorial(i) + 1) == row
    for word in CLUMPS["checked_words"](11, 7).values():
        assert word[0] == word[1]
        assert word[2:7:2] != "---"


################################################################
def test_zero_factorial_and_zero_symbol() -> None:
    """At p=3 include n=0. At p=19 the zero at n=9 separates two minuses."""
    assert CLUMPS["checked_words"](3, 2) == {3: "--", 5: "--"}
    words = CLUMPS["checked_words"](19, 10)
    assert words[19] == "--+++++-0-"
    sample = CLUMPS["census"]({19: words[19]}, 10, 1)
    assert sample.sites == {(1, 1): 1, (8, 0): 1, (10, 0): 1}


################################################################
def test_long_run_and_neighbors() -> None:
    """Evaluate the full factorials on both sides of the run at 10,709."""
    p = 10_709
    expected = [1] + [p - 1] * 14 + [1]
    powers = [pow(factorial(n) + 1, (p - 1) // 2, p) for n in range(10_683, 10_699)]
    assert powers == expected
    for method in ("factorial_word", "wilson_word"):
        word = CLUMPS[method](p, 32)
        assert word[9:25] == "+" + "-" * 14 + "+"
        assert (11, 9) in CLUMPS["census"]({p: word}, 32, 5).sites


# --- Combinatorial controls --- #


################################################################
def test_all_short_ternary_words() -> None:
    """Compare every possible boundary and zero pattern with regular expressions."""
    width = 6
    for symbols in product("+-0", repeat=width):
        word = "".join(symbols)
        for h in range(1, width + 1):
            expected = [
                (match.start() + 1, len(match[0]) - h)
                for match in re.finditer(rf"-{{{h},}}", word)
            ]
            assert CLUMPS["parse_runs"](word, h) == expected
            assert CLUMPS["enumerate_sites"](word, h) == expected


################################################################
def test_clipping_and_overlaps() -> None:
    """Truncate the last clump to the window and count its overlapping words."""
    sample = CLUMPS["census"]({1: "---+-----", 2: "++--+0---"}, 8, 3)
    assert sample.sites == {(1, 0): 1, (5, 1): 1}
    assert sample.frequencies == {0: 1, 2: 1}
    assert sample.overlapping_words == 3


################################################################
def test_fair_word_frequencies() -> None:
    """Enumerate all sign choices and count long gaps between pluses literally."""
    width = 10
    for h in range(1, width + 1):
        expected: Counter[int] = Counter()
        for signs in product("+-", repeat=width):
            gaps = "".join(signs).split("+")
            expected[sum(len(gap) >= h for gap in gaps)] += 1
        assert CLUMPS["fair_counts"](width, h) == expected
        assert CLUMPS["gap_counts"](width, h) == expected


################################################################
def test_small_replay(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Of 64 words, 21 lack adjacent minuses and five have two long runs."""
    main = CLUMPS["main"]
    monkeypatch.setitem(main.__globals__, "X", 11)
    monkeypatch.setitem(main.__globals__, "WINDOWS", ((4, 0), (6, 0)))
    main()
    assert capsys.readouterr().out.splitlines() == [
        "X=11 primes=4 zeros_p_i=[(11, 5)]",
        "J=4 b=0 h=2 u=1 lambda=1/2 clumps=3 h_words=3",
        "  primes_by_k=(1, 3) fair_by_k=(8, 8)",
        "  by_r=(3,) by_i=(3,)",
        "J=6 b=0 h=2 u=3/2 lambda=3/4 clumps=3 h_words=3",
        "  primes_by_k=(1, 3) fair_by_k=(21, 38, 5)",
        "  by_r=(3,) by_i=(3,)",
        "  longest=2 locations_p_i=[(11, 1), (13, 1), (19, 1)]",
    ]


# --- Failure controls --- #


################################################################
def test_impossible_windows() -> None:
    """Reject p=2, negative factorials, zero thresholds and missing symbols."""
    for x, width in ((2, 1), (3, 3), (3, 0)):
        with pytest.raises(ValueError, match="J < X"):
            CLUMPS["checked_words"](x, width)
    for width, h in ((1, 0), (1, 2), (2, 1)):
        with pytest.raises(ValueError, match="available symbols"):
            CLUMPS["census"]({3: "-"}, width, h)


################################################################
def test_missing_prime(monkeypatch: pytest.MonkeyPatch) -> None:
    """Omitting the lower endpoint must fail before any symbol is evaluated."""
    check = CLUMPS["checked_words"]
    monkeypatch.setitem(check.__globals__, "sieve", lambda _: [13, 17, 19])
    with pytest.raises(ArithmeticError, match="Prime lists"):
        check(11, 6)


################################################################
def test_zero_changed_to_plus(monkeypatch: pytest.MonkeyPatch) -> None:
    """A wrong zero can preserve every clump while changing the signed data."""
    check = CLUMPS["checked_words"]
    monkeypatch.setitem(check.__globals__, "wilson_word", lambda *_: "--+-++")
    with pytest.raises(ArithmeticError, match="p=11"):
        check(11, 6)


################################################################
def test_shifted_site(monkeypatch: pytest.MonkeyPatch) -> None:
    """Changing just the start must fail even when the length is correct."""
    census = CLUMPS["census"]
    monkeypatch.setitem(census.__globals__, "enumerate_sites", lambda *_: [(2, 0)])
    with pytest.raises(ArithmeticError, match="Marked runs"):
        census({11: "--+"}, 3, 2)


################################################################
def test_shared_off_by_one(monkeypatch: pytest.MonkeyPatch) -> None:
    """The h-word scan catches a truncated clump even if both parsers agree."""
    census = CLUMPS["census"]
    for name in ("parse_runs", "enumerate_sites"):
        monkeypatch.setitem(census.__globals__, name, lambda *_: [(1, 0)])
    with pytest.raises(ArithmeticError, match="Overlapping word count"):
        census({5: "---"}, 3, 2)


################################################################
def test_wrong_fair_baseline(monkeypatch: pytest.MonkeyPatch) -> None:
    """The fair comparison needs agreement on the distribution and the total."""
    main = CLUMPS["main"]
    monkeypatch.setitem(main.__globals__, "X", 3)
    monkeypatch.setitem(main.__globals__, "WINDOWS", ((2, 0),))
    monkeypatch.setitem(main.__globals__, "gap_counts", lambda *_: Counter({0: 4}))
    with pytest.raises(ArithmeticError, match="Fair word counts"):
        main()
