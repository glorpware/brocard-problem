"""Exact pointwise necessary-condition scan for cubic normalized Brown neighbors."""

import argparse
from array import array
from math import factorial, isqrt

SCALE = 64


def scan(limit: int) -> tuple[list[int], list[int], list[int]]:
    """Return indices surviving the cube bound, linear bound, and both."""
    if limit < 4:
        return [], [], []
    spf = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for k in range(p * p, limit + 1, p):
                if spf[k] == k:
                    spf[k] = p
    lo = {p: (p**SCALE).bit_length() - 1 for p in range(2, limit + 1) if spf[p] == p}
    exps = array("I", [0]) * (limit + 1)
    lower = upper = cube = forced = 0
    cube_pass: list[int] = []
    linear_pass: list[int] = []
    both: list[int] = []
    for n in range(2, limit + 1):
        k = n
        while k > 1:
            p = spf[k]
            d = 0
            while k % p == 0:
                k //= p
                d += 1
            old = exps[p]
            new = old + d
            exps[p] = new
            # n!/4: subtract two from the 2-adic valuation starting at 4.
            if p == 2 and n >= 4:
                new -= 2
                if n > 4:
                    old -= 2
            delta = new - old
            lw = lo[p]
            h = lw + 1
            lower += delta * lw
            upper += delta * h
            cube += (new if new % 3 == 0 else 0) * h
            cube -= (old if old % 3 == 0 else 0) * h
            if p % 3 == 2:
                forced += (new if new % 3 else 0) * lw
                forced -= (old if old % 3 else 0) * lw
        if n < 4:
            continue
        cpass = 2 * cube + SCALE >= lower
        fpass = 6 * forced <= upper + 7 * SCALE
        if cpass:
            cube_pass.append(n)
        if fpass:
            linear_pass.append(n)
        if cpass and fpass:
            both.append(n)
    return cube_pass, linear_pass, both


def residual_brown(indices: list[int]) -> list[int]:
    """Check residual indices for any Brown solution by exact square roots."""
    hits = []
    for n in indices:
        value = factorial(n) + 1
        if isqrt(value) ** 2 == value:
            hits.append(n)
    return hits


def main() -> None:
    """Run the pointwise certificate and direct residual square tests."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    cube, linear, both = scan(args.limit)
    print("cube", len(cube))
    print("linear", len(linear))
    print("both", len(both), both)
    print("residual Brown indices", residual_brown(both))


if __name__ == "__main__":
    main()
