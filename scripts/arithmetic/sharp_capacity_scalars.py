#!/usr/bin/env python3
"""Independent exact scalar checks for the exponent-capacity proof.

This does not certify the finite weighted-prime prefix. It uses only
fractions, integer-directed harmonic sums, and a convergent positive log
series with an explicit rational tail.
"""

# --- Imports --- #
import json
from fractions import Fraction as F

# --- Helpers --- #


################################################################
def log_interval(x: F, terms: int = 30) -> tuple[F, F]:
    """Bound the logarithm by a rational series after binary reduction."""
    if x <= 0:
        raise ValueError("positive argument required")
    if x < 1:
        lo, hi = log_interval(1 / x, terms)
        return -hi, -lo
    shift = 0
    while x >= 2:
        x /= 2
        shift += 1

    ################################################################
    def reduced(t: F) -> tuple[F, F]:
        """Enclose a reduced logarithm using a geometric tail estimate."""
        z = (t - 1) / (t + 1)
        s = sum((2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
        tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
        return s, s + tail

    lo, hi = reduced(x)
    l2, u2 = reduced(F(2))
    return lo + shift * l2, hi + shift * u2


################################################################
def ensure(test: bool, message: str) -> None:
    """Stop at the first failed scalar inequality."""
    if not test:
        raise RuntimeError(message)


scale = 10**14
harmonic_upper_scaled = sum((scale + j - 1) // j for j in range(1, 200001))
log200000 = log_interval(F(200000))
gamma_upper = F(harmonic_upper_scaled, scale) - log200000[0]
ensure(gamma_upper < F(57722, 100000), "Euler gamma upper bound failed")

logY = log_interval(F(3600000))
ensure(logY[0] > F(1509, 100), "logY lower failed")
ensure(logY[1] < F(151, 10), "logY upper failed")
tail_error = F(212167, 1000000) / F(1509, 100) ** 2 + F(171, 10) / 3599999
ensure(tail_error < F(937, 1000000), "weighted-prime tail error failed")
ensure(F(57722, 100000) + tail_error < F(2891, 5000), "S lower bound failed")

ensure(31600**2 < 10**9, "sqrt endpoint failed")
ensure(F(231, 250) + F(1, 31600) < F(37, 40), "cutoff denominator failed")
ensure(F(31600) / F(37, 40) > 34000, "y lower bound failed")
ensure(9 * log_interval(F(10))[1] < 21, "log n endpoint failed")

minimal_c = F(231, 500)
U = F(50000001, 50000000)
floor_error = (F(7) + U) / (minimal_c * 31600) + F(42, 10**9)
round_error = 1 / (minimal_c * 31600)
ensure(floor_error + round_error < F(617, 10**6), "uniform floor/round error failed")
factorial_error = F(25, 2 * 10**9)
ensure(factorial_error < F(2, 10**8), "factorial endpoint error failed")

logc = log_interval(F(231, 250))
gap_lower = F(1, 2) - logc[1] - F(2891, 5000)
ensure(gap_lower > F(843, 10**6), "capacity gap failed")
margin_lower = gap_lower - floor_error - round_error - factorial_error
ensure(margin_lower > F(22, 100000), "final contradiction margin failed")


################################################################
def interval_decimal(x: F, digits: int = 15) -> dict[str, int]:
    """Enclose a rational in adjacent decimal grid points."""
    sc = 10**digits
    lo = x.numerator * sc // x.denominator
    return {"lower_scaled": lo, "upper_scaled": lo + 1, "scale": sc}


print(
    json.dumps(
        {
            "scope": "exact scalar margins only; finite prime "
            "prefix is a separate check",
            "gamma_upper": interval_decimal(gamma_upper),
            "tail_error_upper": interval_decimal(tail_error),
            "floor_error_upper": interval_decimal(floor_error),
            "round_error_upper": interval_decimal(round_error),
            "capacity_gap_lower": interval_decimal(gap_lower),
            "contradiction_margin_lower": interval_decimal(margin_lower),
            "passed": True,
        },
        indent=2,
        sort_keys=True,
    )
)
