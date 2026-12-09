"""Independent checks of the all-start even-product exclusion certificates."""

import copy
import json
import runpy
import subprocess
import sys
from math import isqrt, prod
from pathlib import Path

import pytest

SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts/variants"
GENERATOR = runpy.run_path(str(SCRIPT_DIR / "even_product_certificates.py"))
VERIFIER = runpy.run_path(str(SCRIPT_DIR / "verify_even_products.py"))
THIRD = runpy.run_path(str(SCRIPT_DIR / "even_product_third_check.py"))
DATA_DIR = Path(__file__).resolve().parents[1] / "docs/data"
CERTIFICATES = DATA_DIR / "h3-even-product-certificates.json"
VERIFICATION = DATA_DIR / "h3-even-product-verification.json"


@pytest.mark.parametrize(
    ("length", "denominator", "cutoff"),
    [
        (2, 2, 1),
        (6, 16, 22),
        (8, 1, 4),
        (10, 256, 20277),
        (12, 2, 88),
        (14, 2048, 20606984),
        (16, 1, 1015),
        (20, 8, 56146),
        (24, 1, 464067),
        (28, 16, 50749689),
        (32, 1, 397277282),
    ],
)
def test_tail_certificates(length: int, denominator: int, cutoff: int) -> None:
    """Independent polynomial reconstruction verifies both signs and large tails."""
    record = GENERATOR["certificate"](length)
    assert (record["denominator"], record["cutoff"]) == (denominator, cutoff)
    VERIFIER["verify_tail"](record)
    for start in (cutoff, cutoff + 1, cutoff * 10):
        z = sum(c * start**i for i, c in enumerate(record["numerator"]))
        value = denominator**2 * (prod(range(start, start + length)) + 1)
        if record["residual_sign"] == -1:
            assert (z - 1) ** 2 < value < z**2
        else:
            assert z**2 < value < (z + 1) ** 2


@pytest.mark.parametrize("length", [0, 3, 4, -2])
def test_no_strict_certificate_for_invalid_or_square_cases(length: int) -> None:
    """Length four's infinite family cannot receive a false strict bracket."""
    with pytest.raises(ValueError, match="length"):
        GENERATOR["certificate"](length)


@pytest.mark.parametrize("field", ["numerator", "residual", "translated_gap"])
def test_tampered_coefficients_rejected(field: str) -> None:
    """The independent verifier rejects corrupted identities or positivity data."""
    record = GENERATOR["certificate"](12)
    record[field][0] += 1
    with pytest.raises(ValueError, match="identity failed"):
        VERIFIER["verify_tail"](record)


def test_strict_endpoint_is_checked() -> None:
    """Moving a cutoff below the established bracket does not pass validation."""
    record = GENERATOR["certificate"](12)
    record["cutoff"] = 87
    for field in ("numerator", "magnitude", "gap"):
        if field == "numerator":
            poly = record["numerator"]
        elif field == "magnitude":
            poly = [-x for x in record["residual"]]
        else:
            poly = [2 * x for x in record["numerator"]]
            poly[0] -= 1
            for i, x in enumerate(record["residual"]):
                poly[i] += x
        record["translated_" + field] = VERIFIER["horner_translate"](poly, 87)
    with pytest.raises(ValueError, match="strict positivity"):
        VERIFIER["verify_tail"](record)


@pytest.mark.parametrize("length", [3, 4, 6, 8, 10, 12])
@pytest.mark.parametrize("segment_size", [1, 7, 64])
def test_independent_sieves_keep_every_known_solution(
    length: int,
    segment_size: int,
) -> None:
    """Direct integer arithmetic checks complete small intervals and segment edges."""
    stop = 101
    primes = GENERATOR["witness_primes"](length, 10)
    primary = GENERATOR["screen_interval"](length, stop, primes, segment_size, 4)
    candidates, secondary = VERIFIER["independent_interval"](
        length,
        stop,
        primes,
        segment_size + 2,
        4,
    )
    direct = GENERATOR["direct_solutions"](length, stop)
    recurrence = VERIFIER["recurrence_solutions"](length, stop)
    assert primary["modular_survivors"] == candidates
    assert primary["solutions"] == secondary == direct == recurrence
    if length == 3:
        assert direct == [[2, 5], [4, 11], [55, 419]]
    if length == 4:
        assert len(direct) == stop - 1
    if length == 6:
        assert direct == [[2, 71]]


def test_interval_is_half_open() -> None:
    """The solution at start two enters exactly when the exclusive stop passes it."""
    primes = GENERATOR["witness_primes"](6, 8)
    assert GENERATOR["screen_interval"](6, 2, primes, 2, 3)["solutions"] == []
    assert GENERATOR["screen_interval"](6, 3, primes, 2, 3)["solutions"] == [[2, 71]]


