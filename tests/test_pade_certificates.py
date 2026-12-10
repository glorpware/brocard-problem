"""Regression and adversarial checks for the local Padé certificates."""

import json
import runpy
from fractions import Fraction
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts" / "approximation"
DATA = ROOT / "docs" / "data"
GEN = runpy.run_path(str(SCRIPTS / "pade_certificates.py"))
CHECK = runpy.run_path(str(SCRIPTS / "pade_verify.py"))


def test_reciprocal_exception_control() -> None:
    """An empty-exception result must not be hard-coded into the algorithm."""
    for scale in (-1, 1):
        poly = [scale, -8 * scale, 15 * scale]
        proof = GEN["reciprocal_certificate"](poly, 2)
        assert proof["exceptional_n"] == [3, 5]
        assert proof["tail_from"] == 6
    with pytest.raises(ValueError, match="origin"):
        GEN["reciprocal_certificate"]([0, 1], 2)


def test_origin_and_regular_evaluation_are_distinct() -> None:
    """The rank guarantee deliberately excludes the origin."""
    record = GEN["make_record"](1, 2, 2)
    forms = record["polynomials"]
    indices = record["indices"]
    assert record["form_order"] == 8
    assert record["origin_order"] == 6
    assert CHECK["normalized_form_wronskian"](indices, forms, 0) == 0
    assert CHECK["normalized_form_wronskian"](indices, forms, Fraction(1, 3)) != 0
    with pytest.raises(ValueError, match="pole"):
        CHECK["normalized_form_wronskian"](indices, forms, Fraction(1, 2))


def test_degree_one_intervals_and_sign_change() -> None:
    """Check the degree-one translations, including the J=3 obstruction."""
    dataset = json.loads((DATA / "D3-degree-one-certificates.json").read_text())
    assert GEN["degree_one_dataset"]() == dataset
    result = CHECK["verify_degree_one"](dataset)
    assert result["preceding_regular_negatives"] == 5
    assert result["preceding_poles_polynomial_only"] == 4
    assert CHECK["self_check"]()["at_one_quarter"] == "-157456/27"


def test_independent_grid_and_missing_record() -> None:
    """Verify the finite grid and reject an incomplete version of the same data."""
    dataset = json.loads((DATA / "D3-pade-certificates.json").read_text())
    result = CHECK["verify_dataset"](dataset)
    assert result["saturated_residual_degree_bounds"] == 70
    assert result["exceptional_reciprocal_count"] == 0
    dataset["records"].pop()
    with pytest.raises(AssertionError, match="count mismatch"):
        CHECK["verify_dataset"](dataset)


def test_tampered_polynomial_is_detected() -> None:
    """Changing a determinant coefficient invalidates the interpolation check."""
    dataset = json.loads((DATA / "D3-pade-certificates.json").read_text())
    dataset["records"][0]["numerator"][0] += 1
    with pytest.raises(AssertionError, match="cleared identity failed"):
        CHECK["verify_dataset"](dataset)
