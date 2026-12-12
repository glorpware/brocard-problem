"""Direct and adverse controls for the arithmetic of the Brown pair proofs."""

# --- Imports --- #
import sys
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "distances"))
try:
    import pair_arithmetic as check
finally:
    sys.path.pop(0)


# --- Tests --- #


################################################################
@pytest.mark.parametrize("value", [Q(1), Q(2), Q(15, 8), Q(10**9), Q(check.ENDPOINT)])
def test_two_series(value: Q) -> None:
    """Check independent logarithm intervals, including both reduction endpoints."""
    a, b = check.log_a(value), check.log_b(value)
    assert max(a[0], b[0]) <= min(a[1], b[1])
    assert max(a[1] - a[0], b[1] - b[0]) < Q(1, 10**8)
    if value == 2:
        assert Q(".6931471805") < a[0] <= a[1] < Q(".6931471806")


################################################################
def test_failures() -> None:
    """Reject invalid inputs, wrong bins and rows with no complete allocation."""
    for log in check.log_a, check.log_b, check.symmetric:
        with pytest.raises(ArithmeticError):
            log(Q(1, 2))
    with pytest.raises(ArithmeticError, match="bin"):
        check.verify_table(check.EVEN_9, 53, (590, 99, -374, -18))
    with pytest.raises(ArithmeticError, match="not zero"):
        check.verify_table(check.EVEN_9, 53, (589, 0, -374, -18))
    with pytest.raises(ArithmeticError, match="missing block"):
        check.by_blocks(8, 4)
    with pytest.raises(ArithmeticError, match="bad roots"):
        check.check_pair(4, 71)
    with pytest.raises(ArithmeticError, match="nonintegral"):
        check.check_pair(5, 9)


################################################################
def test_known_pairs() -> None:
    """Recover all three pairs and check nonsquares next to the known roots."""
    roots = {n: isqrt(factorial(n) + 1) for n in range(1, 11)}
    hits = {n: x for n, x in roots.items() if x**2 == factorial(n) + 1}
    assert hits == {4: 5, 5: 11, 7: 71}
    for n, x in hits.items():
        for end, y in hits.items():
            if end > n:
                _, p, q, k, ell = check.check_pair(x, y)
                assert p * q == factorial(end) // factorial(n) == k * ell + 1
    assert check.check_pair(5, 71) == ((1, 2, 1, 3), 35, 6, 19, 11)


################################################################
def test_run(capsys: pytest.CaptureFixture[str]) -> None:
    """Independently count pairs by multiplier, including nonfactorial examples."""
    count = 0
    for x in range(5, 102, 2):
        n = x**2 - 1
        for multiplier in range(2, (2001**2 - 1) // n + 1):
            target = 1 + multiplier * n
            count += int(isqrt(target) ** 2 == target)
    assert count == 2541
    check.main()
    output = capsys.readouterr().out
    assert f"{count} pairs" in output
    assert "13 primorials and margins OK" in output
