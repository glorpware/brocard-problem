"""Exact scalar checks and small-range regression for A6.30--A6.33."""

import argparse
import subprocess
from fractions import Fraction as Q
from math import factorial, isqrt, prod
from pathlib import Path

SCALE = 64
S = Q(1, 625)
BANDS = (
    (1, 3, Q(1, 2), Q(621, 625), 4, 6),
    (2, 4, Q(213, 625), Q(617, 1250), 12, 7),
    (3, 5, Q(262, 875), Q(203, 625), 19, 9),
)
H = 2**26
C = 2**12
T0 = 95_000


def constants() -> None:
    """Check every rational margin, not the analytic theorem application."""
    for r, d, a, b, hi, c in BANDS:
        D = 2**d
        assert Q(1, r + 1) <= a < b < Q(1, r)
        assert 1 - r * b >= S * (D // 2)
        assert a * (1 + Q(d, 2)) - 1 >= S * (D - 2)
        assert a / D >= S
        assert a / 4 >= S
        assert d + 1 + Q(d, 2) <= c
        for j in range(1, r + 1):
            v = prod(range(j, j + d))
            # Exact coefficients relative to A*M^(-d).
            retention = Q(1) if r == 1 else Q(1, 2)
            expansion = Q(1) if r == 1 else Q(3, 2)
            low_i = Q(v, 2 ** (j + d + 1)) * retention
            low_ii = Q(v * j, 2 ** (3 * j + d + 2)) * retention
            high_i = Q(v, 2) * expansion
            high_ii = Q(v * j * 4**j, 2) * expansion
            assert min(low_i, low_ii) >= Q(1, 64)
            assert max(high_i, high_ii) <= 2**hi
        # First, second, third derivative-estimate terms respectively.
        assert 11 ** (D // 2) * 2 ** (hi + 6 + 2) < C ** (D // 2)
        assert 11 ** (D - 2) * 2 ** (2 * hi + 6 + c + 26) < C ** (D - 2)
        assert 11 ** (D // 2) * 2**6 < C ** (D // 2)
        assert 1 - Q(2 * d, D) > 0
    assert Q(504, 4096) < Q(1, 2)
    assert 32**4 * 2 < 40**4
    assert 40 + 12 * C < 2**16
    assert 2**13 + 6 * C + 8 < 2**16
    assert 3 + 2 * 26 * Q(7, 10) < 40
    assert 4 * 40**3 < 2**18
    delta = Q(1, 4096)
    eps = 2 / (delta * H)
    assert eps == Q(1, 8192)
    assert 3 * eps + 3 * eps**2 + eps**3 <= 4 * eps
    assert 16 * eps == Q(1, 512)
    mean = Q(1, 2) - 3 * delta - 16 * eps
    assert mean == Q(2037, 4096)
    width = sum((b - a for _, _, a, b, _, _ in BANDS), Q())
    assert width == Q(2939, 4375)
    gamma = mean * Q(999, 1000) * width
    assert gamma == Q(854393751, 2560000000)
    assert gamma - Q(1, 3) == Q(3181253, 7680000000)
    assert (gamma - Q(1, 3)) * T0 > 11
    assert T0 + 1 < 2**17
    assert (37 + 4 * 17) * Q(7, 10) < Q(T0, 1250)
    assert Q(4, T0 + 1) < Q(1, 1250)
    assert Q(262, 875) * T0 - 1 > 38
    assert Q(56, 81) > Q(69, 100)
    assert 140000 * Q(69, 100) > T0
    print("gamma", gamma, "margin", gamma - Q(1, 3))
    print("rational checks passed for log n >= 95000; n >= 2^140000 suffices")


def direct_blocks(n: int) -> list[tuple[int, int]]:
    """Strip exact factorial blocks by trial division; neither scan uses this."""
    f = factorial(n)
    result = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        e = 0
        while f % p == 0:
            f //= p
            e += 1
        result.append((p, e))
    assert f == 1
    return result


def direct_flag(n: int) -> bool:
    """Replay the conservative weighted inequality and check exact products."""
    e3 = 0
    low, high = 4 * SCALE, 0
    M = 1
    for p, e in direct_blocks(n):
        if p == 2:
            a = e
        elif p == 3:
            e3 = e
            a = 0 if e < 3 else (1 if e % 2 else e - 2)
        else:
            a = e if e % 2 else 0
        w = (p**SCALE).bit_length() - 1
        low += 3 * a * w
        high += e * (w + 1)
        M *= p**a
    if low >= high:
        assert factorial(n) <= 16 * M**3
    return e3 >= 3 and low < high


def compare_small(binary: Path) -> None:
    """Check the cumulative candidate list at every endpoint through 500."""
    hits = []
    for n in range(4, 501):
        if direct_flag(n):
            hits.append(n)
        out = subprocess.run(
            [str(binary.resolve()), str(n)], check=True, text=True, capture_output=True
        ).stdout.splitlines()
        assert out[-2:] == [
            f"range 4 {n}",
            f"survivors {len(hits)}:" + "".join(f" {x}" for x in hits),
        ], (n, out, hits)
    print("497 direct exact-factorial cumulative checks passed")


def main() -> None:
    """Check the scalar certificate and optionally compare against the C++ scan."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path)
    args = parser.parse_args()
    constants()
    if args.binary:
        compare_small(args.binary)


if __name__ == "__main__":
    main()
