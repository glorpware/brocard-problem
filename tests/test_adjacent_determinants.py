"""Independent examples and deliberately broken adjacent-pair certificates."""

# --- Imports --- #
import sys
from dataclasses import replace
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "distances"))
try:
    import adjacent_determinants as check
finally:
    sys.path.pop(0)


# --- Enclosures --- #


################################################################
@pytest.mark.parametrize("x", [Q(1), Q(3, 2), Q(2), Q(10**9), Q(13**5, 37)])
def test_logarithms(x: Q) -> None:
    """Compare both log series at reduction boundaries and interior points."""
    first, second = check.odd_log(x), check.positive_log(x)
    assert max(first[0], second[0]) <= min(first[1], second[1])
    for low, high in (first, second):
        assert high - low < Q(1, 10**12)
        if x == 1:
            assert low == high == 0
        if x == 2:
            assert Q(".6931471805599") < low <= high < Q(".6931471805600")


################################################################
@pytest.mark.parametrize("x", [Q(0), Q(1, 8), Q(16), Q(10**9 + 1, 10**9)])
def test_radicals(x: Q) -> None:
    """Check root bounds directly by squaring, including a subunit radicand."""
    for root in check.scaled_root, check.bisect_root:
        low, high = root(x)
        assert 0 <= low <= high
        assert low**2 <= x <= high**2
        assert high - low <= Q(1, 10**18)


################################################################
def test_restricted_domains() -> None:
    """Refuse invalid inputs instead of using a divergent series or invalid root."""
    for log in check.odd_log, check.positive_log:
        with pytest.raises(ArithmeticError, match="requires"):
            log(Q(1, 2))
    for root in check.scaled_root, check.bisect_root:
        with pytest.raises(ArithmeticError, match="negative"):
            root(Q(-1))
    for minimum in check.local_minimum, check.by_error_rows:
        with pytest.raises(ArithmeticError, match="rank"):
            minimum(8, 2, Q(-1, 16))


# --- Splitting and rank examples --- #


################################################################
def test_small_units_by_search() -> None:
    """Recover the small norm-one units from the first positive Pell solutions."""
    solutions = []
    for d in range(2, 8):
        if isqrt(d) ** 2 == d:
            continue
        for y in range(1, 10):
            square = 1 + d * y**2
            x = isqrt(square)
            if x**2 == square:
                solutions.append((d, x, y))
                break
    assert tuple(solutions) == check.UNIT_SOLUTIONS


################################################################
def test_sign_coverage() -> None:
    """Check all unrestricted signs and the overlap with the prime case."""
    pairs = list(check.splitting_cases())
    assert len(pairs) == len(set(pairs)) == 3**4 + 2**4
    assert ("++++", "++++") in pairs
    assert ("++++", "+ small") in pairs
    assert ("-0++", "- small") in pairs
    assert ("0000", "00") in pairs
    assert [check.group_bound(2, s) for s in "+-0"] == [2, 6, 4]
    assert [check.group_bound(5, s) for s in "+-0"] == [4, 6, 4]


################################################################
@pytest.mark.parametrize(
    ("a", "expected"),
    [(Q(0), Q(0)), (Q(3, 16), Q(7, 64)), (Q(1, 2), Q(3, 16)), (Q(1), Q(3, 16))],
)
def test_rank_by_enumeration(a: Q, expected: Q) -> None:
    """Count ordinary degrees and error rows directly for the two-group case.

    The stationary point is attained with a whole number of equally sized
    groups and whole blocks of k indices in the positive interior example.
    """
    m, copies = 8, 4
    size = m * copies
    indices = sorted(list(range(copies)) * m, reverse=True)
    costs = []
    for r in range(size + 1):
        for i in range(r + 1):
            degrees = comb(i, 2) + comb(r - i, 2)
            loss = degrees - sum(indices[:r])
            costs.append(((size - r) * size * a + loss) / size**2)
    assert max(Q(0), min(costs)) == expected
    assert check.local_minimum(m, 2, a) == expected
    assert check.by_error_rows(m, 2, a) == expected


# --- Fault controls --- #


################################################################
def test_missed_ramification(monkeypatch: pytest.MonkeyPatch) -> None:
    """Detect an unramified count that accidentally includes the prime two."""
    case = replace(check.CASES["0-"], unramified=2)
    monkeypatch.setitem(check.CASES, "0-", case)
    with pytest.raises(ArithmeticError, match="filter count"):
        check.check_signs(check.small_primes())


################################################################
def test_insufficient_groups(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject the split budget at the inert prime seven in the second row."""
    rows = list(check.ROWS)
    rows[1] = replace(rows[1], groups=(2, 2, 4, 6))
    monkeypatch.setattr(check, "ROWS", tuple(rows))
    with pytest.raises(ArithmeticError, match="group at 7"):
        check.check_signs(check.small_primes())


################################################################
def test_undersized_moment_bound(monkeypatch: pytest.MonkeyPatch) -> None:
    """Both endpoint methods must reject an over-tightened (5)."""
    monkeypatch.setattr(check, "MOMENT", Q("1.02"))
    with pytest.raises(ArithmeticError, match="second moment"):
        check.check_geometry(check.odd_log, check.scaled_root)
    with pytest.raises(ArithmeticError, match="second moment"):
        check.check_geometry(check.positive_log, check.bisect_root)


################################################################
def test_weight_transcription(monkeypatch: pytest.MonkeyPatch) -> None:
    """Detect a one-digit change in the local weight even if (9) still holds."""
    monkeypatch.setattr(check, "LOCAL", Q(".9998"))
    with pytest.raises(ArithmeticError, match="local minimum"):
        check.left_bounds(check.ROWS[0], check.small_primes())


################################################################
def test_left_and_right_margins() -> None:
    """Overstate the last lower bound and understate the eighth upper bound."""
    primes = check.small_primes()
    last = replace(check.ROWS[8], left=Q(".7431"))
    eighth = replace(check.ROWS[7], right=Q(".8039"))
    assert max(check.left_bounds(last, primes)) < last.left
    with pytest.raises(ArithmeticError, match="left side"):
        check.check_product(last, primes)
    assert check.below_by_fourth_power(eighth, Q(1, 2))
    assert not check.below_by_fourth_power(eighth, Q(1))
    with pytest.raises(ArithmeticError, match=r"right side.*w=1$"):
        check.check_product(eighth, primes)


################################################################
def test_missing_class_factor() -> None:
    """Dropping the narrow class factor breaks both checks of the even filter."""
    primes = check.small_primes()
    case = replace(check.CASES["0-"], classes=1)
    with pytest.raises(ArithmeticError, match="regulator row 9"):
        check.check_regulator(case, primes)
    value = check.by_divisors(case, primes)
    assert 2 * value > Q(".180") * check.positive_log(Q(10**9))[1]


################################################################
def test_all_bounds(capsys: pytest.CaptureFixture[str]) -> None:
    """Replay all inequalities and check the number of cases actually covered."""
    check.main()
    assert (
        "17 primes, 9 determinant rows, 12 regulator cases OK"
        in capsys.readouterr().out
    )
