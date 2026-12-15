"""Exercise the conditional height replay independently of the Lean build."""

# --- Imports --- #
import runpy
import subprocess
import sys
from fractions import Fraction
from math import factorial, isqrt, prod
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/geometry/conditional_height.py"
CHECK = runpy.run_path(str(SCRIPT))
LIMIT = 100_000


# --- Tests --- #
################################################################
def test_optimized_replay() -> None:
    """Check the published command without relying on Python assertions."""
    result = subprocess.run(
        [sys.executable, "-I", "-O", str(SCRIPT)],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    assert "Range 0 through 100000 inclusive" in result.stdout
    assert "Gap coefficient 109/4320" in result.stdout
    assert result.stdout.count("[4, 5, 7]") == 2


################################################################
def test_last_moduli_matter() -> None:
    """Dropping the final modulus leaves a different false positive in each run."""
    tables = CHECK["MODULI"]
    powers = CHECK["power_primes"]()
    assert len(tables) == 17
    assert all(p % 4 == 3 for p in tables)
    assert len(powers) == 18
    assert all(p % 4 == 1 for p in powers)
    assert CHECK["by_tables"](LIMIT, tables[:-1])[0] == [4, 5, 7, 53194]
    assert CHECK["by_powers"](LIMIT, powers[:-1]) == [4, 5, 7, 83656]


################################################################
def test_small_indices_and_zero_residue() -> None:
    """Compare against literal factorials and all squares, including residue zero."""
    moduli = (5, 13, 17)
    possible = []
    for n in range(24):
        target = factorial(n) + 1
        if all(any((x * x - target) % p == 0 for x in range(p)) for p in moduli):
            possible.append(n)
    assert 4 in possible
    assert CHECK["by_tables"](23, moduli)[0] == possible
    assert CHECK["by_powers"](23, list(moduli)) == possible
    assert CHECK["by_tables"](0, (3,))[0] == []
    assert CHECK["by_powers"](0, [3]) == []


################################################################
def test_log_enclosures() -> None:
    """Compare with ten terms of the odd-power series and a geometric tail."""
    for divisor in (3, 5, 9):
        lower, upper = CHECK["log_interval"](divisor)
        partial = sum(Fraction(2, k * divisor**k) for k in range(1, 20, 2))
        tail = Fraction(2, 21 * divisor**19 * (divisor**2 - 1))
        assert lower < partial < partial + tail < upper
    with pytest.raises(ValueError, match="series"):
        CHECK["log_interval"](1)


################################################################
def test_factorial_weights() -> None:
    """Recover the coefficients of Q by trial division on exact factorials."""
    for n in (29, 30, 31, 179, 180, 181, 720):
        numerator = factorial(n) * factorial(n // 30)
        denominator = factorial(n // 2) * factorial(n // 3) * factorial(n // 5)
        ratio, remainder = divmod(numerator, denominator)
        assert remainder == 0
        reconstructed = 1
        for p in range(2, n + 1):
            if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
                continue
            power = p
            while power <= n:
                reconstructed *= p ** CHECK["weight"](n // power)
                power *= p
        assert reconstructed == ratio


################################################################
def test_gap_at_cutoff() -> None:
    """Check the endpoint directly with the factorial and powers of two."""
    # Sieve independently of the proof's Q weights and of the finite replays.
    prime = bytearray([1]) * (LIMIT + 1)
    for p in range(2, isqrt(LIMIT) + 1):
        if prime[p]:
            for j in range(p * p, LIMIT + 1, p):
                prime[j] = 0
    radical = prod(p for p in range(2, LIMIT + 1) if prime[p])
    simple = prod(p for p in range(LIMIT // 2 + 1, LIMIT + 1) if prime[p])
    threshold = 72 + Fraction(109, 4320) * LIMIT
    # With log 2 > 69/100, a shift gives a strict lower bound on the log gap.
    shift = 1 + threshold // Fraction(69, 100)
    assert shift * Fraction(69, 100) > threshold
    assert factorial(LIMIT) // 4 > (radical**7 * simple**4) << shift


################################################################
def test_flag_roots() -> None:
    """Check ω³ = ±1 and distinctness in the quadratic ring used by the flags."""
    flags = CHECK["FLAGS"]
    roots = [row[0] for row in flags]
    assert len(set(roots)) == len(roots) == 6
    for index, (u, v) in enumerate(roots):
        # Expand (u + vζ)³ with ζ³ = 1 and ζ² = -1 - ζ.
        real = u**3 + v**3 - 3 * u * v**2
        coefficient = 3 * u * v * (u - v)
        assert (real, coefficient) == ((1 if index < 3 else -1), 0)
    CHECK["check_flags"]()
