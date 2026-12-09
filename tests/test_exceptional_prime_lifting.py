"""Independent arithmetic checks of complete exceptional-prime lifting."""

import runpy
from collections import Counter
from math import factorial
from pathlib import Path
from typing import Any


def load_script() -> dict[str, Any]:
    """Load the standalone experiment from the repository root."""
    path = (
        Path(__file__).resolve().parents[1]
        / "scripts/arithmetic/exceptional_prime_lifting.py"
    )
    return runpy.run_path(str(path))


script = load_script()


def test_finite_images_and_fiber_counts() -> None:
    """Directly enumerate the quartic and twice-square fibers at several depths."""
    for p in (3, 5, 7):
        for h in range(1, 4):
            modulus = p**h
            quartic = Counter(
                (2 * (p + 1) * z * z + p * p * z**4) % modulus for z in range(modulus)
            )
            twice_squares = Counter(2 * z * z % modulus for z in range(modulus))
            assert quartic == twice_squares
            for a in range(modulus):
                if a:
                    allowed, _, _ = script["local_squareclass"](a, p)
                    assert allowed == (a in quartic)


def test_singular_obstruction_depths() -> None:
    """Odd valuations and nonsquare units fail at their first nonzero digit."""
    p = 5
    # These are general local targets A, not values extracted from factorials.
    cases = ((4, 1), (2 * p, 2), (4 * p * p, 3))
    for a, first_failure in cases:
        for h in range(1, first_failure + 1):
            modulus = p**h
            image = {
                (2 * (p + 1) * z * z + p * p * z**4) % modulus for z in range(modulus)
            }
            assert (a % modulus not in image) == (h == first_failure)
        allowed, valuation, _ = script["local_squareclass"](a, p)
        assert not allowed
        assert valuation + 1 == first_failure
        # The original factorial quartic has the additional factor p^2.
        assert valuation + 3 == first_failure + 2
    assert script["local_squareclass"](0, p) == (True, None, None)
    assert script["local_squareclass"](2 * p * p, p)[0]


def test_unrestricted_original_quartic() -> None:
    """Enumerate all w and check both ramified and nonsingular residue classes."""
    for p in (3, 5, 7, 11, 13, 17, 19):
        square_units = {z * z % p for z in range(1, p)}
        for r in range(1, 4):
            modulus = p**r
            image = {(w * w + p + 1) ** 2 % modulus - 1 for w in range(modulus)}
            image = {value % modulus for value in image}
            for target in range(0, modulus, p):
                if p % 8 in (1, 3):
                    # Here w^2=-2 mod p supplies a simple root for every lift.
                    assert target in image
                    continue
                difference = (target - p * (p + 2)) % modulus
                if difference == 0:
                    expected = True
                else:
                    valuation = 0
                    while difference % p == 0:
                        difference //= p
                        valuation += 1
                    expected = (
                        valuation % 2 == 0
                        and difference * pow(2, -1, p) % p in square_units
                    )
                assert (target in image) == expected


def test_factorial_digits_against_exact_integers() -> None:
    """Check every small candidate against exact factorial division at three depths."""
    primes = script["primes_sieve"](300)
    for n, p in script["wilson_forward"](32, 300, primes):
        value = factorial(n)
        for precision in (1, 2, 3):
            assert script["pfree_unit"](n, p, precision) == value // p % p**precision
        exact_a = (value // p - 2) // p - 1
        expected = script["local_squareclass"](exact_a, p)
        unit = value // p % (p * p)
        assert script["adaptive_squareclass"](n, p, unit) == expected
        assert script["exact_squareclass"](n, p) == expected


def test_independent_candidate_scans_and_witnesses() -> None:
    """Compare full scans and directly enumerate the least prime's square sets."""
    assert script["primes_sieve"](1002) == script["primes_trial"](1002)
    first = script["rows_a"](32, 1000)
    assert first == script["rows_b"](32, 1000)
    primes = script["primes_sieve"](1000)
    square_sets = {q: {z * z % q for z in range(q)} for q in primes}
    for row in first:
        witnesses = [
            q
            for q in primes
            if q <= row.n
            and -row.p % q not in square_sets[q]
            and (-row.p - 2) % q not in square_sets[q]
        ]
        assert row.least_shift_witness == (witnesses[0] if witnesses else None)


def test_new_digit_rejects_a_prior_wilson_candidate() -> None:
    """The third-digit obstruction is distinct from the earlier Wilson congruence."""
    n, p = 33, 23
    assert factorial(n - p) % p == p - 2
    unit = factorial(n) // p % (p * p)
    assert unit == 416
    assert script["adaptive_squareclass"](n, p, unit) == (False, 0, 20)
    assert 20 not in {z * z % p for z in range(p)}


def test_actual_singular_factorial_pair() -> None:
    """A factorial pair passes the third digit but has an odd next valuation."""
    n, p = 42565, 31357
    unit = script["pfree_unit"](n, p, 2)
    assert unit == p + 2
    # A=0 mod p permits the third digit. Its next digit is nonzero, and an
    # odd valuation rules out all z at original factorial precision p^4.
    assert ((unit - 2) // p - 1) % p == 0
    expected = (False, 1, 21896)
    assert script["adaptive_squareclass"](n, p, unit) == expected
    assert script["exact_squareclass"](n, p) == expected
    difference = factorial(n) - p * (p + 2)
    assert difference % p**3 == 0
    assert difference // p**3 % p == 12435
