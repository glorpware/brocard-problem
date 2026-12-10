"""Exact scalar checks for A9 mixed-power and doubled-Pell restrictions.

These checks verify rational margins, not the analytic hypotheses.
"""

# --- Imports --- #
from fractions import Fraction as F
from math import gcd

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def mass(q: int, jmax: int) -> F:
    """Sum the residue-weighted valuation bands exactly."""
    return sum((F(j % q, j * (j + 1)) for j in range(1, jmax + 1)), F(0))


################################################################
def mass_alt(q: int, jmax: int) -> F:
    """Compute the same finite mass by subtracting harmonic sums."""
    return (
        sum((F(1, j) for j in range(1, jmax + 1)), F(0))
        - sum((F(1, j) for j in range(1, jmax // q + 1)), F(0))
        - F(jmax % q, jmax + 1)
    )


# --- Entry point --- #


################################################################
def main() -> None:
    """Run the mixed power checks calculations and report their results."""
    eps = F(1, 1000)
    for q in range(2, 12):
        for j in (10, 32, 64):
            assert mass(q, j) == mass_alt(q, j)
    upper = 2 * (1 + eps) / (1 - eps)
    assert mass(11, 10) > upper
    assert all(mass(q, 64) > upper for q in (8, 9, 10))
    print("q>=8 margins PASS")
    assert mass(7, 64) > 3 * (1 + eps) / (2 - eps)
    log7lo = 2 * sum((F(3, 4) ** (2 * j + 1) / (2 * j + 1) for j in range(16)), F(0))
    s7hi = 1 - sum((F(1, 7 * j * (7 * j + 1)) for j in range(1, 17)), F(0))
    assert log7lo > F(389, 200)
    assert s7hi < F(971, 1000)
    assert F(389, 200) > 2 * (1 + eps) * F(971, 1000)
    print("q=7 margin", F(389, 200) - 2 * (1 + eps) * F(971, 1000))
    assert mass(4, 64) > 4 * (1 + eps) / (3 - eps)
    assert all(mass(q, 64) > 4 * (1 + eps) / (3 - eps) for q in (5, 6, 7))
    print("q>=4,k=4 margins PASS")
    for r, d, qs in (
        (3, 1, range(3, 7)),
        (6, 2, range(2, 7)),
        (8, 4, range(2, 7)),
        (9, 3, range(2, 7)),
    ):
        units = [a for a in range(1, r) if gcd(a, r) == 1]
        delta = F(
            sum(
                gcd(a - 1, r) in range(1, d + 1) and d % gcd(a - 1, r) == 0
                for a in units
            ),
            len(units),
        )
        assert delta == {3: F(1, 2), 6: F(1, 2), 8: F(3, 4), 9: F(5, 6)}[r]
        lower = delta * min(mass(q, 64) for q in qs) / d
        upper = (1 + eps) * (1 - delta) / (r - (d + 1) * (1 + eps))
        assert lower > upper
        print("degree", r, "margin >", (lower - upper) * 1000000 // 1, "/1000000")
    for ell in (5, 7, 11, 13):
        assert F(ell - 2, 2 * (ell - 1)) > (1 + eps) / (ell - 1 - eps)
    assert F(1, 4) > (1 + eps) / (16 - eps)
    odd6 = sum((F(j % 6, j * (j + 1)) for j in range(1, 12, 2)), F(0))
    assert odd6 == F(9293, 9240)
    assert odd6 > 1 + eps
    print("doubled q=6 margin", odd6 - 1 - eps)
    print("PASS")


if __name__ == "__main__":
    main()
