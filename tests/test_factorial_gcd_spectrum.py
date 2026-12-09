"""Boundary and independently enumerated checks of factorial gcd counts."""

import runpy
from pathlib import Path

script = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/side/factorial_gcd_spectrum.py")
)


def test_two_adic_gap_and_exceptional_layer() -> None:
    """At 6!, gcd 2 is impossible but gcd 4 reappears in the odd quotient."""
    expected = {1: 4, 3: 2, 4: 2, 12: 1}
    assert script["spectrum_by_squares"](6) == expected
    assert script["spectrum_by_factor_pairs"](6) == expected
    assert script["spectrum_by_valuation_dp"](6) == expected
    assert script["spectrum_by_quotient_formula"](6) == expected


def test_quotient_rejects_excess_prime_powers() -> None:
    """Nonintegral quotients and residual 2-valuations 1 or 2 give no pairs."""
    exponents = script["factorial_exponents"](8)
    count = script["quotient_count_exponent"]
    assert count(exponents, {2: 3}) == -1
    assert count(exponents, {3: 2}) == -1
    assert count(exponents, {11: 1}) == -1
    assert count(exponents, {2: 2}) == 3
    assert count(exponents, {3: 1}) == 2


def test_direct_square_checks_agree() -> None:
    """Direct square tests do not use divisors or any prime-valuation rule."""
    for n in range(4, 9):
        direct = script["spectrum_by_squares"](n)
        assert script["spectrum_by_factor_pairs"](n) == direct
        assert script["spectrum_by_valuation_dp"](n) == direct


def test_small_gcd_boundary_and_quadratic_formula() -> None:
    """All eight exceptional initial indices and the quadratic domain recur."""
    report = script["verify_small_gcds"](30)
    assert [row["n"] for row in report["table_failures_below_12"]] == list(range(4, 12))
    quadratic = script["verify_quadratic_gcds"](100)
    assert quadratic["checked_pairs"] == sum(n * n // 25 for n in range(12, 101))


def test_quadratic_bound_has_real_obstructions_beyond_it() -> None:
    """At n=53, g=11² loses a prime block although 11 is below n/3."""
    exponents = script["factorial_exponents"](53)
    assert exponents[11] == 4
    assert 11 * 11 > 53 * 53 // 25
    assert 3 * 11 < 53
    assert script["quotient_count_exponent"](exponents, {11: 2}) == len(exponents) - 2
