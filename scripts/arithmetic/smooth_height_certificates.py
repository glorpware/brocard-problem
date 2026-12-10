"""Certify the rational comparisons in the T4 logarithm and exponent bounds.

Only the Python standard library is used. Logarithm enclosures follow from a
positive atanh series with an explicit geometric remainder; no binary floating
point value is used in a decision. Decimal ratios in the output are diagnostic.
Run from the repository root with the pinned Python:
    uv run --frozen python scripts/arithmetic/smooth_height_certificates.py
"""

from __future__ import annotations

import json
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import factorial


def unit_log_bounds(x: F, terms: int = 48) -> tuple[F, F]:
    """Enclose log(x) for 1 <= x <= 2 by exact rational arithmetic."""
    if not 1 <= x <= 2:
        raise ValueError("unit logarithm requires 1 <= x <= 2")
    z = (x - 1) / (x + 1)
    total = F(0)
    power = z
    for j in range(terms):
        total += 2 * power / (2 * j + 1)
        power *= z * z
    tail = 2 * power / ((2 * terms + 1) * (1 - z * z))
    return total, total + tail


def log_bounds(x: F) -> tuple[F, F]:
    """Enclose log(x) using powers of two and the unit interval series."""
    if x <= 0:
        raise ValueError("logarithm requires a positive argument")
    if x < 1:
        lower, upper = log_bounds(1 / x)
        return -upper, -lower
    exponent = 0
    while x >= 2:
        x /= 2
        exponent += 1
    lower, upper = unit_log_bounds(x)
    lower_two, upper_two = unit_log_bounds(F(2))
    return lower + exponent * lower_two, upper + exponent * upper_two


