"""Exact replay and rejection tests for both implementations of B3.79."""

# --- Imports --- #
import json
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

import pytest

# --- Configuration --- #
ROOT = Path(__file__).resolve().parents[1]
VARIANTS = ROOT / "scripts" / "variants"
DATA = ROOT / "docs" / "data"
INPUT = DATA / "wilson-smooth-density-parameters.json"
sys.path.insert(0, str(VARIANTS))
try:
    import wilson_density_certificate as primary
    import wilson_density_certificate_independent as independent
finally:
    sys.path.pop(0)


# --- Inputs --- #


################################################################
@pytest.fixture
def profiles() -> list[dict[str, str]]:
    """Load the original rational parameters for both selection rules."""
    return primary.validated_profiles(json.loads(INPUT.read_text(encoding="utf-8")))


# --- Exact certificates --- #


################################################################
@pytest.mark.parametrize(
    ("suffix", "output"), [("", "primary"), ("_independent", "independent")]
)
def test_committed_reports(suffix: str, output: str) -> None:
    """Replay each command without trusting the other implementation's inputs."""
    script = VARIANTS / f"wilson_density_certificate{suffix}.py"
    result = subprocess.run(
        [sys.executable, "-I", str(script)], check=True, capture_output=True
    )
    assert result.stdout == (DATA / f"wilson-smooth-density-{output}.json").read_bytes()


################################################################
def test_independent_derivations_agree(profiles: list[dict[str, str]]) -> None:
    """Different series and algebraic expressions must enclose the same gaps."""
    for profile in profiles:
        result = primary.evaluate_profile(profile)
        oracle = independent.check_profile(
            profile["name"],
            Q(profile["rho"]),
            Q(profile["lambda"]),
            Q(profile["b"]),
            Q(profile["required_margin"]),
        )
        assert result["passed"]
        assert oracle["passed"]
        first = result["gap"]
        second = oracle["lower_minus_upper"]
        assert isinstance(second, dict)
        lower = max(Q(first["lower"]), Q(second["lower"]))
        upper = min(Q(first["upper"]), Q(second["upper"]))
        assert lower <= upper
        assert min(Q(first["lower"]), Q(second["lower"])) > Q(
            profile["required_margin"]
        )


################################################################
@pytest.mark.parametrize("value", [Q(2), Q(171, 100), Q(413, 250)])
def test_log_bounds_against_convex_quadrature(value: Q) -> None:
    """Midpoints and trapezoids for the convex reciprocal enclose each series."""
    panels = 64
    h = (value - 1) / panels
    lower = h * sum((1 / (1 + (Q(i) + Q(1, 2)) * h) for i in range(panels)), Q(0))
    upper = h * (
        (1 + 1 / value) / 2 + sum((1 / (1 + i * h) for i in range(1, panels)), Q(0))
    )
    a = primary.log_bounds(value)
    b = independent.logarithm(value)
    assert lower < a.lo <= a.hi < upper
    assert lower < b[0] <= b[1] < upper


# --- Negative controls --- #


################################################################
def test_unsupported_smaller_densities_fail(profiles: list[dict[str, str]]) -> None:
    """Both proposed lower densities have strictly negative gaps."""
    for profile, density in zip(profiles, ("53/125", "11/25"), strict=True):
        result = primary.evaluate_profile(dict(profile, rho=density))
        assert not result["passed"]
        assert Q(result["gap"]["upper"]) < 0
        control = independent.check_profile(
            profile["name"] + "_excessive_claim",
            Q(density),
            Q(profile["lambda"]),
            Q(profile["b"]),
            Q(0),
            positive=False,
        )
        gap = control["lower_minus_upper"]
        assert isinstance(gap, dict)
        assert Q(gap["upper"]) < 0


################################################################
def test_filter_needs_spacing(profiles: list[dict[str, str]]) -> None:
    """An unrestricted selection cannot use the filter for separated inputs."""
    with pytest.raises(ValueError, match="requires lambda = 0"):
        primary.evaluate_profile(dict(profiles[0], selection="unrestricted"))
    with pytest.raises(ValueError, match="requires lambda = 0"):
        independent.check_profile(
            "unrestricted", Q(4247, 10000), Q(103, 250), Q(171, 200), Q(14, 10**6)
        )


################################################################
def test_both_selections_required(profiles: list[dict[str, str]]) -> None:
    """A repeated or missing result cannot stand in for the two certificates."""
    for items in ([], profiles[:1], [profiles[0], profiles[0]], profiles + profiles):
        with pytest.raises(ValueError, match="one profile per selection"):
            primary.run({"claim": "B3.79", "profiles": items})
    changed = dict(profiles[0], name="unrestricted")
    with pytest.raises(ValueError, match="name must match"):
        primary.run({"claim": "B3.79", "profiles": [changed, profiles[1]]})
    assert primary.run({"claim": "B3.79", "profiles": profiles[::-1]})["passed"]


################################################################
def test_certificate_identity_and_types(profiles: list[dict[str, str]]) -> None:
    """Reject wrong claim labels and data that could introduce rounded inputs."""
    with pytest.raises(ValueError, match="expected claim"):
        primary.run({"claim": "B3.78", "profiles": profiles})
    with pytest.raises(ValueError, match="string for rho"):
        primary.run(
            {"claim": "B3.79", "profiles": [dict(profiles[0], rho=0.4247), profiles[1]]}
        )


################################################################
def test_margin_guards(profiles: list[dict[str, str]]) -> None:
    """Reject both unearned slack and vacuous positive margins."""
    for profile in profiles:
        altered = dict(profile, required_margin="1/10000")
        assert not primary.evaluate_profile(altered)["passed"]
        for margin in (Q(1, 10000), Q(0), Q(-1)):
            with pytest.raises(ValueError, match=r"positive (gap|margin)"):
                independent.check_profile(
                    profile["name"],
                    Q(profile["rho"]),
                    Q(profile["lambda"]),
                    Q(profile["b"]),
                    margin,
                )


################################################################
@pytest.mark.parametrize(("value", "terms"), [(Q(0), 20), (Q(-1), 20), (Q(2), 0)])
def test_invalid_series(value: Q, terms: int) -> None:
    """Reject invalid logarithms and empty series."""
    with pytest.raises(ValueError, match="positive argument"):
        primary.log_bounds(value, terms)
    with pytest.raises(ValueError, match="log series"):
        independent.logarithm(value, terms)


################################################################
def test_interval_division_excludes_zero() -> None:
    """A singular denominator must not produce a certificate."""
    with pytest.raises(ValueError, match="contains zero"):
        _ = primary.Interval.point(1) / primary.Interval(Q(-1), Q(1))