def test_independent_square_root_boundaries() -> None:
    """Exact and adjacent squares test the separate binary root implementation."""
    for root in (0, 1, 2, 3, 71, 2**64 - 1, 10**80 + 17):
        for value in (max(0, root * root - 1), root * root, root * root + 1):
            assert VERIFIER["binary_root"](value) == isqrt(value)


def test_prime_hypothesis_is_verified() -> None:
    """Euler's criterion is never applied to an unverified composite modulus."""
    with pytest.raises(ValueError, match="odd prime"):
        VERIFIER["euler_table"]([1, 1], 9)


def test_finite_coverage_and_partial_status() -> None:
    """A tail-only certificate stays incomplete; a finite gap cannot be hidden."""
    record = GENERATOR["certificate"](12)
    record["finite"] = None
    assert VERIFIER["verify_record"](record)["finite_verified"] is False
    record["finite"] = GENERATOR["screen_interval"](
        12,
        88,
        GENERATOR["witness_primes"](12, 20),
        19,
        7,
    )
    assert VERIFIER["verify_record"](record)["finite_verified"] is True
    damaged = copy.deepcopy(record)
    damaged["finite"]["stop"] = 87
    with pytest.raises(ValueError, match="coverage"):
        VERIFIER["verify_record"](damaged)


def test_complete_length_ten_finite_part() -> None:
    """Two exact arithmetic paths recheck the full 20,276-start finite prefix."""
    assert GENERATOR["direct_solutions"](10, 20277) == []
    assert VERIFIER["recurrence_solutions"](10, 20277) == []


