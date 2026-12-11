#!/usr/bin/env python3
"""Exact scalar certificate for the proposed A8 refined analytic cutoff.
This verifies rational inequalities, not the analytic prime-sum proof.
Method A: log(2) range reduction and Taylor lower bound for exp.
Method B: integer range reduction x/m<=1 and a separate Taylor product.
"""

# --- Imports --- #
from collections.abc import Callable
from fractions import Fraction as Q
from math import factorial

# --- Configuration --- #
T = 5500
H = 2**19
delta = Q(1, 1024)
epsilon = Q(1, 90000)
bands = ((Q(1, 2), Q(955, 1000), 1), (Q(428, 1000), Q(480, 1000), 2))
A, B, C = 48, 640, 27
log2_upper = Q(693148, 1000000)


# --- Arithmetic checks --- #
################################################################
def exp_upper_a(x: Q) -> Q:
    """Upper bound for exp(-x) by log(2) reduction."""
    assert x >= 0
    k = x // log2_upper
    r = x - k * log2_upper
    return Q(1, 2**k) / sum(r**i / factorial(i) for i in range(9))


################################################################
def exp_upper_b(x: Q) -> Q:
    """Independent upper bound, using integer splitting."""
    assert x >= 0
    if x == 0:
        return Q(1)
    m = (x.numerator + x.denominator - 1) // x.denominator
    r = x / m
    # Round up the inverse partial sum to a dyadic grid before powering.
    s = Q(1) / sum((r**i / factorial(i) for i in range(13)), Q(0))
    scale = 2**40
    num = (s.numerator * scale + s.denominator - 1) // s.denominator
    return Q(num, scale) ** m


################################################################
def constants() -> Q:
    """Verify the fixed bounds and return the error allowance."""
    s = 2 * sum(Q(1, 3) ** (2 * i + 1) / (2 * i + 1) for i in range(10))
    tail = 2 * Q(1, 3) ** 21 / (21 * (1 - Q(1, 9)))
    assert Q(2, 3) < s < s + tail < log2_upper < Q(7, 10)
    for j, lower, L in ((1, Q(1, 32), Q(3)), (2, Q(1, 4), Q(16))):
        assert Q(A, 11) ** 4 >= 2 * L / lower
        assert Q(B, 11) ** 6 >= L**2 / lower * 2 ** (j + 3) * H
        assert Q(C, 11) ** 4 >= 1 / lower
    assert A <= 7**2
    assert B <= 26**2
    assert Q(8, 3) * C <= 9**2
    assert 2**2 >= 3
    assert Q(6) ** 2 > 32
    assert Q(1, 3) + Q(2, 3) * (1 + 19 * Q(7, 10)) < 11
    eps = Q(2) / (9 * delta * H)
    assert eps <= Q(1, 6)
    assert bands[0][1] > bands[1][1]
    for a, b, r in bands:
        assert Q(1, r + 1) <= a < b < Q(1, r)
        assert a * T > Q(7, 10) * (1 + 7 + 19)  # P>=128H
        assert a * T > 18  # n^a>=10^6
        assert Q(24, 1000) <= epsilon * a * T
    return eps


################################################################
def terms(a: Q, b: Q, j: int) -> tuple[tuple[int, Q], ...]:
    """List coefficient and decay pairs for a band."""
    s1 = a / 8
    s2 = (a * (j + Q(3, 2)) - 1) / 6
    s3 = (1 - j * b) / 4
    return (
        (6 * A, s1),
        (6 * B, s2),
        (6 * C, s3),
        (6, a / 8),
        (21, s1 / 2),
        (78, s2 / 2),
        (27, s3 / 2),
        (6, a / 2),
    )


################################################################
def margin(exp_upper: Callable[[Q], Q]) -> Q:
    """Bound the remaining slack with the chosen exponential estimate."""
    eps = constants()
    c1 = Q(2, 3) - 2 * delta - 2 * eps
    c2 = Q(2, 3) - 4 * delta - 13 * eps
    assert 0 < c1 < 1
    assert 0 < c2 < 1
    total = Q(0)
    for (a, b, r), c in zip(bands, (c1, c2), strict=False):
        total += c * ((Q(1, 2) - epsilon) * (b - a) - 2 * epsilon / T)
        for j in range(1, r + 1):
            norm = 726 if r == 2 and j == 1 else 22
            coeff = (Q(3, 2) * (b - a) + Q(2, T)) * (b * T + 1) ** 2
            for u, s in terms(a, b, j):
                assert s * T >= 2  # monotonic normalized mode bound
                total -= norm * coeff * u * exp_upper(s * T)
    total -= Q(2, T) * exp_upper((1 - bands[0][1]) * T)
    return total - Q(1, 6) - Q(1, T)


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare the two rational certificates."""
    for name, method in (
        ("log2-Taylor", exp_upper_a),
        ("integer-split Taylor", exp_upper_b),
    ):
        m = margin(method)
        # Print integer lower bound on 10^9 times margin, not floating-point.
        assert m > Q(1, 10000)
        print(name, "floor(1e9*margin)=", m * 10**9 // 1)
    print("PASS: proposed t>=5500 scalar margin >1/10000 in both methods")


if __name__ == "__main__":
    main()
