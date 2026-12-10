"""Exact rational certificates for the entropy/radical threshold in V3."""

# --- Imports --- #
from fractions import Fraction as Q
from itertools import pairwise
from math import floor

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")


# --- Helpers --- #


################################################################
def log_unit(x: Q, terms: int = 32) -> tuple[Q, Q]:
    """Bound log(x) for 1 <= x <= 2 by an atanh series and its tail."""
    if not 1 <= x <= 2:
        raise ValueError("argument outside [1,2]")
    z = (x - 1) / (x + 1)
    lo = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q())
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lo, lo + tail


################################################################
def log_bounds(x: Q) -> tuple[Q, Q]:
    """Bound log(x) for x >= 1 by scaling into [1,2]."""
    if x < 1:
        raise ValueError("argument below one")
    k = 0
    while x > 2:
        x /= 2
        k += 1
    a, b = log_unit(x)
    c, d = log_unit(Q(2))
    return a + k * c, b + k * d


################################################################
def entropy(u: list[Q]) -> tuple[Q, Q]:
    """Enclose Shannon entropy exactly."""
    lo = hi = Q()
    for t in u:
        if t:
            a, b = log_bounds(1 / t)
            lo += t * a
            hi += t * b
    return lo, hi


################################################################
def omitted_x(u: list[Q], jmax: int) -> Q:
    """Exact length of zero-valuation intervals above 1/jmax in x-space."""
    if sum(u) != 1:
        raise ValueError("proportions must sum to one")
    edges = {Q(1, j) for j in range(1, jmax + 1)}
    for t in set(u):
        edges.update(t / j for j in range(1, floor(t * jmax) + 1))
    ordered = sorted(edges)
    total = Q()
    for a, b in pairwise(ordered):
        mid = (a + b) / 2
        if floor(1 / mid) == sum(floor(t / mid) for t in u):
            total += b - a
    return total


################################################################
def omitted_y(u: list[Q], jmax: int) -> Q:
    """Independent exact calculation on successive integer quotient bands."""
    total = Q()
    for k in range(1, jmax):
        edges = {Q(k), Q(k + 1)}
        for t in set(u):
            if t:
                for j in range(floor(k * t) + 1, floor((k + 1) * t) + 1):
                    if k < j / t < k + 1:
                        edges.add(j / t)
        ordered = sorted(edges)
        for a, b in pairwise(ordered):
            mid = (a + b) / 2
            if k == sum(floor(t * mid) for t in u):
                total += 1 / a - 1 / b
    return total


################################################################
def certificates() -> None:
    """Prove the new cap and disprove the proposed cap-1/7 radical margin."""
    cap_lo, cap_hi = entropy([Q(7, 50)] * 7 + [Q(1, 50)])
    assert Q(2005, 1000) < cap_lo <= cap_hi < Q(2006, 1000)
    c = Q(1427, 10000)
    endpoints = [Q(1, 8), Q(2, 15), Q(3, 22), c]
    for b in endpoints:
        hlo, _ = entropy([c] * 6 + [b, 1 - 6 * c - b])
        saved = sum((max(Q(), b / j - Q(1, 7 * j + 1)) for j in range(1, 4)), Q())
        assert hlo / 2 - 1 + saved > Q(1, 30000)
    print("three zero bands: uniform margin exceeds 1/30000 at all four endpoints")
    u = [Q(1, 7)] * 6 + [Q(93, 700), Q(1, 100)]
    jmax = 4096
    a = omitted_x(u, jmax)
    b = omitted_y(u, jmax)
    assert a == b
    hlo, hhi = entropy(u)
    # The uncomputed interval has length 1/jmax; include it in the worst case.
    lower_margin = 1 - a - Q(1, jmax) - hhi / 2
    assert lower_margin > Q(7, 10000)
    print("cap entropy in (2.005, 2.006)")
    print("counterexample omitted length above 1/4096:", float(a))
    print("counterexample entropy:", float(hlo), float(hhi))
    print("certified lower bound on lambda - H/2:", float(lower_margin))


################################################################
def cubic_mass() -> None:
    """Certify strict rational lower bounds for the asymptotic cubic margins."""
    jmax = 1000
    a = sum((Q(1, j * (j + 1)) for j in range(2, jmax + 1, 3)), Q())
    thresholds = {0: 12, 1: 4, 2: 8}
    b = sum(
        (Q(1, j * (j + 1)) for j in range(1, jmax + 1) if j >= thresholds[j % 3]), Q()
    )
    margin = (a - b - Q(1, jmax + 1)) / 2
    assert a > Q(24, 100)
    assert margin > Q(32, 1000)
    print("cubic fourth-power mass margin lower bound:", float(margin))


# --- Entry point --- #
if __name__ == "__main__":
    certificates()
    cubic_mass()
