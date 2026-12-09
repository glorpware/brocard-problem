"""Independent arithmetic and boundary checks for the larger E6 local table."""

import runpy
from math import factorial, prod
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = runpy.run_path(
    str(ROOT / "scripts/geometry/elliptic_factorial_local_extension.py")
)
REFERENCE = ROOT / "docs/computations/elliptic-factorial-denominators.json"


def test_cm_counts_match_exhaustive_quadratic_residues() -> None:
    """Check every good prime through 300 without using the CM formula."""
    for prime in SCRIPT["primes_up_to"](300):
        if prime < 5:
            continue
        roots = [0] * prime
        for y in range(prime):
            roots[y * y % prime] += 1
        count = 1 + sum(roots[(x**3 - 36 * x) % prime] for x in range(prime))
        assert SCRIPT["cm_group_order"](prime) == count


def test_jacobian_arithmetic_matches_affine_including_y() -> None:
    """Compare both finite-field coordinates, infinity, and torsion cases."""
    for prime in (5, 7, 11, 13, 17, 211):
        point_q = (
            25 * pow(4, -1, prime) % prime,
            -35 * pow(8, -1, prime) % prime,
        )
        affine = None
        for index in range(25):
            x, y, z = SCRIPT["jacobian_multiply"](index, prime)
            if z % prime == 0:
                assert affine is None
            else:
                inverse = pow(z, -1, prime)
                assert affine == (x * inverse**2 % prime, y * inverse**3 % prime)
            affine = SCRIPT["affine_add"](affine, point_q, prime)


def test_rank_algorithms_and_independent_minimality_certificate() -> None:
    """Boundary ranks and the first cross-rank witness agree by three methods."""
    for prime, expected in ((5, 2), (7, 2), (211, 53), (997, 265), (2531, 211)):
        rank, order = SCRIPT["rank_by_cm_jacobian"](prime)
        assert rank == expected == SCRIPT["rank_by_affine_bsgs"](prime)
        assert order % (4 * rank) == 0
        polynomials = SCRIPT["NormalizedDivisionPolynomials"](prime)
        assert polynomials.psi(rank) == 0
        assert all(polynomials.psi(rank // q) for q in SCRIPT["factorization"](rank))


def test_two_valuation_recurrences_include_exceptional_depth() -> None:
    """Modular Ward and normalized division values agree at increasing precision."""
    for prime in (3, 11, 211, 2531):
        for precision in (1, 2, 3):
            modulus = prime**precision
            polynomials = SCRIPT["NormalizedDivisionPolynomials"](modulus)
            for index in range(1, 40):
                expected = polynomials.psi(index) * pow(2, index * index - 1, modulus)
                assert SCRIPT["ward_modular"](index, modulus) == expected % modulus
    assert SCRIPT["initial_depth"](211, 53) == 2
    assert SCRIPT["initial_depth"](2531, 211) == 1
    assert SCRIPT["initial_depth"](2, 1) == 1
    assert SCRIPT["initial_depth"](5, 2) == SCRIPT["initial_depth"](7, 2) == 1


def test_factorization_and_legendre_against_elementary_integer_arithmetic() -> None:
    """The exponent assembly has an independent elementary small-range check."""
    for value in range(1, 150):
        factors = SCRIPT["factorization"](value)
        assert prod(p**e for p, e in factors.items()) == value
    for index in range(30):
        for prime in (2, 3, 5, 7):
            assert SCRIPT["factorial_valuation"](index, prime) == SCRIPT["valuation"](
                factorial(index), prime
            )


def test_exact_period_rejects_missing_coverage_and_ignores_irrelevant_prefix() -> None:
    """Avoid the early-break coverage defect found in the original helper."""
    records = [SCRIPT["local_record"](p) for p in (5, 2, 3)]
    assert SCRIPT["exact_period"](3, records) == 3
    with pytest.raises(ValueError, match="cover the required primes"):
        SCRIPT["exact_period"](5, records)
    with pytest.raises(ValueError, match="cover exactly all primes"):
        SCRIPT["quotient_ranges"](records, 5)


def test_quotient_regime_and_original_certificate_agree() -> None:
    """Recompute the complete small regime, including the 421/422 transition."""
    records = [SCRIPT["local_record"](p) for p in SCRIPT["primes_up_to"](1000)]
    assert SCRIPT["quotient_ranges"](records, 1000) == [
        {"n_min": 3, "n_max": 421, "quotient": 1},
        {"n_min": 422, "n_max": 1000, "quotient": 211},
    ]
    comparison = SCRIPT["compare_reference"](records, REFERENCE, 1000)
    assert comparison["local_records_compared"] == 168
    assert comparison["selected_periods_compared"] == 40


def test_report_is_deterministic_and_declares_its_scope() -> None:
    """A repeat run preserves all arithmetic evidence and explicit finite bounds."""
    first = SCRIPT["build_report"](100, REFERENCE)
    second = SCRIPT["build_report"](100, REFERENCE)
    assert first == second
    assert first["bound"] == 100
    assert first["counts"]["all_primes"] == 25
    assert first["counts"]["good_primes_two_rank_methods"] == 23
    assert first["counts"]["primes_two_modular_valuation_methods"] == 22
    assert first["quotient_3_factorial_over_radical_R_n"] == [
        {"n_min": 3, "n_max": 100, "quotient": 1}
    ]


def test_bad_inputs_cannot_enter_infinite_or_undefined_computations() -> None:
    """Explicit guards cover zero valuations, bad moduli, and invalid bounds."""
    with pytest.raises(ValueError, match="nonnegative"):
        SCRIPT["primes_up_to"](-1)
    with pytest.raises(ValueError, match="positive integer"):
        SCRIPT["factorization"](0)
    with pytest.raises(ValueError, match="nonzero value"):
        SCRIPT["valuation"](0, 3)
    with pytest.raises(ValueError, match="odd and > 1"):
        SCRIPT["NormalizedDivisionPolynomials"](4)
    with pytest.raises(ValueError, match="good prime"):
        SCRIPT["cm_group_order"](3)
    with pytest.raises(ValueError, match="positive rank"):
        SCRIPT["initial_depth"](11, 0)
