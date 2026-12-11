#!/usr/bin/env python3
"""Exact trace equation test for fixed Wilson offsets.
Two independent integer methods: cube bracketing and monotone trace search.
For d>=2, the trace target is T=-4*(-1)^d*(d-1)!-2.
The Kummer-rank proof and the special d=3 case are in the research note.
"""

# --- Imports --- #
import argparse
import hashlib
from math import factorial


# --- Arithmetic checks --- #
################################################################
def trace(w: int) -> int:
    """Evaluate the cubic trace polynomial."""
    return w**3 - 3 * w


################################################################
def cube_ceil(x: int) -> int:
    """Find the least integer whose cube reaches x."""
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**3 >= x:
            hi = m
        else:
            lo = m
    return hi


################################################################
def method_a(T: int) -> int | None:
    # For |w|>=2, (|w|-1)^3 < |w|^3-3|w| < |w|^3.
    """Invert the trace using a cube bound."""
    v = cube_ceil(abs(T))
    w = v if T > 0 else -v
    return w if trace(w) == T else None


################################################################
def method_b(T: int) -> int | None:
    # Search the strictly increasing cubic on positive integers w>=2.
    """Invert the trace by bisection."""
    x = abs(T)
    lo, hi = 2, 2
    while trace(hi) < x:
        hi *= 2
    while lo < hi:
        m = (lo + hi) // 2
        if trace(m) < x:
            lo = m + 1
        else:
            hi = m
    return (lo if T > 0 else -lo) if trace(lo) == x else None


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare both tests on traces and adjacent integers."""
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--limit", type=int, default=2048)
    limit = p.parse_args().limit
    assert limit >= 4
    A = 1
    rows = []
    hits = []
    for d in range(2, limit + 1):
        A *= d - 1
        T = -4 * ((-1) ** d) * A - 2
        # Independent factorial for the second path.
        U = -4 * ((-1) ** d) * factorial(d - 1) - 2
        assert T == U
        assert abs(T) >= 6
        a = method_a(T)
        b = method_b(U)
        assert a == b
        if a is not None:
            hits.append((d, a))
        rows.append(f"{d},{a if a is not None else '-'}\n")
    print(
        f"offsets 2..{limit}; {len(rows)} exact comparisons; integer trace hits {hits}"
    )
    print("row_sha256", hashlib.sha256("".join(rows).encode()).hexdigest())
    # Regression: monotone trace and exact negative branch, including nearby targets.
    for w in range(-100, 101):
        if abs(w) < 3:
            continue
        assert method_a(trace(w)) == method_b(trace(w)) == w
        for h in (-1, 1):
            assert method_a(trace(w) + h) == method_b(trace(w) + h) is None
    print("588 trace/neighbor controls passed")


if __name__ == "__main__":
    main()
