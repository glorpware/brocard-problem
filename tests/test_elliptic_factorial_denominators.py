"""Independent arithmetic checks of the factorial denominator construction."""

import runpy
from fractions import Fraction
from math import factorial
from pathlib import Path

import pytest

SCRIPT = runpy.run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "scripts/geometry/elliptic_factorial_denominators.py"
    )
)


def test_known_coordinates_and_both_square_equations() -> None:
    """Exact group arithmetic and EDS recover the published first multiple."""
    assert SCRIPT["eds_coordinates"](1) == (5, 2)
    assert SCRIPT["eds_coordinates"](2) == (1201, 140)
    assert SCRIPT["eds_coordinates"](3) == (7776485, 2639802)
    twice = SCRIPT["rational_add"](SCRIPT["Q"], SCRIPT["Q"])
    assert twice[0] == Fraction(1201**2, 140**2)
    records = [SCRIPT["local_data"](p) for p in SCRIPT["primes_up_to"](50)]
    result = SCRIPT["direct_checks"](24, records)
    assert result["valuation_comparisons"] == 24 * 15


def test_bad_primes_and_even_polynomial_zeros() -> None:
    """The primes 2,3 and the nonunit 2y primes 5,7 receive valid treatment."""
    expected = [(2, 1, 1), (3, 3, 1), (5, 2, 1), (7, 2, 1)]
    for prime, rank, initial in expected:
        record = SCRIPT["local_data"](prime)
        assert (record.rank, record.initial_valuation) == (rank, initial)
        assert record.threshold(0) == 1
        assert record.threshold(1) == rank
    assert SCRIPT["local_data"](2).threshold(7) == 64
    assert SCRIPT["local_data"](3).threshold(4) == 81


def test_exceptional_initial_valuation_is_not_assumed_one() -> None:
    """The genuine p=211 depth-two point exercises adaptive precision."""
    record = SCRIPT["local_data"](211)
    assert (record.rank, record.initial_valuation) == (53, 2)
    assert record.threshold(1) == record.threshold(2) == 53
    assert record.threshold(3) == 53 * 211
    assert record.denominator_valuation(53 * 211) == 3


def test_normalized_modular_recurrence_matches_exact_integer_eds() -> None:
    """Two recurrences agree even when their usual denominator is noninvertible."""
    for prime in (3, 5, 7, 11, 211):
        for precision in (1, 2, 3):
            modulus = prime**precision
            evaluator = SCRIPT["DivisionPolynomials"](modulus)
            for index in range(1, 31):
                scaled = evaluator.psi(index) * pow(2, index * index - 1, modulus)
                assert scaled % modulus == SCRIPT["integral_eds"](index) % modulus


def test_local_thresholds_against_exact_denominators() -> None:
    """Prime-power divisibility agrees with index divisibility in both directions."""
    for prime in SCRIPT["primes_up_to"](50):
        record = SCRIPT["local_data"](prime)
        for index in range(1, 61):
            _, denominator = SCRIPT["eds_coordinates"](index)
            for exponent in range(4):
                assert (denominator % prime**exponent == 0) == (
                    index % record.threshold(exponent) == 0
                )


def test_factorial_thresholds_are_minimal_by_direct_search() -> None:
    """The first eight factorial thresholds agree with exhaustive rational search."""
    records = [SCRIPT["local_data"](p) for p in SCRIPT["primes_up_to"](7)]
    point = None
    first: dict[int, int] = {}
    for index in range(1, 73):
        point = SCRIPT["rational_add"](point, SCRIPT["Q"])
        denominator_squared = point[0].denominator
        for n in range(8):
            if n not in first and denominator_squared % factorial(n) ** 2 == 0:
                first[n] = index
    expected = [1, 1, 1, 3, 12, 12, 72, 72]
    assert [first[n] for n in range(8)] == expected
    assert [SCRIPT["factorial_index"](n, records) for n in range(8)] == expected


def test_factorial_index_requires_complete_prime_coverage() -> None:
    """An omitted local prime cannot silently produce an invalid certificate."""
    records = [SCRIPT["local_data"](2), SCRIPT["local_data"](5)]
    with pytest.raises(ValueError, match="every prime"):
        SCRIPT["factorial_index"](5, records)
    with pytest.raises(ValueError, match="between zero and prime bound"):
        SCRIPT["build_report"](10, 11, 0)


def test_out_of_range_records_do_not_hide_relevant_primes() -> None:
    """An irrelevant leading record cannot bypass validated local factors."""
    records = [SCRIPT["local_data"](p) for p in (5, 2, 3)]
    assert SCRIPT["factorial_index"](3, records) == 3
    assert SCRIPT["factorial_index"](2, records) == 1
    with pytest.raises(ValueError, match="every prime"):
        SCRIPT["factorial_index"](5, records)


def test_local_orders_obey_full_two_torsion_bound() -> None:
    """Independent exhaustive point counts constrain every recorded order."""
    for prime in SCRIPT["primes_up_to"](100):
        if prime < 5:
            continue
        record = SCRIPT["local_data"](prime)
        assert record.reduced_group_order % (4 * record.rank) == 0
        assert record.rank <= prime // 2


def test_report_is_deterministic_and_records_verified_scope() -> None:
    """Repeated finite runs agree, with complete-sequence evidence and clear range."""
    first = SCRIPT["build_report"](30, 20, 15)
    second = SCRIPT["build_report"](30, 20, 15)
    assert first == second
    assert len(first["local_data"]) == 10
    assert first["factorial_indices"][-1] == {"n": 20, "R_n": "752467968000"}
    assert first["factorial_checks"]["range"] == [0, 20]
    assert first["direct_checks"]["valuation_comparisons"] == 150
