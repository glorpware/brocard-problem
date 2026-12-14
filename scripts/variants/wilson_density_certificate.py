"""Check the rational certificates in B3.73--79 without floating-point decisions.

This verifies the numerical hypotheses of the written analytic theorem; it does
not replace its asymptotic proof or give a numerical onset.  Logarithms are enclosed
by the positive atanh series and a geometric majorant for its remaining terms.
Run from any directory; only the Python standard library is required.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TypedDict

# --- Configuration --- #
TERMS = 20
SELECTIONS = frozenset({"nonconsecutive", "unrestricted"})
FIELDS = ("name", "selection", "rho", "lambda", "b", "required_margin")


# --- Types --- #
################################################################
class Bounds(TypedDict):
    """Only the rational strings certify inequalities."""

    lower: str
    upper: str
    lower_decimal: float
    upper_decimal: float


################################################################
class Evaluation(TypedDict):
    """A signed gap and every hypothesis used for a single selection."""

    name: str
    selection: str
    parameters: dict[str, str]
    required_margin: str
    log_two: Bounds
    log_twice_b: Bounds
    center: Bounds
    residual_denominator: str
    core: str
    gap: Bounds
    checks: dict[str, bool]
    passed: bool


################################################################
@dataclass(frozen=True)
class Interval:
    """A closed rational interval, with outward exact arithmetic."""

    lo: Fraction
    hi: Fraction

    ################################################################
    def __post_init__(self) -> None:
        """Reject reversed endpoints."""
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    ################################################################
    @classmethod
    def point(cls, value: Fraction | int) -> Interval:
        """Enclose an exact rational."""
        value = Fraction(value)
        return cls(value, value)

    ################################################################
    def __add__(self, other: Interval) -> Interval:
        """Enclose a sum."""
        return Interval(self.lo + other.lo, self.hi + other.hi)

    ################################################################
    def __neg__(self) -> Interval:
        """Enclose a negative."""
        return Interval(-self.hi, -self.lo)

    ################################################################
    def __sub__(self, other: Interval) -> Interval:
        """Enclose a difference."""
        return self + (-other)

    ################################################################
    def __mul__(self, other: Interval) -> Interval:
        """Enclose a product, including sign changes."""
        products = [
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        ]
        return Interval(min(products), max(products))

    ################################################################
    def __truediv__(self, other: Interval) -> Interval:
        """Enclose division only when the denominator excludes zero."""
        if other.lo <= 0 <= other.hi:
            raise ValueError("interval denominator contains zero")
        return self * Interval(1 / other.hi, 1 / other.lo)

    ################################################################
    def squared(self) -> Interval:
        """Enclose a square without losing its nonnegativity."""
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2, self.hi**2)
        return Interval(Fraction(lo), max(self.lo**2, self.hi**2))


# --- Exact arithmetic --- #


################################################################
def log_bounds(value: Fraction, terms: int = TERMS) -> Interval:
    """Enclose log(value) by a positive series and a proved remainder bound.

    For z=(value-1)/(value+1) in [0,1), log(value) equals
    2 sum_{j>=0} z^(2j+1)/(2j+1).  After ``terms`` summands, its
    remainder is at most 2 z^(2*terms+1)/((2*terms+1)*(1-z^2)).
    Reciprocal symmetry covers positive values below one.
    """
    value = Fraction(value)
    if value <= 0 or terms < 1:
        raise ValueError("a positive argument and at least one term are required")
    if value < 1:
        return -log_bounds(1 / value, terms)
    z = (value - 1) / (value + 1)
    partial = 2 * sum(
        (z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Fraction(0)
    )
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return Interval(partial, partial + tail)


################################################################
def interval_record(value: Interval) -> Bounds:
    """Serialize exact bounds; decimal fields are presentation only."""
    return {
        "lower": str(value.lo),
        "upper": str(value.hi),
        "lower_decimal": float(value.lo),
        "upper_decimal": float(value.hi),
    }


# --- Density certificates --- #


################################################################
def evaluate_profile(profile: dict[str, str], terms: int = TERMS) -> Evaluation:
    """Verify every numerical hypothesis of one smooth-density certificate."""
    rho = Fraction(profile["rho"])
    lam = Fraction(profile["lambda"])
    b = Fraction(profile["b"])
    required = Fraction(profile["required_margin"])
    if not Fraction(1, 3) < rho < Fraction(1, 2):
        raise ValueError("density must be between one third and one half")
    if not 0 <= lam < 1 or not Fraction(1, 2) < b < 1:
        raise ValueError("invalid filter or cost parameter")
    if profile["selection"] == "unrestricted" and lam != 0:
        raise ValueError("an unrestricted selection requires lambda = 0")
    if profile["selection"] not in SELECTIONS:
        raise ValueError("unknown selection condition")
    if profile["name"] != profile["selection"]:
        raise ValueError("profile name must match its selection")
    if required <= 0:
        raise ValueError("required margin must be positive")

    p = Interval.point
    log_two = log_bounds(Fraction(2), terms)
    ell = log_bounds(2 * b, terms)
    center = (p(1 + b) + ell) / p(2)
    d = 1 + lam * lam
    g = (1 + lam) ** 2
    a0 = d - g * rho
    if a0 <= 0:
        raise ValueError("nonpositive residual denominator")
    core = d / (8 * (1 - lam * lam)) - g * (3 * rho - 1) ** 2 / (4 * a0)
    # Algebraically reduced lower-minus-upper gap (main note, equation (21)).
    gap = (
        p(Fraction(9, 4) * rho - Fraction(9, 8) - core)
        + p(b) * (p(1) + ell) * (log_two - p(rho))
        - p(b / 2) * ell.squared()
    )
    checks = {
        "positive_residual_denominator": a0 > 0,
        "center_above_one": center.lo > 1,
        "center_below_five_quarters": center.hi < Fraction(5, 4),
        "cost_nonnegative_parameter": center.squared().hi < 2 * b,
        "upper_moment_decreases_after_minimum_X": (
            rho > Fraction(1, 3) and center.hi < Fraction(3, 2)
        ),
        "strict_margin": gap.lo > required,
    }
    return {
        "name": profile["name"],
        "selection": profile["selection"],
        "parameters": {"rho": str(rho), "lambda": str(lam), "b": str(b)},
        "required_margin": str(required),
        "log_two": interval_record(log_two),
        "log_twice_b": interval_record(ell),
        "center": interval_record(center),
        "residual_denominator": str(a0),
        "core": str(core),
        "gap": interval_record(gap),
        "checks": checks,
        "passed": all(checks.values()),
    }


################################################################
def validated_profiles(certificate: object) -> list[dict[str, str]]:
    """Check the two B3.79 profiles before interpreting their rational strings."""
    if not isinstance(certificate, dict) or certificate.get("claim") != "B3.79":
        raise ValueError("expected claim B3.79")
    items = certificate.get("profiles")
    # Fix: a missing or duplicated selection used to pass the combined check.
    if not isinstance(items, list) or len(items) != len(SELECTIONS):
        raise ValueError("expected one profile per selection")
    profiles: list[dict[str, str]] = []
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("profile must be a JSON object")
        profile: dict[str, str] = {}
        for key in FIELDS:
            value = item.get(key)
            if not isinstance(value, str):
                raise ValueError(f"expected a string for {key}")
            profile[key] = value
        profiles.append(profile)
    if {item["selection"] for item in profiles} != SELECTIONS:
        raise ValueError("expected one profile per selection")
    return profiles


################################################################
def run(certificate: object, terms: int = TERMS) -> dict[str, object]:
    """Evaluate both profiles and explicitly reject an insufficient density."""
    inputs = validated_profiles(certificate)
    profiles = [evaluate_profile(profile, terms) for profile in inputs]
    # The control belongs to the separated profile even when inputs are reversed.
    control = next(p.copy() for p in inputs if p["selection"] == "nonconsecutive")
    control["rho"] = "53/125"  # 0.424: these parameters do not certify this target.
    control_result = evaluate_profile(control, terms)
    controls = {
        "insufficient_density_rejected": not control_result["passed"],
        "insufficient_density_gap_upper_negative": Fraction(
            control_result["gap"]["upper"]
        )
        < 0,
        "log_one_is_zero": log_bounds(Fraction(1), terms) == Interval.point(0),
        "reciprocal_log_symmetry": log_bounds(Fraction(1, 2), terms)
        == -log_bounds(Fraction(2), terms),
    }
    return {
        "method": "exact Fraction intervals; atanh log series; reduced gap",
        "series_terms": terms,
        "scope": "finite certificate hypotheses, not a numerical asymptotic onset",
        "profiles": profiles,
        "negative_control_gap": control_result["gap"],
        "controls": controls,
        "passed": all(row["passed"] for row in profiles) and all(controls.values()),
    }


# --- Entry point --- #


################################################################
def main() -> int:
    """Read exact certificate parameters and emit a reproducible JSON record."""
    parser = argparse.ArgumentParser(description=__doc__)
    default = (
        Path(__file__).resolve().parents[2]
        / "docs/data/wilson-smooth-density-parameters.json"
    )
    parser.add_argument("--certificate", type=Path, default=default)
    parser.add_argument("--terms", type=int, default=TERMS)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    try:
        result = run(certificate, args.terms)
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
