"""Pointwise oracles and positive controls for the primary multistep sieve."""

import runpy
import sys
from math import prod
from pathlib import Path
from typing import Any

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts/variants"
sys.path.insert(0, str(SCRIPTS))
try:
    PRIMARY = runpy.run_path(str(SCRIPTS / "multistep_even_products.py"))
finally:
    sys.path.pop(0)


@pytest.mark.parametrize("block_bits", [8, 16, 24, 56, 128, 2056])
def test_byte_masks_match_direct_residue_predicates(block_bits: int) -> None:
    """Every endpoint and phase agrees with a non-packed pointwise oracle."""
    conditions = [(2, {1}), (3, {0, 2}), (5, {1, 2, 4}), (11, {0, 3, 7, 8})]
    for stop in (1, 2, 8, 9, 55, 128, 130, 2071):
        expected = [
            value
            for value in range(1, stop)
            if all(value % modulus in residues for modulus, residues in conditions)
        ]
        assert PRIMARY["interval_sieve"](stop, conditions, block_bits) == expected


@pytest.mark.parametrize("length", [4, 6, 10, 22])
def test_modular_gap_images_match_pair_enumeration(length: int) -> None:
    """The projected gap set is compared with all pairs (start,root)."""
    numerator = [1, 3, 1]
    denominator = 2
    for prime in (2, 3, 7, 13, 23):
        pairs = [
            (start, root)
            for start in range(prime)
            for root in range(prime)
            if (prod(range(start, start + length)) + 1 - root * root) % prime == 0
        ]
        starts = {start for start, _ in pairs}
        gaps = {
            (1 + 3 * start + start * start - denominator * root) % prime
            for start, root in pairs
        }
        assert PRIMARY["residue_sets"](length, denominator, numerator, prime) == (
            starts,
            gaps,
        )


def test_length_four_preserves_every_start_and_rejects_strict_certificate() -> None:
    """The infinite square family cannot be erased by the modular sieve."""
    conditions = [
        (prime, PRIMARY["residue_sets"](4, 1, [1, 3, 1], prime)[0])
        for prime in (2, 3, 5, 7, 11, 13)
    ]
    assert PRIMARY["interval_sieve"](257, conditions, 24) == list(range(1, 257))
    with pytest.raises(ValueError, match="length"):
        PRIMARY["build_record"](4)


def test_known_solution_can_be_in_the_prefix_or_unresolved_gap() -> None:
    """The genuine length-six square is retained on both sides of the split."""
    record: dict[str, Any] = PRIMARY["build_record"](6, prime_count=12, block_bits=16)
    assert record["solutions"] == [{"start": 2, "root": 71}]
    with pytest.raises(ValueError, match="unresolved gaps"):
        PRIMARY["build_record"](6, gap_limit=24, prime_count=12, block_bits=16)


@pytest.mark.parametrize("gap_limit", [0, -1, 150])
def test_invalid_gap_limits_are_rejected(gap_limit: int) -> None:
    """A missing strict constant-term bound is never treated as a certificate."""
    with pytest.raises(ValueError, match="gap limit"):
        PRIMARY["build_record"](6, gap_limit=gap_limit)


@pytest.mark.parametrize("block_bits", [0, -8, 7, 17])
def test_non_byte_aligned_blocks_are_rejected(block_bits: int) -> None:
    """The byte-phase algorithm explicitly enforces its block hypothesis."""
    with pytest.raises(ValueError, match="byte-aligned"):
        PRIMARY["interval_sieve"](100, [(3, {1})], block_bits)


@pytest.mark.parametrize("value", [1, 23, 1024, 10**13, 2**100 + 87])
def test_integer_cube_root_near_cubes(value: int) -> None:
    """Large integers adjacent to perfect cubes must retain strict endpoints."""
    for delta in (-1, 0, 1):
        root = PRIMARY["cube_root_floor"](value**3 + delta)
        assert root**3 <= value**3 + delta < (root + 1) ** 3


def test_degree_two_requires_missing_leading_term() -> None:
    """The quadratic bound must fail for a length with a linear deficit gap."""
    with pytest.raises(ValueError, match="degree gap"):
        PRIMARY["build_record"](22, degree_gap=2)
    record = PRIMARY["build_record"](12, degree_gap=2, prime_count=24)
    a, j = record["cutoff"], record["gap_limit"]
    assert (a - 1) ** 2 * j < record["coefficient_bound"] <= a**2 * j
    assert record["solutions"] == []


@pytest.mark.integration
def test_compiled_sieve_at_chunk_boundaries(tmp_path: Path) -> None:
    """Compare the optional C++ evaluator against individual residue predicates."""
    import subprocess

    exe = tmp_path / "mask_sieve"
    subprocess.run(
        [
            "g++",
            "-O3",
            "-std=c++17",
            str(SCRIPTS / "multistep_masks.cpp"),
            "-o",
            str(exe),
        ],
        check=True,
    )
    rules = [(2, {1}), (7, {0, 2, 4}), (19, {1, 2, 3, 11, 17})]
    for stop in (1, 32767, 32768, 32769, 65540):
        assert PRIMARY["interval_sieve"](stop, rules, accelerator=exe) == [
            x for x in range(1, stop) if all(x % p in residues for p, residues in rules)
        ]
