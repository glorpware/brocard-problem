"""Exact scalar checks for the pair-averaged third-derivative cubic argument."""

from fractions import Fraction as Q


def check() -> None:
    """Verify the band, derivative, Fourier and final scalar estimates."""
    low2, high2 = Q(17, 40), Q(12, 25)
    low1, high1 = Q(1, 2), Q(24, 25)
    assert Q(1, 3) < low2 < high2 < low1 < high1 < 1
    width = high2 - low2 + high1 - low1
    assert width == Q(103, 200)
    assert min(1 - high1, 1 - 2 * high2) == Q(1, 25)
    assert low2 * Q(5, 2) - 1 == Q(1, 16)
    assert min(low2 / 8, Q(1, 96), Q(1, 100)) == Q(1, 100)

    h, c0 = 2**24, 2**18
    assert 11**4 * 2**20 * h < c0**4
    assert 11**6 * 2**34 * h**2 < c0**6
    assert c0 > 44
    assert c0 > 5 * 4
    assert 32**4 * 2 < 40**4
    assert low2 / 4 > Q(1, 100)
    assert 40 + 12 * c0 < (2**11) ** 2
    prime_constant = 2**21
    assert 2**16 + 6 * c0 + 8 < prime_constant
    assert 3 + 48 * Q(7, 10) < 40
    assert 6 * 40**2 < 2**14
    assert 8 * prime_constant * 2**14 == 2**38

    start = 13500
    assert start + 1 < 2**14
    assert (38 + 4 * 14) * Q(7, 10) < Q(start, 200)
    assert Q(4, start + 1) < Q(1, 200)
    assert low2 * start > 32
    assert Q(6, 1000) + Q(12, 16) < 1
    gamma = (Q(2, 3) - Q(1, 128)) * Q(497, 1000) * width
    assert gamma == Q(12951323, 76800000)
    margin = gamma - Q(1, 6)
    assert margin == Q(50441, 25600000) > Q(1, 1024)
    assert Q(start, 1024) > 7
    assert Q(2, 3) + Q(2, 81) > Q(27, 40)
    assert 20000 * Q(27, 40) == start
    print("gamma", gamma, "margin", margin)
    print("rational checks passed for log(n) >= 13500 and n >= 2^20000")


if __name__ == "__main__":
    check()
