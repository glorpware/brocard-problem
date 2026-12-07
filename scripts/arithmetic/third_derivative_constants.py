"""Rational margins for the third-derivative cubic exclusion argument."""

from fractions import Fraction as Q


def check() -> None:
    """Check scalar constants, not the analytic theorem application."""
    a2, b2, a1, b1 = (Q(j, 100) for j in (41, 49, 51, 96))
    assert Q(1, 3) < a2 < b2 < Q(1, 2) < a1 < b1 < 1
    width = b2 - a2 + b1 - a1
    assert width == Q(53, 100)
    assert 1 / b1 - 1 >= Q(1, 25)
    assert 1 / b2 - 2 >= Q(1, 25)
    assert 1 / a2 - 1 < Q(29, 20)
    assert 1 / a2 < 3
    assert Q(3, 2) - Q(29, 20) == Q(1, 20)
    s = Q(1, 200)
    rho = s / 2
    assert Q(1, 25) - Q(1, 50) == Q(1, 50)
    assert min(Q(1, 8), Q(1, 120), Q(1, 200)) == s
    assert a2 * rho > Q(1, 1000)
    # The coefficient estimates are compared after clearing powers.
    assert 11**4 * 2**19 < 2**40
    assert 11**6 * 2**34 < 2**60
    assert 44 < 2**10
    h = 2**24
    delta = Q(1, 2**10)
    eps = 2 / (delta * h)
    assert 18 * eps < Q(1, 256)
    assert 6 * 9 * 16 * 2**26 < 2**36
    gamma = (Q(2, 3) - Q(1, 128)) * Q(49, 100) * width
    assert gamma == Q(657041, 3840000)
    assert gamma - Q(1, 6) == Q(17041, 3840000) > Q(1, 256)
    t0 = 2**17
    assert Q(t0, 256) > 45
    # log(2)<7/10, log(t0+1)<12; the latter also follows from
    # t0+1 < 2**17*(1+1/1000) and log(1+x)<=x.
    assert Q(17) * Q(7, 10) + Q(1, 1000) < 12
    assert Q(t0 + 1, t0) < 1 + Q(1, 1000)
    assert 108 * Q(7, 10) + 4 * 12 < Q(t0, 1000)
    assert Q(4, t0 + 1) < Q(1, 1000)
    assert a2 * t0 - 1 > 32
    print("gamma", gamma, "margin", gamma - Q(1, 6))
    print("cutoff n >= 2^(2^18); rational margins pass")


if __name__ == "__main__":
    check()
