"""Independent-verifier controls, interval boundaries, and tamper rejection."""

import copy
import runpy
from math import isqrt, prod
from pathlib import Path
from typing import Any

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "scripts/variants/verify_multistep_even_products.py"
)
VERIFY = runpy.run_path(str(SCRIPT))


def six_record() -> dict[str, Any]:
    """Return a small fixed certificate with the genuine square at start two."""
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    return {
        "length": 6,
        "denominator": 16,
        "numerator": [75, 230, 120, 16],
        "deficit": [5369, 3780, 756],
        "coefficient_bound": 24,
        "gap_limit": 5,
        "cutoff": 5,
        "prefix": {"start": 1, "stop": 5, "primes": primes, "survivors": [2]},
        "gaps": {"start": 1, "stop": 5, "primes": primes, "survivors": []},
        "solutions": [{"start": 2, "root": 71}],
        "gap_root_checks": [],
    }


@pytest.mark.parametrize("block_size", [1, 3, 7, 64])
def test_verifier_retains_known_six_solution(block_size: int) -> None:
    """A genuine solution survives every independent step and boundary choice."""
    result = VERIFY["verify_record"](six_record(), block_size)
    assert result["complete"]
    assert result["solutions"] == [{"start": 2, "root": 71}]


@pytest.mark.parametrize("field", ["numerator", "deficit"])
def test_identity_tampering_is_rejected(field: str) -> None:
    """A single changed integer cannot pass the polynomial identity check."""
    record = six_record()
    record[field][0] += 1
    with pytest.raises(ValueError, match="identity failed"):
        VERIFY["verify_record"](record, 7)


@pytest.mark.parametrize("domain", ["prefix", "gaps"])
@pytest.mark.parametrize("endpoint", ["start", "stop"])
def test_domain_endpoint_tampering_is_rejected(domain: str, endpoint: str) -> None:
    """No unexamined endpoint can be omitted from either domain."""
    record = six_record()
    record[domain][endpoint] += 1
    with pytest.raises(ValueError, match="coverage"):
        VERIFY["verify_record"](record, 7)


def test_threshold_and_strict_constant_term_bounds() -> None:
    """Both the coefficient bound and strict J < 2*z0 hypothesis are enforced."""
    record = six_record()
    record["coefficient_bound"] = 23
    with pytest.raises(ValueError, match="threshold"):
        VERIFY["verify_record"](record, 7)
    record = six_record()
    record["gap_limit"] = 150
    with pytest.raises(ValueError, match="strict constant"):
        VERIFY["verify_record"](record, 7)


def test_length_four_identity_cannot_be_certified() -> None:
    """An exact polynomial square fails the required nonzero deficit."""
    record = six_record()
    record.update(length=4, denominator=1, numerator=[1, 3, 1], deficit=[0])
    with pytest.raises(ValueError, match="positive deficit"):
        VERIFY["verify_record"](record, 7)


def test_false_solution_and_empty_survivor_claims_are_rejected() -> None:
    """The verifier recomputes results instead of trusting an asserted empty list."""
    record = six_record()
    record["solutions"] = []
    with pytest.raises(ValueError, match="solutions differ"):
        VERIFY["verify_record"](record, 7)
    record = six_record()
    record["prefix"]["survivors"] = []
    with pytest.raises(ValueError, match="survivors differ"):
        VERIFY["verify_record"](record, 7)


def test_invalid_primes_are_rejected() -> None:
    """Composite or duplicate prime entries cannot weaken the audit silently."""
    for primes in ([2, 9], [2, 2]):
        record = six_record()
        record["gaps"]["primes"] = primes
        with pytest.raises(ValueError, match="prime"):
            VERIFY["verify_record"](record, 7)


