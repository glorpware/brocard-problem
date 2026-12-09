"""Independent arithmetic checks of companion units and explicit shift witnesses."""

import runpy
from math import factorial, gcd
from pathlib import Path
from typing import Any


def load_script(name: str) -> dict[str, Any]:
    """Load a standalone arithmetic experiment without its command-line entry."""
    return runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts/arithmetic" / name)
    )


old = load_script("exceptional_prime_lifting.py")
new = load_script("exceptional_prime_coupling.py")


def test_complete_companion_test_against_original_quartic() -> None:
    """Enumerate actual factorial quartics at the decisive companion modulus."""
    primes = old["primes_sieve"](250)
    for p in primes:
        n = p + 2
        if p % 8 not in (5, 7) or n < 32:
            continue
        value = factorial(n)
        for q, exponent in new["factor_trial"](p + 2, primes):
            if q % 8 not in (3, 5):
                continue
            assert value % q ** (exponent + 1) == 0
            unit = -((p + 2) // q**exponent) % q
            expected = exponent % 2 == 0 and unit in {z * z % q for z in range(q)}
            modulus = q ** (exponent + 1)
            soluble = any(
                ((w * w + p + 1) ** 2 - value - 1) % modulus == 0
                for w in range(modulus)
            )
            assert soluble == expected
            # The zero root solves every preceding power, since v_q(V)>r.
            assert ((p + 1) ** 2 - value - 1) % q**exponent == 0


def test_even_companion_valuation_does_not_suffice() -> None:
    """The real Wilson pair (66,61) first fails its companion test modulo 27."""
    n, p, q = 66, 61, 3
    row = next(row for row in old["rows_a"](32, 70) if (row.n, row.p) == (n, p))
    assert row.norm_pass
    assert row.full_lift_pass
    value = factorial(n)
    assert any(((w * w + p + 1) ** 2 - value - 1) % 9 == 0 for w in range(9))
    assert all(((w * w + p + 1) ** 2 - value - 1) % 27 for w in range(27))
    assert new["rows_a"]([row])[0].companion_obstructions == ((q, 2, 2),)


def test_both_new_implementations_and_filter_independence() -> None:
    """Compare complete small tables and all four original filter outcomes."""
    rows = old["rows_a"](32, 500)
    assert rows == old["rows_b"](32, 500)
    assert new["rows_a"](rows) == new["rows_b"](rows)
    outcomes = {(row.norm_pass, row.full_lift_pass) for row in rows}
    assert outcomes == {(False, False), (False, True), (True, False), (True, True)}
    survivors = [row for row in new["rows_a"](rows) if row.companion_pass]
    assert any(row.exceptional_pass for row in survivors)
    assert any(not row.exceptional_pass for row in survivors)


def test_auxiliary_factor_certificates() -> None:
    """Check the Jacobi certificate and direct characters for coprime norm values."""
    primes = old["primes_sieve"](500)
    for p in primes:
        if p % 8 not in (5, 7):
            continue
        for r in range(1, min(p, 8)):
            modulus = (2 * r + 1) * p - 2 * r * r
            if modulus <= 0 or gcd(r + 1, p + 2) != 1:
                continue
            assert gcd(p * (p + 2), modulus) == 1
            assert ((p - 2 * r) ** 2 - p * (p + 2)) % modulus == 0
            assert old["jacobi"](-p, modulus) == -1
            factors = new["factor_trial"](modulus, primes)
            witnesses = [
                q
                for q, exponent in factors
                if exponent % 2 and old["euler"](-p, q) == -1
            ]
            assert witnesses
            for q in witnesses:
                squares = {w * w % q for w in range(q)}
                assert -p % q not in squares
                assert (-p - 2) % q not in squares


def test_prime_only_scan_is_not_a_wilson_scan() -> None:
    """The prime-only scan includes exceptions absent from the factorial range."""
    report = new["prime_witness_scan"](1000, 100)
    assert report["least_witness_greater_than_p"] == [[5, 13], [7, 19], [13, 37]]
    primes = old["primes_sieve"](1000)
    for p, q in ((36767, 137), (83221, 109), (115781, 149)):
        assert new["factor_trial"](p, primes) == [(p, 1)]
        assert old["least_shift_witness"](p, primes, old["euler"]) == q


def test_square_companion_family_certificates() -> None:
    """Independently enumerate each displayed witness's two square-residue sets."""
    primes = old["primes_sieve"](1000)
    for t in range(2, 400):
        if t % 3 == 0:
            continue
        modulus = 2 * t - 3 if t % 2 else 2 * t + 3
        q = min(q for q, _ in new["factor_trial"](modulus, primes) if q % 4 == 3)
        squares = {w * w % q for w in range(q)}
        assert (2 - t * t) % q not in squares
        assert -t * t % q not in squares
        assert q <= modulus <= 2 * t + 3
    report = new["square_companion_certificates"](10000, 300)
    assert report["certificate_count_for_3_not_dividing_t"] == 6666
    assert report["valuation_cases_with_3_dividing_t"] == 30100


def test_actual_factorial_counterexample_to_the_fixed_prime_cutoff() -> None:
    """Cross-check a real factorial pair by exact integers and explicit square sets."""
    report = new["targeted_cutoff_counterexample"]()
    assert (report["n"], report["p"]) == (119191, 115781)
    assert report["displacement_mod_p"] == 1348
    assert report["normalized_unit_mod_p"] == 674
    assert report["least_A10_1_witness"] == 149
    assert report["complete_companion_pass"]
    assert len(report["odd_small_prime_simple_root_certificates"]) == 27
    assert report["dyadic_square_target_mod_8"] == 1


def test_six_prime_pattern_is_not_sufficient() -> None:
    """The actual Wilson pair (274,167) passes all five forms but fails at q=23."""
    row = next(row for row in old["rows_a"](32, 300) if (row.n, row.p) == (274, 167))
    first = new["rows_a"]([row])[0]
    second = new["rows_b"]([row])[0]
    assert first == second
    assert first.companion_pass
    assert first.exceptional_pass
    assert first.auxiliary_values == (499, 827, 1151, 1471, 1787)
    assert first.auxiliary_prime == (True,) * 5
    primes = old["primes_trial"](2000)
    assert new["factor_trial"](167, primes) == [(167, 1)]
    for value in first.auxiliary_values:
        assert new["factor_trial"](value, primes) == [(value, 1)]
    assert first.least_shift_witness == 23
    squares = {w * w % 23 for w in range(23)}
    assert -167 % 23 not in squares
    assert -169 % 23 not in squares


def companion_criterion_holds(p: int, q: int, primes: list[int]) -> bool:
    """Evaluate criterion C of A10.33 at a prime q dividing p+2, by square sets."""
    exponent = dict(new["factor_trial"](p + 2, primes))[q]
    unit = -((p + 2) // q**exponent) % q
    return exponent % 2 == 0 and unit in {w * w % q for w in range(1, q)}


def test_even_norm_family_lemma() -> None:
    """Check the Jacobi identity of A10.39 and the two outcomes at each bad prime."""
    primes = old["primes_sieve"](1000)
    for p in primes:
        if p == 2 or p >= 400:
            continue
        # Admissible j are 0..(p-3)/2, so that x = p-1-2j is positive and even.
        for j in range(min(8, (p - 1) // 2)):
            x = p - 1 - 2 * j
            modulus = 4 * (j + 1) * p - (2 * j + 1) ** 2
            assert modulus == p * (p + 2) - x * x
            assert modulus > 0
            assert modulus % 4 == 3
            assert old["jacobi"](-p, modulus) == -1
            bad_primes = [
                q
                for q, exponent in new["factor_trial"](modulus, primes)
                if exponent % 2 and old["euler"](-p, q) == -1
            ]
            assert bad_primes
            for q in bad_primes:
                if (p + 2) % q == 0:
                    assert not companion_criterion_holds(p, q, primes)
                    continue
                squares = {w * w % q for w in range(q)}
                assert -p % q not in squares
                assert (-p - 2) % q not in squares
    # The final pairs of A10.36: p=167 and p=6101 fail at 4p-1, p=62927 passes.
    assert new["factor_trial"](4 * 167 - 1, primes) == [(23, 1), (29, 1)]
    assert new["factor_trial"](4 * 6101 - 1, primes) == [(23, 1), (1061, 1)]
    for value in (4 * 62927 - 1, 8 * 62927 - 9, 8 * 167 - 9, 8 * 6101 - 9):
        assert new["factor_trial"](value, primes) == [(value, 1)]
