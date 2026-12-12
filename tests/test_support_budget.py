"""Check the support tables, the error bounds and indecisive comparisons."""

# --- Imports --- #
import runpy
import sys
from fractions import Fraction
from itertools import product
from math import factorial, lcm, prod
from pathlib import Path
from unittest.mock import patch

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "arithmetic"))
try:
    import support_budget as budget
finally:
    sys.path.pop(0)

# --- Configuration --- #
SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
EXPECTED = (
    (10_000, 1, (25, 44, 39, 69)),
    (10_000, 2, (5, 7, 7, 11)),
    (100_000, 1, (66, 117, 104, 187)),
    (100_000, 2, (8, 12, 11, 19)),
    (1_000_000, 1, (175, 317, 279, 510)),
    (1_000_000, 2, (12, 20, 18, 31)),
    (1_000_000_000, 1, (3630, 6772, 5948, 11133)),
    (1_000_000_000, 2, (50, 89, 78, 141)),
)

# --- Arithmetic checks --- #


################################################################
def test_error_bounds() -> None:
    """Check the series tail at its worst argument and the two bounds for e."""
    j = 2 * budget.SERIES_TERMS + 1
    tail = Fraction(2 * budget.SERIES_SCALE, j * 3**j) / (1 - Fraction(1, 9))
    assert tail < budget.TAIL_UNITS
    partial = sum(Fraction(1, factorial(i)) for i in range(13))
    upper = partial + Fraction(14, 13 * factorial(13))
    assert Fraction(19, 7) < Fraction(budget.E_LOWER, budget.E_DENOMINATOR) < partial
    assert upper < Fraction(budget.E_UPPER, budget.E_DENOMINATOR) < Fraction(68, 25)


################################################################
def test_small_crossings_by_integer_powers() -> None:
    """Clear all fractional exponents and use coarser bounds on e at n = 64."""
    n = 64
    costs = budget.sieve_costs(SMALL_PRIMES[-1])
    logs = budget.trial_logs(SMALL_PRIMES[-1])
    assert tuple(costs) == tuple(logs) == SMALL_PRIMES
    for power, omitted in product((1, 2), budget.OMISSIONS):
        result = budget.series_crossing(costs, n, power, omitted)
        assert result == budget.binary_crossing(logs, n, power, omitted)
        allowed = [p for p in SMALL_PRIMES if p not in omitted]
        prefix = allowed[: result.count]
        assert [result.previous, result.prime] == prefix[-2:]
        divisor = lcm(*(p - 1 for p in prefix))
        terms = [p ** (2 * power * divisor // (p - 1)) for p in prefix]
        assert 68**divisor * prod(terms[:-1]) < (25 * n) ** divisor
        assert 19**divisor * prod(terms) > (7 * n) ** divisor


################################################################
def test_full_table(capsys: pytest.CaptureFixture[str]) -> None:
    """Recompute all rows, including the two primes at the largest crossing."""
    runpy.run_path(budget.__file__, run_name="__main__")
    lines = capsys.readouterr().out.splitlines()[1:]
    expected = []
    for n, power, counts in EXPECTED:
        for label, count in zip(("-", "2", "3", "2,3"), counts, strict=True):
            expected.append(f"{n} {power} {label} {count}")
    assert [line.rsplit(" ", 2)[0] for line in lines] == expected
    assert "1000000000 1 2,3 11133 117989 117991" in lines


# --- Failure controls --- #


################################################################
def test_short_prime_lists() -> None:
    """Require the first crossing prime itself even when the previous one is known."""
    costs = budget.sieve_costs(89)
    logs = budget.trial_logs(89)
    with pytest.raises(ArithmeticError, match="Insufficient sieve"):
        budget.series_crossing(costs, 10_000, 1, ())
    with pytest.raises(ArithmeticError, match="Insufficient trial"):
        budget.binary_crossing(logs, 10_000, 1, ())


################################################################
def test_uncertain_rounding() -> None:
    """Force an ambiguous bit and overlap with zero in both prefix comparisons."""
    with (
        patch.object(budget, "GUARD_BITS", 0),
        pytest.raises(ArithmeticError, match="binary digit"),
    ):
        budget.binary_log_floor(3)
    wide = 2 * budget.SERIES_SCALE
    with pytest.raises(ArithmeticError, match="series crossing"):
        budget.series_crossing({2: (0, wide), 3: (wide, wide)}, 4, 1, ())
    price = budget.binary_log_floor(4 * budget.E_DENOMINATOR)
    price -= budget.binary_log_floor(budget.E_UPPER)
    with pytest.raises(ArithmeticError, match="binary crossing"):
        budget.binary_crossing({2: price}, 4, 1, ())


################################################################
def test_disagreement(capsys: pytest.CaptureFixture[str]) -> None:
    """Either a missing prime or a changed boundary must prevent table output."""
    with (
        patch.object(budget, "PRIME_LIMIT", 97),
        patch.object(budget, "trial_logs", return_value={}),
        pytest.raises(ArithmeticError, match="Prime lists"),
    ):
        budget.main()
    wrong = budget.Crossing(25, 89, 101)
    with (
        patch.object(budget, "PRIME_LIMIT", 97),
        patch.object(budget, "binary_crossing", return_value=wrong),
        pytest.raises(ArithmeticError, match="Disagreement"),
    ):
        budget.main()
    assert not capsys.readouterr().out
