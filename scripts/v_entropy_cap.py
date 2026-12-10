"""Tighter rational bracket for the scalar entropy/radical cap."""

# --- Imports --- #
from fractions import Fraction as Q
from itertools import pairwise
from math import floor

from v_entropy_radical import entropy

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

SCALE = 1 << 64


# --- Helpers --- #


################################################################
def bounds_x(u: list[Q], jmax: int) -> tuple[Q, Q]:
    """Fixed-point enclosures of omitted lengths on the x axis."""
    edges = {Q(1, j) for j in range(1, jmax + 1)}
    for t in set(u):
        edges.update(t / j for j in range(1, floor(t * jmax) + 1))
    lower = upper = 0
    for a, b in pairwise(sorted(edges)):
        m = (a + b) / 2
        if floor(1 / m) == sum(floor(t / m) for t in u):
            value = (b - a) * SCALE
            lower += floor(value)
            upper += -floor(-value)
    return Q(lower, SCALE), Q(upper, SCALE)


################################################################
def bounds_y(u: list[Q], jmax: int) -> tuple[Q, Q]:
    """Independent quotient-cell calculation, with reciprocal lengths."""
    lower = upper = 0
    for k in range(1, jmax):
        edges = {Q(k), Q(k + 1)}
        for t in set(u):
            if t:
                for j in range(floor(k * t) + 1, floor((k + 1) * t) + 1):
                    if k < j / t < k + 1:
                        edges.add(j / t)
        for a, b in pairwise(sorted(edges)):
            if k == sum(floor(t * (a + b) / 2) for t in u):
                value = (1 / a - 1 / b) * SCALE
                lower += floor(value)
                upper += -floor(-value)
    return Q(lower, SCALE), Q(upper, SCALE)


# --- Verification --- #


################################################################
def verify() -> None:
    """Certify four lower-cap endpoints and a counterexample below 1/7."""
    c = Q(1427045, 10000000)
    for b in (Q(1, 8), Q(2, 15), Q(3, 22), c):
        hlo, _ = entropy([c] * 6 + [b, 1 - 6 * c - b])
        saved = sum((max(Q(), b / j - Q(1, 7 * j + 1)) for j in range(1, 4)), Q())
        assert hlo / 2 + saved - 1 > Q(1, 1000000)
    u = [Q(2855, 20000)] * 6 + [Q(2668, 20000), Q(202, 20000)]
    jmax = 65536
    x = bounds_x(u, jmax)
    y = bounds_y(u, jmax)
    assert max(x[0], y[0]) <= min(x[1], y[1])
    _, hhi = entropy(u)
    margin = 1 - max(x[1], y[1]) - Q(1, jmax) - hhi / 2
    assert margin > Q(1, 100000)
    print("lower cap 0.1427045: four endpoint margins > 1e-6")
    print("counterexample cap 0.14275: lambda-H/2 >", float(margin))


# --- Entry point --- #
if __name__ == "__main__":
    verify()
