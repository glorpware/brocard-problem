"""Test the disjoint verification and its two mass calculations."""

# --- Imports --- #
from math import factorial
from pathlib import Path
from runpy import run_path

import pytest

# --- Configuration --- #
SCRIPT = (
    Path(__file__).resolve().parents[1] / "scripts/modular/order_margin_extension.py"
)
REGISTRY = run_path(str(SCRIPT))
ORDER = REGISTRY["ORDER"]


# --- Tests --- #


################################################################
def test_mass_exceptions() -> None:
    """Reconstruct all mass exceptions of B5.18 up to the last and one beyond."""
    misses: list[int] = []
    factors: dict[int, int] = {}
    primes = ORDER["trial_primes"](371)
    for n in range(2, 372):
        ORDER["update"](factors, n, primes)
        if n >= 4 and not REGISTRY["mass"](n, primes, factors, factorial(n)):
            misses.append(n)
    assert misses == [6, 10, 11, 26, 48, 49, 50, 54, 78, 79, 112, 370]


################################################################
def test_corrupt_power() -> None:
    """A changed power must fail even when the inequality has the same sign."""
    with pytest.raises(ArithmeticError, match="mass disagreement"):
        REGISTRY["mass"](4, (2, 3), {2: 3, 3: 3}, 24)


################################################################
def test_empty_kernel_controls(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Retain the known solutions, their genuine words and the mass exception."""
    entry = REGISTRY["main"]
    monkeypatch.setitem(entry.__globals__, "FIRST", 4)
    monkeypatch.setitem(entry.__globals__, "LAST", 7)
    entry()
    output = capsys.readouterr().out
    assert "mass exceptions [6]" in output
    for n, word in ((4, 3), (5, 6), (7, 14)):
        assert f"surviving words {n} [{word}]" in output


################################################################
def test_disjoint_extrema() -> None:
    """Check that the old stopping rules actually fail and keep the new ties."""
    margin = REGISTRY["MARGIN"]
    primes = ORDER["sieve"](14248)
    rows = ORDER["square_rows"](primes)
    controls = {
        8346: (7, 61, 593, 7, 21),
        8606: (3, 81, 113, 3, 25),
        11498: (15, 121, 503, 12, 50),
        12957: (7, 124, 719, 16, 54),
        14248: (1, 133, 863, 15, 61),
    }
    for n, expected in controls.items():
        local = tuple(p for p in primes if p <= n)
        record = margin["by_parity"](n, local, rows)
        result = margin["compare"](n, record, record)
        assert (
            result.count,
            result.checks,
            result.first,
            result.place,
            result.distance,
        ) == expected
