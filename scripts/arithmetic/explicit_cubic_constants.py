"""Exact scalar checks for the explicit two-band cutoff derivation."""

from fractions import Fraction as Q
from math import factorial


def check() -> None:
    """Check rational inequalities; this does not verify the analytic estimates."""
    d = 12
    h = 2**24
    delta = Q(1, 2**10)
    eps = 2 / (delta * h)
    s = Q(1, 2**17)
    rho = s / 2
    width = Q(15 - 11 + 31 - 17, 32)
    mean = Q(2, 3) - Q(1, 128)
    gamma = mean * Q(49, 100) * width
    t0 = 2**29
    assert factorial(d + 1) < 2**33
    assert 104 * h < 256 * h // 2
    assert eps == Q(1, 2**13)
    assert 18 * eps < Q(1, 256)
    assert 4 * delta == Q(1, 256)
    assert width == Q(9, 16)
    assert Q(11, 32) * rho > Q(1, 2**20)
    assert Q(1, 8192) > s
    assert Q(1, 4094) > s
    assert gamma == Q(37191, 204800)
    assert gamma - Q(17, 96) == Q(2773, 614400) > Q(1, 256)
    assert Q(1, 256) * t0 > 44
    # ln(2)<1, ln(t0+1)<30, t0/2^20=512, H=2^24.
    assert t0 // 2**20 > 50 + 4 * 24 + 4 * 30
    assert Q(4, t0) < Q(1, 2**20)
    assert Q(11, 32) * t0 - 1 > 32
    print("gamma", gamma, "margin", gamma - Q(17, 96))
    print("cutoff n >= 2^(2^30); rational margins pass")


if __name__ == "__main__":
    check()
