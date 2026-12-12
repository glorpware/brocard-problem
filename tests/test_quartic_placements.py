"""Exercise quartic lifting, prescribed primes and false ordered placements."""

# --- Imports --- #
from math import factorial, gcd
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

import pytest

# --- Configuration --- #
DRIVER = run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/modular/quartic_placements.py")
)
RANKS = DRIVER["ranks"]
TINY = RANKS.sieve(22)
ROOTS = {p: {i**2 % p: i for i in range(1, p // 2 + 1)} for p in TINY[1:]}


# --- Conic witnesses --- #


################################################################
def test_more_than_an_odd_lift() -> None:
    """The two independent paths must both reject B=42 at n=22."""
    first = DRIVER["real"]
    second = DRIVER["imaginary"]
    rows = DRIVER["conics"].classification(176358, TINY, 0, ROOTS)
    result: tuple[frozenset[tuple[int, int]], ...] = (
        frozenset({(1, 1), (1, 11)}),
        frozenset(),
    )
    assert first(TINY, rows, 42, (1,), ROOTS) == result
    assert second(TINY, 176358, 42, (1,)) == result
    # In particular the archived odd-prime result alone cannot suffice.
    assert 43**2 + 4199 == 42 * 12**2
    with patch.dict(first.__globals__, adapted=lambda *_: (43, 1, 12)):
        assert first(TINY, rows, 42, (1,), ROOTS) == result
    with patch.dict(second.__globals__, primitive=lambda *_: (1, 1, 10)):
        assert second(TINY, 176358, 42, (1,)) == result


################################################################
def test_search_failure_is_not_an_exclusion() -> None:
    """Exhausting even one certificate search must stop the run."""
    test = DRIVER["adapted"]
    with (
        patch.dict(test.__globals__, SEARCH=0),
        pytest.raises(ArithmeticError, match="no adapted"),
    ):
        test(TINY, 176358, 42, 1, ROOTS)
    with pytest.raises(ArithmeticError, match="no shallow"):
        DRIVER["local_two"](176358, 42, (43, 1, 12), 0)
    with pytest.raises(ArithmeticError, match="no rational unit"):
        DRIVER["local_odd"](176358, 42, (0, 0, 0), 11)


################################################################
def test_zero_is_not_a_squareclass() -> None:
    """Both local checks must reject a zero representative before stripping powers."""
    with pytest.raises(ValueError, match="zero"):
        DRIVER["dyadic_class"](0)
    with pytest.raises(ValueError, match="zero"):
        DRIVER["split_two"](35, 0)


################################################################
def test_two_squareclasses() -> None:
    """Squareclasses 1 and -D merge over the local quadratic algebra."""
    for d in (2, 3, 5, 6, 7, 10, 11, 13, 14, 15):
        for v in range(-100, 101):
            if v:
                cls = DRIVER["dyadic_class"]
                assert DRIVER["split_two"](d, v) == (cls(v) in (cls(1), cls(-d)))


# --- Cross-checks --- #


################################################################
def test_small_false_ordered_placement() -> None:
    """At 48 all local fourth powers pass, including the even block."""
    b = 2**44 * 3**22 * 5**10 * 19**2
    a = factorial(48) // (4 * b)
    assert a * b * 4 == factorial(48)
    assert gcd(a, b) == 1
    assert b > a
    assert (b - a) % 16 == 1
    for p in RANKS.trial_primes(48)[1:]:
        assert (b - a) % p in {pow(j, 4, p) for j in range(1, p)}
    result = DRIVER["collect"](48)[-1]
    assert result.core == 35830670759
    assert result.free == 1
    assert result.words == (
        (1, frozenset({(1, 285), (0, 285), (0, 1), (1, 1)}), frozenset({(0, 1)})),
    )


################################################################
def test_all_patterns(capsys: pytest.CaptureFixture[str]) -> None:
    """Protect the disappearing patterns, the non-identity lift and serialization."""
    rows = DRIVER["collect"](736)
    assert rows[40 - 8].words[1] == (4756609, frozenset({(0, 1)}), frozenset({(0, 1)}))
    assert [
        (r.n, b) for r in rows for b, u, v in r.words if b != 1 and u and not v
    ] == [(22, 42), (62, 20627500201), (94, 25746263530)]
    assert rows[123 - 8].words[-1][-1] == frozenset({(0, 319)})
    DRIVER["report"](rows)
    summary = capsys.readouterr().out
    assert "nontrivial Q, odd, refined 20 11 8" in summary
    assert "49fbf3f48ce00865a6dbdd89593dcdf695c7e5e2b5740e9e5edf54cd80592be3" in summary


################################################################
def test_perturbation_detected() -> None:
    """Inject a missing lift, including under the identity word."""
    test = DRIVER["check_index"]
    with (
        patch.dict(test.__globals__, imaginary=lambda *_: (frozenset(), frozenset())),
        pytest.raises(ArithmeticError, match="different lift"),
    ):
        DRIVER["collect"](8)


################################################################
def test_opposite_local_orientations() -> None:
    """The input lattices must use opposite roots at each ramified odd prime."""
    module = DRIVER["points"]
    with patch.object(module, "impose", wraps=module.impose) as logged:
        DRIVER["adapted"](TINY, 176358, 42, 1, ROOTS)
        first = {
            p: row[2] % p
            for call in logged.call_args_list
            for _, row, p in [call.args]
            if p != 2
        }
        logged.reset_mock()
        DRIVER["primitive"](176358, 42, TINY)
        second = {
            p: row[2] % p
            for call in logged.call_args_list
            for _, row, p in [call.args]
            if p != 2
        }
    assert sorted(first) == [3, 7, 13, 17, 19]
    assert first == {p: -v % p for p, v in second.items()}
