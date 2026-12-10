"""Exact scalar checks for the D3 near-maximal and near-power budgets."""

# --- Imports --- #
from __future__ import annotations

import json
from fractions import Fraction as F

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def run() -> dict[str, object]:
    """Check explicit endpoint margins by two rational formulations."""
    cases = (
        (F(1, 20), 51, F(30), F(1, 52)),
        (F(1, 10), 27, F(16), F(1, 28)),
        (F(1, 4), 12, F(7), F(1, 13)),
        (F(1, 2), 7, F(13, 3), F(3, 25)),
        (F(1), 5, F(3), F(1, 6)),
        (F(3, 2), 4, F(5, 2), F(1, 5)),
        (F(2), 4, F(7, 3), F(1, 5)),
        (F(3), 3, F(39, 20), F(1, 4)),
        (F(4), 3, F(19, 10), F(1, 4)),
    )
    rows = []
    for mu, t, q, theta in cases:
        b = 1 + 1 / mu
        a = max(F(0), (q * q - t) / (2 * (t - q)))
        assert b < q < t
        assert theta <= F(1, t + 1)
        margin = q - b - theta * (q + b * a)
        assert margin > 0
        lo = 1 / (q * (1 - theta) - 1 - a * theta)
        hi = mu / (1 + a * theta)
        degree_ratio = (lo + hi) / 2
        assert (1 + a * theta) * degree_ratio < mu
        assert (q * (1 - theta) - 1 - a * theta) * degree_ratio > 1
        rows.append(
            {
                "mu": str(mu),
                "functions": t,
                "order_ratio": str(q),
                "saving": str(theta),
                "height_ceiling": str((q - b) / (q + b * a)),
                "strict_margin": str(margin),
                "degree_ratio": str(degree_ratio),
            }
        )
    height = F(29, 10000) + F(1, 400) + F(1001, 8000)
    prefactor = 1 + F(7, 50) + F(251, 1000) + F(251, 400000) + F(1, 800)
    tail = F(35, 12) * F(287, 288)
    first = F(7, 5) * F(17, 50) + F(1, 1000) - F(499, 1000)
    second = F(501, 1000) - (F(29, 10) - F(7, 5)) * F(339, 1000)
    assert height < F(7, 50)
    assert prefactor < F(7, 5)
    assert tail > F(29, 10)
    assert first == F(-22, 1000)
    assert second == F(-15, 2000)
    # Independent integer comparisons of the same normalized endpoint budgets.
    assert height.numerator * 50 < height.denominator * 7
    assert prefactor.numerator * 5 < prefactor.denominator * 7
    assert 35 * 287 * 10 > 29 * 12 * 288
    assert 7 * 17 * 20 + 5 - 499 * 5 == -110  # first, denominator 5000
    assert 501 * 2 - 3 * 339 == -15  # second, denominator 2000
    constants = []
    for t in range(3, 1001):
        s = t * (t - 1) // 2
        sigma = F(t - 2, 2)
        kappa = 2 * s / sigma
        C = 4 * s / (sigma * sigma)
        assert s / kappa == kappa / C == sigma / 2
        assert F((t - 2) ** 2, 8 * t * (t - 1)) == 1 / C
        if t <= 8:
            constants.append(
                {"functions": t, "pointwise_c": str(1 / C), "pattern_C": str(C)}
            )
    return {
        "error_budget_cases": rows,
        "cutoff_margins": {
            "height_upper": str(height),
            "prefactor_upper": str(prefactor),
            "tail_lower": str(tail),
            "first_exponent": str(first),
            "second_exponent": str(second),
        },
        "cluster_constants_checked": 998,
        "cluster_constants": constants,
    }


# --- Entry point --- #
if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
