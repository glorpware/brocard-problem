"""Independent integer controls and rounding-boundary checks for K4 certificates."""

import runpy
from decimal import Context, Decimal, localcontext
from fractions import Fraction
from math import factorial
from pathlib import Path

import pytest

_script = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/k4_verify.py")
)
CumulativeLog = _script["CumulativeLog"]
StirlingLog = _script["StirlingLog"]
exact_mask = _script["exact_mask"]
reconstruct = _script["reconstruct"]


def test_all_indicators_against_integer_arithmetic() -> None:
    """Check every marginal and joint bit against exact integers through 1000."""
    cumulative = CumulativeLog()
    stirling = StirlingLog()
    for n in range(1, 1001):
        assert cumulative.mask(n) == stirling.mask(n) == exact_mask(n)


@pytest.mark.parametrize(
    ("n", "base", "num", "den"), [(3, 2, 1, 3), (4, 3, 1, 8), (2, 2, 0, 1)]
)
def test_closed_endpoints(n: int, base: int, num: int, den: int) -> None:
    """Exact rational equalities are included, never decided by rounded signs."""
    cumulative = CumulativeLog()
    for index in range(1, n + 1):
        cumulative.advance(index)
    stirling = StirlingLog()
    phase = stirling.divide(stirling.factorial_log(n), stirling.base_logs[base])
    assert cumulative.event(base, num, den)
    assert stirling.event(n, base, num, den, phase)
    if (n, base) != (3, 2):  # The first endpoint also meets the exact cover test.
        assert cumulative.fallbacks
    assert stirling.fallbacks


def test_just_outside_closed_endpoints() -> None:
    """A slightly smaller rational tolerance excludes the same boundary powers."""
    cumulative = CumulativeLog()
    for n in range(1, 5):
        cumulative.advance(n)
    stirling = StirlingLog()
    phase = stirling.divide(stirling.factorial_log(4), stirling.base_logs[3])
    assert not cumulative.event(3, 124_999, 1_000_000)
    assert not stirling.event(4, 3, 124_999, 1_000_000, phase)


def test_directed_interval_operations() -> None:
    """Check signed division and subtraction against exact rational bounds."""
    method = StirlingLog(precision=12)
    for numerator in (-17, -1, 0, 1, 17):
        lo, hi = method.rational(numerator, 7)
        assert Fraction(lo) <= Fraction(numerator, 7) <= Fraction(hi)
        quotient = method.divide((lo, hi), method.rational(11, 13))
        actual = Fraction(numerator, 7) / Fraction(11, 13)
        assert Fraction(quotient[0]) <= actual <= Fraction(quotient[1])
    difference = method.subtract(method.rational(1, 3), method.rational(2, 7))
    assert Fraction(difference[0]) <= Fraction(1, 21) <= Fraction(difference[1])


def test_factorial_log_enclosures() -> None:
    """Check cumulative/Stirling bounds against direct 80-digit integer logs."""
    cumulative = CumulativeLog()
    stirling = StirlingLog()
    reference = Context(prec=80)
    selected = {1, 2, 127, 128, 129, 256, 511, 1000}
    for n in range(1, 1001):
        lo, hi = cumulative.advance(n)
        if n not in selected:
            continue
        exact_rounded = reference.ln(Decimal(factorial(n)))
        rational_log = Fraction(exact_rounded)
        assert (
            Fraction(lo, cumulative.scale)
            <= rational_log
            <= Fraction(hi, cumulative.scale)
        )
        direct_lo, direct_hi = stirling.factorial_log(n)
        assert direct_lo <= exact_rounded <= direct_hi


def test_ambient_precision_cannot_change_indicators() -> None:
    """All numerical arithmetic uses explicit contexts, including Stirling factors."""
    normal = StirlingLog().mask(1_000_000)
    with localcontext() as ambient:
        ambient.prec = 3
        assert StirlingLog().mask(1_000_000) == normal


def test_reconstruction_report_and_stream() -> None:
    """The report records all comparisons and two matching stream digests."""
    report = reconstruct(300, progress=0)
    assert report["indicator_comparisons"] == 4800
    assert report["mismatches"] == 0
    assert report["exact_integer_control_through"] == 256
    snapshot = report["snapshots"][0]
    assert snapshot["n"] == 300
    assert snapshot["cumulative_sha256"] == snapshot["stirling_sha256"]
    for count in snapshot["counts"].values():
        assert count == sorted(count)


def test_invalid_ranges_are_rejected() -> None:
    """Protect the stated finite domain and sequential-accumulation contract."""
    with pytest.raises(ValueError, match="consecutive"):
        CumulativeLog().advance(2)
    with pytest.raises(ValueError, match="finite scope"):
        reconstruct(1_000_001, progress=0)