def test_cli_round_trip_and_unaffordable_prefix(tmp_path: Path) -> None:
    """The stored certificate verifies, while a large skipped prefix stays explicit."""
    output = tmp_path / "certificates.json"
    subprocess.run(
        [
            sys.executable,
            str(SCRIPT_DIR / "even_product_certificates.py"),
            "--lengths",
            "12",
            "18",
            "--output",
            str(output),
            "--finite-limit",
            "1000",
            "--prime-count",
            "20",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    document = json.loads(output.read_text())
    assert document["certificates"][1]["finite"] is None
    result = subprocess.run(
        [sys.executable, str(SCRIPT_DIR / "verify_even_products.py"), str(output)],
        check=True,
        capture_output=True,
        text=True,
    )
    summaries = [json.loads(line) for line in result.stdout.splitlines()]
    assert [row["finite_verified"] for row in summaries] == [True, False]


@pytest.mark.parametrize("length", [6, 10, 14])
def test_independent_residue_progressions(length: int) -> None:
    """Horner residues and forward differences produce identical strict prefixes."""
    record = GENERATOR["certificate"](length)
    record["residue_bound"] = GENERATOR["residue_bound"](record)
    VERIFIER["verify_residue_bound"](record)
    primary = list(GENERATOR["residue_progressions"](record))
    secondary = list(VERIFIER["difference_progressions"](record))
    assert primary == secondary
    counts = {6: 7, 10: 542, 14: 89495}
    assert sum(count for _, _, count in primary) == counts[length]


@pytest.mark.parametrize("length", [6, 10])
def test_sparse_sieves_keep_the_positive_control(length: int) -> None:
    """The residue-aware proof preserves the true length-six solution."""
    record = GENERATOR["certificate"](length)
    record["residue_bound"] = GENERATOR["residue_bound"](record)
    record["finite"] = GENERATOR["screen_residue_progressions"](
        record,
        GENERATOR["witness_primes"](length, 24),
        7,
        6,
    )
    result = VERIFIER["verify_record"](record)
    assert result["finite_verified"] is True
    assert result["solutions"] == ([[2, 71]] if length == 6 else [])
    if length == 6:
        assert record["residue_bound"]["threshold"] == 24
        assert (2, 7, 1) in list(GENERATOR["residue_progressions"](record))


def test_residue_prefix_strict_endpoint() -> None:
    """An endpoint satisfying a*s=C is excluded from the finite prefix."""
    record = {"denominator": 1, "numerator": [1], "residue_bound": {"threshold": 3}}
    assert list(GENERATOR["residue_progressions"](record)) == [(1, 1, 2)]
    assert list(VERIFIER["difference_progressions"](record)) == [(1, 1, 2)]


def test_residue_bound_rejects_bad_domination_and_zero_residual() -> None:
    """The refinement cannot accept an insufficient bound or a polynomial square."""
    record = GENERATOR["certificate"](10)
    record["residue_bound"] = GENERATOR["residue_bound"](record)
    damaged = copy.deepcopy(record)
    damaged["residue_bound"]["threshold"] -= 1
    with pytest.raises(ValueError, match="coefficient domination"):
        VERIFIER["verify_residue_bound"](damaged)
    damaged = copy.deepcopy(record)
    damaged["residual"] = [0]
    with pytest.raises(ValueError, match="sign or constant"):
        VERIFIER["verify_residue_bound"](damaged)


def test_length_eighteen_prefix_count() -> None:
    """Two independent class enumerations validate the tractable reduced workload."""
    record = GENERATOR["certificate"](18)
    record["residue_bound"] = GENERATOR["residue_bound"](record)
    assert record["residue_bound"]["threshold"] == 153119304160
    assert sum(c for _, _, c in GENERATOR["residue_progressions"](record)) == 28879693
    assert sum(c for _, _, c in VERIFIER["difference_progressions"](record)) == 28879693


@pytest.mark.parametrize("length", [6, 8, 10, 12, 16])
def test_committed_certificates_regenerate(length: int) -> None:
    """The committed records of the cheap lengths equal a fresh construction."""
    document = json.loads(CERTIFICATES.read_text(encoding="utf-8"))
    stored = {record["length"]: record for record in document["certificates"]}
    fresh = GENERATOR["certificate"](length)
    for key, value in fresh.items():
        assert stored[length][key] == value


def test_committed_verification_matches_certificates() -> None:
    """The committed summary lists every record and marks the finite ones verified."""
    document = json.loads(CERTIFICATES.read_text(encoding="utf-8"))
    summary = json.loads(VERIFICATION.read_text(encoding="utf-8"))
    assert len(summary["results"]) == len(document["certificates"])
    for record, result in zip(
        document["certificates"], summary["results"], strict=True
    ):
        assert result["length"] == record["length"]
        assert result["tail_verified"] is True
        assert result["finite_verified"] is (record["finite"] is not None)


@pytest.mark.parametrize("length", [3, 4, 6, 12])
@pytest.mark.parametrize("segment_size", [1, 7, 64])
def test_third_check_sieve_matches_direct_scan(length: int, segment_size: int) -> None:
    """The third sieve strikes only nonsquare residues and keeps every solution."""
    stop = 301
    primes = THIRD["disjoint_primes"](length, frozenset(), 5)
    outcome = THIRD["check_interval"](length, stop, primes, segment_size)
    direct = GENERATOR["direct_solutions"](length, stop)
    assert [list(pair) for pair in outcome.solutions] == direct
    unstruck = 0
    for start in range(1, stop):
        value = prod(range(start, start + length)) + 1
        if all(value % p in {x * x % p for x in range(p)} for p in primes):
            unstruck += 1
    assert outcome.exact_tested == unstruck
    assert (outcome.starts, outcome.largest_start) == (stop - 1, stop - 1)
    if length == 4:
        assert outcome.exact_tested == stop - 1


def test_third_check_primes_are_disjoint() -> None:
    """The third check never reuses a prime of the other two programs."""
    certificates = THIRD["read_certificates"](CERTIFICATES)
    assert [c.length for c in certificates] == [
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        24,
        28,
        32,
    ]
    for certificate in certificates:
        primes = THIRD["disjoint_primes"](
            certificate.length, certificate.used_primes, 14
        )
        assert len(set(primes)) == 14
        assert not set(primes) & certificate.used_primes
        assert all(p > certificate.length and isqrt(p) ** 2 != p for p in primes)
        assert all(p % d for p in primes for d in range(2, isqrt(p) + 1))


@pytest.mark.parametrize("length", [6, 10])
def test_third_check_progressions_match_definition(length: int) -> None:
    """The exceptional starts are exactly those with a * s(a) < C, by brute force."""
    record = GENERATOR["certificate"](length)
    threshold = GENERATOR["residue_bound"](record)["threshold"]
    certificate = THIRD["Certificate"](
        length=length,
        denominator=record["denominator"],
        cutoff=record["cutoff"],
        numerator=tuple(record["numerator"]),
        residual=tuple(record["residual"]),
        method=THIRD["PROGRESSION_METHOD"],
        used_primes=frozenset(),
        solutions=(),
    )
    assert THIRD["domination_bound"](certificate) == threshold
    listed: set[int] = set()
    for progression in THIRD["exceptional_progressions"](certificate):
        assert not listed & set(progression)
        listed |= set(progression)
    expected = set()
    for start in range(1, threshold + 1):
        z = sum(c * start**i for i, c in enumerate(record["numerator"]))
        if start * (1 + (z - 1) % record["denominator"]) < threshold:
            expected.add(start)
    assert listed == expected
    primes = THIRD["disjoint_primes"](length, frozenset(), 6)
    outcome = THIRD["check_progressions"](certificate, primes)
    assert outcome.starts == len(expected)
    assert outcome.largest_start == max(expected)
    assert list(outcome.solutions) == ([(2, 71)] if length == 6 else [])