@pytest.mark.parametrize("block_size", [1, 7, 13, 64, 257])
def test_integer_masks_match_pointwise_oracle(block_size: int) -> None:
    """Periodic intersections agree at block edges and the last excluded stop."""
    tables = [(3, 0b101), (5, 0b10101), (7, 0b1011011)]
    for start, stop in ((0, 0), (0, 501), (1, 502), (17, 280)):
        expected = [
            value
            for value in range(start, stop)
            if all(mask >> (value % prime) & 1 for prime, mask in tables)
        ]
        assert VERIFY["interval_survivors"](start, stop, tables, block_size) == expected


def test_euler_tonelli_roots_match_enumeration() -> None:
    """Every residue of small primes is checked against all possible roots."""
    for prime in range(2, 200):
        if not VERIFY["prime_checked"](prime):
            continue
        squares = {value * value % prime for value in range(prime)}
        for value in range(prime):
            root = VERIFY["modular_root"](value, prime)
            assert (root is not None) == (value in squares)
            if root is not None:
                assert root * root % prime == value


def test_balanced_product_and_binary_root_match_integer_oracles() -> None:
    """Independent arithmetic handles both square and adjacent nonsquare values."""
    for length in (2, 4, 6, 8, 22):
        polynomial = VERIFY["product_polynomial"](length)
        for start in range(1, 50):
            value = prod(range(start, start + length))
            assert VERIFY["exact_product"](start, length) == value
            assert VERIFY["evaluate"](polynomial, start) == value + 1
            assert VERIFY["binary_square_root"](value + 1) == isqrt(value + 1)


def test_nonempty_gap_list_never_claims_completion() -> None:
    """Weak modular evidence is recorded as incomplete, even when reproduced."""
    record = copy.deepcopy(six_record())
    record["gaps"]["primes"] = [2]
    record["gaps"]["survivors"] = [1, 3]
    with pytest.raises(ValueError, match="additional exact exclusion"):
        VERIFY["verify_record"](record, 7)


def eight_quadratic_record() -> dict[str, Any]:
    """Supply an exact quadratic example with J*A^2=C at the first tail start."""
    primes = [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
    return {
        "length": 8,
        "degree_gap": 2,
        "denominator": 1,
        "numerator": [28, 98, 63, 14, 1],
        "deficit": [783, 448, 64],
        "coefficient_bound": 32,
        "gap_limit": 2,
        "cutoff": 4,
        "prefix": {"start": 1, "stop": 4, "primes": primes, "survivors": []},
        "gaps": {"start": 1, "stop": 2, "primes": primes, "survivors": []},
        "solutions": [],
        "gap_root_checks": [],
    }


@pytest.mark.parametrize("gap_limit", [2, 3])
def test_quadratic_cutoff_includes_equality_and_strict_cases(gap_limit: int) -> None:
    """Check the length-eight certificate when 4²J equals or exceeds 32."""
    record = eight_quadratic_record()
    record["gap_limit"] = record["gaps"]["stop"] = gap_limit
    assert VERIFY["verify_record"](record, 3)["complete"]


@pytest.mark.parametrize("cutoff", [0, 3, 5])
def test_quadratic_cutoff_must_be_minimal(cutoff: int) -> None:
    """A consistent-looking interval still needs the exact first tail start."""
    record = eight_quadratic_record()
    record["cutoff"] = record["prefix"]["stop"] = cutoff
    with pytest.raises(ValueError, match="cutoff"):
        VERIFY["verify_record"](record, 3)


@pytest.mark.parametrize("degree_gap", [-1, 0, 2, 3, True, 1.0])
def test_invalid_or_unavailable_degree_gap(degree_gap: int | float) -> None:
    """An unsupported shift or one exceeding the true degree drop is unsafe."""
    record = six_record()
    record["degree_gap"] = degree_gap
    with pytest.raises(ValueError, match="degree gap"):
        VERIFY["verify_record"](record, 3)


def test_missing_quadratic_tag_cannot_reuse_quadratic_bound() -> None:
    """Untagged records follow the original linear formula exclusively."""
    record = eight_quadratic_record()
    del record["degree_gap"]
    with pytest.raises(ValueError, match="threshold"):
        VERIFY["verify_record"](record, 3)
