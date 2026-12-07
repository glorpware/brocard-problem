"""Direct small-index and exact residual checks for the cubic C++ scans."""

import argparse
import subprocess
from math import factorial, isqrt
from pathlib import Path

SCALE = 64
JOINT = (15, 26, 40, 41, 160, 282, 283, 346, 347)


def prime_blocks(n: int) -> list[tuple[int, int]]:
    """Strip prime powers from the exact integer n!/4 using trial division."""
    remaining = factorial(n) // 4
    blocks: list[tuple[int, int]] = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        e = 0
        while remaining % p == 0:
            remaining //= p
            e += 1
        if e:
            blocks.append((p, e))
    if remaining != 1:
        raise RuntimeError("factorial prime blocks incomplete")
    return blocks


def direct_flags(n: int) -> tuple[bool, bool]:
    """Compute the two integer log inequalities by direct factorization."""
    lower = upper = cube = forced = 0
    for p, e in prime_blocks(n):
        w = (p**SCALE).bit_length() - 1
        lower += e * w
        upper += e * (w + 1)
        if e % 3 == 0:
            cube += e * (w + 1)
        elif p % 3 == 2:
            forced += e * w
    return 2 * cube + SCALE >= lower, 6 * forced <= upper + 7 * SCALE


def compare_small(binary: Path) -> None:
    """Compare cumulative survivor counts and joint lists at every 4..500."""
    cubes: list[int] = []
    linear: list[int] = []
    joint: list[int] = []
    for n in range(4, 501):
        c, d = direct_flags(n)
        if c:
            cubes.append(n)
        if d:
            linear.append(n)
        if c and d:
            joint.append(n)
        expected = [
            f"range 4 {n}",
            f"cube {len(cubes)} max {max(cubes, default=0)}",
            f"linear {len(linear)}",
            f"both {len(joint)}:" + "".join(f" {j}" for j in joint),
        ]
        out = subprocess.run(
            [str(binary.resolve()), str(n)], check=True, capture_output=True, text=True
        ).stdout.splitlines()
        if out[-4:] != expected:
            raise RuntimeError(f"direct check disagrees at {n}: {out}")
    print("497 direct cumulative checks passed")


def residuals(indices: tuple[int, ...]) -> tuple[list[int], list[int]]:
    """Use exact square roots and separately enumerate cubic unitary divisors."""
    brown: list[int] = []
    cubic: list[int] = []
    for n in indices:
        f = factorial(n)
        if isqrt(f + 1) ** 2 == f + 1:
            brown.append(n)
        candidates = [1]
        for p, e in prime_blocks(n):
            if e % 3 == 0:
                candidates += [c * p**e for c in candidates]
        if any(c * (c + 1) == f // 4 or c * (c - 1) == f // 4 for c in candidates):
            cubic.append(n)
    return brown, cubic


def main() -> None:
    """Reproduce the small-range regressions and nine residual checks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    compare_small(args.binary)
    brown, cubic = residuals(JOINT)
    print("residual Brown indices", brown)
    print("residual cubic indices", cubic)
    if brown or cubic:
        raise RuntimeError("unexpected residual hit")


if __name__ == "__main__":
    main()
