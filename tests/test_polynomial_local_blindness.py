"""Boundary and independent-replay checks for polynomial local-square probes."""

import copy
import runpy
from pathlib import Path
from typing import Any

import pytest


def script(name: str) -> dict[str, Any]:
    """Load one standalone research script without coupling the implementations."""
    root = Path(__file__).resolve().parents[1]
    return runpy.run_path(str(root / "scripts" / "unit_shift" / name))


scan = script("polynomial_probe_scan.py")
verify = script("polynomial_probe_verify.py")


def test_square_residue_small_precisions() -> None:
    """Include the delicate mod2/mod4 cases and residues with odd valuations."""
    for prime, maximum_precision in ((2, 7), (3, 4), (5, 3)):
        for precision in range(1, maximum_precision + 1):
            modulus = prime**precision
            actual_squares = {value * value % modulus for value in range(modulus)}
            for value in range(-modulus, modulus + 1):
                assert scan["square_modulo"](value, prime, precision) == (
                    value % modulus in actual_squares
                )


def test_vanishing_orders_and_negative_square_units() -> None:
    """Zero endpoints need even multiplicity, and negative square units fail."""
    cases = (
        ((1, 0, -2, 0, 1), ((2, 4), (2, 4)), True),
        ((-1, 1), ((0, -2), (1, 1)), False),
        ((-1, 0, 1), ((1, -2), (1, 2)), False),
        ((-1, 0, 2, 0, -1), ((2, -4), (2, -4)), False),
        ((3, 4, 2), ((0, 1), (0, 9)), True),
    )
    for coefficients, endpoints, accepted in cases:
        assert tuple(scan["endpoint"](coefficients, s) for s in (-1, 1)) == endpoints
        assert (
            tuple(verify["taylor_endpoint"](coefficients, s) for s in (-1, 1))
            == endpoints
        )
        if accepted:
            assert scan["sufficient_cutoff"](endpoints) >= 2
        else:
            assert scan["rejected_witness"](coefficients) == verify["converse_record"](
                coefficients
            )


def test_affine_property_is_not_monotone_before_cutoff() -> None:
    """The 4X+5 probe first passes at2, then fails when the prime3 enters."""
    report = scan["affine_report"](3)
    assert len(report["rows"]) == 1
    row = report["rows"][0]
    assert row["coefficients"] == [5, 4]
    assert row["failing_n_from_2"] == [3, 4, 5, 6, 7, 8]
    assert row["sharp_tail_cutoff_from_n_2"] == 9
    verify["verify_affines"](report)


def test_small_certificate_and_tamper_detection() -> None:
    """Replay independently and require every stored mathematical hash/cutoff."""
    report = scan["build_report"](radius=1, degree=2, max_root=3)
    result = verify["verify"](report)
    assert result["verified"]
    assert result["classification_counts"]["total"] == 27
    damaged_hash = copy.deepcopy(report)
    damaged_hash["classification"]["sha256"] = "0" * 64
    with pytest.raises(AssertionError):
        verify["verify"](damaged_hash)
    damaged_cutoff = copy.deepcopy(report)
    damaged_cutoff["four_x_plus_five"]["sharp_tail_cutoff"] = 8
    with pytest.raises(AssertionError):
        verify["verify"](damaged_cutoff)
