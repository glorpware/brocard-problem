"""Explore exact centered-product coefficients and finite differences."""

# --- Imports --- #
import itertools
from collections.abc import Iterator, Sequence
from fractions import Fraction as F
from math import gcd, lcm
from typing import overload

# --- Helpers --- #


################################################################
@overload
def mul(a: Sequence[int], b: Sequence[int]) -> list[int]: ...


################################################################
@overload
def mul(a: Sequence[int | F], b: Sequence[int | F]) -> Sequence[int | F]: ...


################################################################
def mul(a: Sequence[int | F], b: Sequence[int | F]) -> Sequence[int | F]:
    """Multiply polynomials stored in ascending coefficient order."""
    c: list[int | F] = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


################################################################
def coeff(k: int) -> tuple[int, list[int], list[int]]:
    """Return the common denominator, scaled square-root part and residual."""
    p = [1]
    for i in range(k):
        p = mul(p, [i, 1])
    p[0] += 1
    q = [F(1)]
    m = k // 2
    for j in range(1, m + 1):
        q.append((p[-1 - j] - sum(q[i] * q[j - i] for i in range(1, j))) / F(2))
    d = lcm(*(x.denominator for x in q))
    z = [int(x * d) for x in q[::-1]]
    b = [u - d * d * v for u, v in zip(mul(z, z), p, strict=False)]
    while b and b[-1] == 0:
        b.pop()
    return d, z, b


################################################################
def ev(p: Sequence[int], a: int) -> int:
    """Evaluate the polynomial by Horner's rule."""
    y = 0
    for c in p[::-1]:
        y = y * a + c
    return y


################################################################
def v2(x: int) -> int:
    """Return the binary valuation, with a large sentinel for zero."""
    return (x & -x).bit_length() - 1 if x else 100000


################################################################
def delta(vals: list[int]) -> Iterator[int]:
    """Yield the initial entry at each order of forward differences."""
    while vals:
        yield vals[0]
        vals = [b - a for a, b in itertools.pairwise(vals)]


# --- Entry point --- #
if __name__ == "__main__":
    for k in (8, 16, 24, 32, 40, 48, 56, 64, 96, 128, 256):
        d, z, b = coeff(k)
        m = k // 2
        vs = [ev(z, a) for a in range(m + 1)]
        fd = gcd(*vs)
        print(
            k,
            v2(fd),
            "vs",
            [v2(x) for x in vs[:20]],
            "delta",
            [v2(x) for x in delta(vs)][:32],
            flush=True,
        )
