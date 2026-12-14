#!/usr/bin/env python3
"""Independently certify the two Wilson smooth-density numerical gaps.

This program uses exact rational arithmetic throughout.  It bounds logarithms
by the positive power series -log(1-z) = sum(z**k/k), evaluates the original
residual second-moment upper bound, and integrates the two pieces of the
prime-cost function separately.  It imports no other project checker.

The numerical checks certify constants in the written asymptotic proof.  They
do not establish a numerical onset for the smooth-density or Wilson theorems.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

# --- Configuration --- #
TERMS = 96
PLACES = 18

# --- Types --- #
type Interval = tuple[Fraction, Fraction]


# --- Exact arithmetic --- #


################################################################
def point(value: Fraction | int) -> Interval:
    """Regard an exact rational as a degenerate interval."""
    rational = Fraction(value)
    return rational, rational


################################################################
def add(left: Interval, right: Interval) -> Interval:
    """Add closed rational intervals."""
    return left[0] + right[0], left[1] + right[1]


################################################################
def neg(value: Interval) -> Interval:
    """Negate a closed rational interval."""
    return -value[1], -value[0]


################################################################
def sub(left: Interval, right: Interval) -> Interval:
    """Subtract closed rational intervals."""
    return add(left, neg(right))


################################################################
def mul(left: Interval, right: Interval) -> Interval:
    """Multiply closed rational intervals with arbitrary signs."""
    values = tuple(a * b for a in left for b in right)
    return min(values), max(values)


################################################################
def scale(value: Interval, factor: Fraction | int) -> Interval:
    """Multiply an interval by an exact rational."""
    return mul(value, point(factor))


################################################################
def square(value: Interval) -> Interval:
    """Square a rational interval, retaining its possible zero."""
    low, high = value
    upper = max(low * low, high * high)
    lower = 0 if low <= 0 <= high else min(low * low, high * high)
    return Fraction(lower), upper


################################################################
def logarithm(value: Fraction, terms: int = TERMS) -> Interval:
    """Enclose log(value) for value > 1 by a positive series and its tail.

    For z=(value-1)/value, the omitted tail is at most
    z**(terms+1)/((terms+1)*(1-z)).  No floating point arithmetic is used.
    """
    if value <= 1 or terms < 1:
        raise ValueError("The log series requires value > 1 and terms >= 1")
    z = (value - 1) / value
    power = z
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += power / k
        power *= z
    tail = power / ((terms + 1) * (1 - z))
    return total, total + tail


################################################################
def decimal_endpoint(value: Fraction, *, upper: bool) -> str:
    """Round outward to a fixed number of decimal places using integers."""
    multiplier = 10**PLACES
    numerator = value.numerator * multiplier
    denominator = value.denominator
    rounded = -((-numerator) // denominator) if upper else numerator // denominator
    sign = "-" if rounded < 0 else ""
    whole, fractional = divmod(abs(rounded), multiplier)
    return f"{sign}{whole}.{fractional:0{PLACES}d}"


################################################################
def display(value: Interval) -> dict[str, str]:
    """Give an outward decimal display of an exact rational enclosure."""
    return {
        "lower": decimal_endpoint(value[0], upper=False),
        "upper": decimal_endpoint(value[1], upper=True),
    }


# --- Density certificates --- #


################################################################
def check_profile(
    name: str,
    density: Fraction,
    filter_parameter: Fraction,
    break_point: Fraction,
    required_margin: Fraction,
    *,
    positive: bool = True,
) -> dict[str, object]:
    """Check parameters and evaluate the unsimplified proof inequalities."""
    r = density
    lam = filter_parameter
    b = break_point
    # Fix: a separated calculation could be labeled unrestricted, and an
    # invalid lower bound could pass as a certificate of a positive margin.
    selection = name.removesuffix("_excessive_claim")
    if selection not in {"nonconsecutive", "unrestricted"}:
        raise ValueError("Unknown selection")
    if selection == "unrestricted" and lam != 0:
        raise ValueError("The unrestricted profile requires lambda = 0")
    if positive and required_margin <= 0:
        raise ValueError("A positive margin is required")
    if positive != (name == selection) or (not positive and required_margin != 0):
        raise ValueError("Expected a zero-margin negative control")
    d = 1 + lam * lam
    s = 1 + lam
    covariance_factor = d - s * s * r
    if not (Fraction(1, 3) < r < Fraction(1, 2)):
        raise ValueError("Density must lie strictly between 1/3 and 1/2")
    if not (0 <= lam < 1 and Fraction(1, 2) < b < 1):
        raise ValueError("Filter or prime-cost break point outside its range")
    if covariance_factor <= 0:
        raise ValueError("The residual scaling denominator must be positive")

    kappa = (3 * r - 1) / (2 * r * covariance_factor)
    log_two = logarithm(Fraction(2))
    log_twob = logarithm(2 * b)
    log_reciprocal_b = logarithm(1 / b)
    log_b = neg(log_reciprocal_b)
    log_half = neg(log_two)
    p = scale(add(point(1 + b), log_twob), Fraction(1, 2))
    y = sub(point(2), p)
    amplitude = square(sub(p, point(b)))

    parameter_checks = {
        "p_above_one": p[0] > 1,
        "p_below_five_quarters": p[1] < Fraction(5, 4),
        "p_squared_below_twob": square(p)[1] < 2 * b,
        "amplitude_below_p_squared": amplitude[1] < square(p)[0],
        "positive_residual_scale": kappa > 0,
    }

    # X=E(aU) has the lower bound x.  The coefficient of X in the
    # residual upper bound is 1-2y-2*kappa*s**2*r, which must be negative.
    x = 2 * r - Fraction(1, 2)
    x_coefficient = sub(point(1 - 2 * kappa * s * s * r), scale(y, 2))
    parameter_checks["upper_decreases_with_selected_first_moment"] = (
        x_coefficient[1] < 0
    )
    if not all(parameter_checks.values()):
        raise ValueError(f"Parameter check failed for {name}: {parameter_checks}")

    # Evaluate E(R^2) and the original selected-square upper bound before
    # simplifying away y.  At lambda=0 the same argument needs no spacing.
    residual_variance = (
        Fraction(1, 8) / (1 - lam * lam)
        + kappa * kappa * r * covariance_factor
        - 2 * kappa * (x - r / 2)
    )
    u = Fraction(1, 2) + kappa * covariance_factor
    upper_bound = add(
        add(
            point(d * residual_variance),
            scale(sub(point(u), y), 2 * x),
        ),
        scale(sub(square(y), point(u * u)), r),
    )

    # On [1/2,b], f(t)=2pt-t^2+C-b*log(t), with f(b)=0.
    # On [b,1], f(t)=A-(p-t)^2.  Integrate these pieces independently.
    integration_constant = add(sub(point(b * b), scale(p, 2 * b)), scale(log_b, b))
    small_integral = sub(
        add(
            sub(
                scale(p, 2 * (b - Fraction(1, 2))),
                point((b * b - Fraction(1, 4)) / 2),
            ),
            mul(integration_constant, log_twob),
        ),
        scale(sub(square(log_b), square(log_half)), b / 2),
    )
    large_integral = sub(
        add(
            mul(sub(amplitude, square(p)), log_reciprocal_b),
            scale(p, 2 * (1 - b)),
        ),
        point((1 - b * b) / 2),
    )
    cost_integral = add(small_integral, large_integral)
    lower_bound = sub(scale(amplitude, r), cost_integral)
    gap = sub(lower_bound, upper_bound)

    if positive:
        if gap[0] <= required_margin:
            raise ValueError(f"The required positive gap failed for {name}")
    elif gap[1] >= 0:
        raise ValueError(f"The deliberately excessive claim passed for {name}")

    return {
        "name": name,
        "density": str(r),
        "lambda": str(lam),
        "kappa": str(kappa),
        "b": str(b),
        "p": display(p),
        "y": display(y),
        "amplitude": display(amplitude),
        "parameter_checks": parameter_checks,
        "cost_integral_small_primes": display(small_integral),
        "cost_integral_large_primes": display(large_integral),
        "selected_second_moment_upper": display(upper_bound),
        "selected_second_moment_lower": display(lower_bound),
        "lower_minus_upper": display(gap),
        "required_positive_margin": str(required_margin) if positive else None,
        "expected_sign": "positive" if positive else "negative",
        "passed": True,
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Run both independent certificates and two negative controls."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Also write the JSON report")
    args = parser.parse_args()
    profiles = [
        check_profile(
            "nonconsecutive",
            Fraction(4247, 10000),
            Fraction(103, 250),
            Fraction(171, 200),
            Fraction(14, 1000000),
        ),
        check_profile(
            "unrestricted",
            Fraction(2211, 5000),
            Fraction(0),
            Fraction(413, 500),
            Fraction(20, 1000000),
        ),
    ]
    negative_controls = [
        check_profile(
            "nonconsecutive_excessive_claim",
            Fraction(53, 125),
            Fraction(103, 250),
            Fraction(171, 200),
            Fraction(0),
            positive=False,
        ),
        check_profile(
            "unrestricted_excessive_claim",
            Fraction(11, 25),
            Fraction(0),
            Fraction(413, 500),
            Fraction(0),
            positive=False,
        ),
    ]
    report = {
        "method": (
            "positive logarithm series; unsimplified residual and split integrals"
        ),
        "arithmetic": "exact rational endpoints with outward decimal display",
        "log_series_terms": TERMS,
        "display_decimal_places": PLACES,
        "certificates": profiles,
        "negative_controls": negative_controls,
        "scope": "constant verification only; no numerical asymptotic onset",
        "passed": True,
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