def ratio_text(value: F) -> str:
    """Format a rational for readability without using it as a certificate."""
    with localcontext() as ctx:
        ctx.prec = 24
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def main() -> None:
    """Check all enclosures and comparisons and print a reproducible JSON log."""
    checks: list[dict[str, str]] = []

    def less(name: str, lhs: F, rhs: F) -> None:
        if not lhs < rhs:
            raise ValueError(f"failed exact comparison: {name}")
        checks.append(
            {
                "name": name,
                "lhs": str(lhs),
                "rhs": str(rhs),
                "ratio_diagnostic": ratio_text(lhs / rhs),
            }
        )

    def enclose(name: str, x: F, lower: F, upper: F) -> None:
        computed_lower, computed_upper = log_bounds(x)
        if not lower < computed_lower <= computed_upper < upper:
            raise ValueError(f"failed logarithm enclosure: {name}")
        checks.append(
            {"name": name, "argument": str(x), "lower": str(lower), "upper": str(upper)}
        )

    log_inputs = [
        ("log 2", F(2), F(693, 1000), F(694, 1000)),
        ("log 3", F(3), F(1098, 1000), F(1099, 1000)),
        ("log 5", F(5), F(1609, 1000), F(1610, 1000)),
        ("log 24", F(24), F(3178, 1000), F(3179, 1000)),
        ("log 10000", F(10000), F(9), F(9211, 1000)),
        ("log 100000", F(100000), F(11), F(11513, 1000)),
        ("log 1000000", F(1000000), F(13), F(13816, 1000)),
        ("log 1300000", F(1300000), F(14), F(1408, 100)),
        ("log 10^23", F(10**23), F(52), F(53)),
        ("log 1.2*10^36", F(12 * 10**35), F(83), F(831, 10)),
        ("log 1.3*10^34", F(13 * 10**33), F(78), F(786, 10)),
        ("log 10^36", F(10**36), F(82), F(83)),
        ("lower endpoint for log(log 2)", F(693, 1000), F(-367, 1000), F(0)),
        ("lower endpoint for log(log 5)", F(1609, 1000), F(475, 1000), F(1)),
        ("upper endpoint for log(log 24)", F(3179, 1000), F(1), F(1157, 1000)),
    ]
    for args in log_inputs:
        enclose(*args)
    less("sqrt(5) < 2.237 after squaring", F(5), F(2237, 1000) ** 2)
    less(
        "2.718 < e by positive Taylor sum",
        F(2718, 1000),
        sum((F(1, factorial(j)) for j in range(8)), F(0)),
    )

    def matveev_coefficient(log_n_upper: F) -> F:
        return (
            F(14, 10)
            * 30**8
            * 5**4
            * F(2237, 1000)
            * F(694, 1000)
            * F(1099, 1000)
            * log_n_upper**3
        )

    for n, logarithm, bits, margin in [
        (10000, F(9211, 1000), 66, F(701, 1000)),
        (100000, F(11513, 1000), 67, F(695, 1000)),
        (1000000, F(13816, 1000), 68, F(609, 1000)),
    ]:
        less(
            f"Matveev exponent box N={n}, E=2^{bits}",
            matveev_coefficient(logarithm) * (1 + bits * F(694, 1000)),
            margin * 2**bits * F(693, 1000),
        )
    less(
        "five-prime support bound at 10^23",
        3 * 30**8 * 5**4 * F(2237, 1000) * 53**4,
        F(218, 1000) * 10**23,
    )
    for height, logarithm, margin in [
        (51, F(53), F(545, 1000)),
        (47, F(164, 10), F(814, 1000)),
    ]:
        less(
            f"log height less than {height}",
            matveev_coefficient(logarithm) * (1 + height + F(367, 1000)),
            margin * F(2718, 1000) ** height,
        )
    less("gcd loss at 2", F(51), 74 * F(693, 1000))
    less("gcd loss at 3", F(51), 47 * F(1098, 1000))
    less(
        "initial m-adic logarithmic term",
        F(51) - 2 * F(475, 1000) + F(1157, 1000) + F(64, 100),
        F(52),
    )
    less(
        "refined m-adic logarithmic term",
        F(47) - 2 * F(475, 1000) + F(1157, 1000) + F(64, 100),
        F(48),
    )
    less("m-adic fixed floor", 15 * F(3179, 1000), F(48))
    less("initial m-adic coefficient", 72 * F(52) ** 2 / F(3178, 1000) ** 4, F(1910))
    less("refined m-adic coefficient", 72 * F(48) ** 2 / F(3178, 1000) ** 4, F(1630))
    for endpoint, logarithm, coefficient in [
        (1300000, F(1408, 100), 5730),
        (1000000, F(13816, 1000), 4890),
    ]:
        less(
            f"unconditional index cutoff {endpoint}",
            coefficient * logarithm**2 + 3 * logarithm / F(693, 1000) + 240,
            F(endpoint),
        )

    for p, c, z, lo, hi in [
        (2, 4250, F(4), F(693, 1000), F(694, 1000)),
        (3, 4650, F(3), F(1098, 1000), F(1099, 1000)),
        (5, 3300, F(3, 2), F(1609, 1000), F(1610, 1000)),
    ]:
        fp_upper = z * hi / 2 + F(485, 100)
        qp_upper = c * p * (p - 1) * fp_upper / lo**3
        less(f"Chim Q_{p}", qp_upper, F(160000))
        less(f"Chim fixed floor at {p}", max(1000 * hi, 180 * fp_upper * hi), F(1800))
        if p in (2, 3):
            less(f"Chim split Q_{p} log 3", qp_upper * F(1099, 1000), F(176000))
        digit_error = (p - 1) * (1 + F(11513, 1000) / lo) + (2 if p == 2 else 0)
        less(f"Legendre relative error at p={p}, n=100000", digit_error, F(100))

    less(
        "conditional generic cutoff under E1.43 at j=0",
        160000 * F(694, 1000) * 2**90 * F(831, 10) ** 2,
        F(999, 1000) * 12 * 10**35,
    )
    less(
        "conditional split cutoff under E1.43 at j=0",
        176000 * F(694, 1000) * 2**90 * F(786, 10),
        F(999, 1000) * 13 * 10**33,
    )
    less(
        "conditional large-n range", F(160000) * 83**2 * (83 + 4), F(999, 1000) * 10**36
    )
    print(
        json.dumps(
            {
                "method": "rational-atanh-enclosures",
                "passed": len(checks),
                "checks": checks,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
