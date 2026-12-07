"""Exact small-case tests of the cubic unit-capacity refinement."""

import runpy
from math import factorial
from pathlib import Path
from typing import Any


def load_script() -> dict[str, Any]:
    """Load the standalone experiment, including when run outside the repository."""
    path = Path(__file__).resolve().parents[1] / "scripts/arithmetic/cubic_units.py"
    if not path.is_file():
        path = Path(__file__).with_name("cubic_units.py")
    return runpy.run_path(str(path))


script = load_script()


def test_factorial_units() -> None:
    """The digit recursion matches exact factorial division."""
    for n in range(4, 501):
        target = factorial(n) // 4
        for p in script["primes"](n):
            exponent, unit = script["strip"](target, p)
            assert exponent == script["valuation"](n, p)
            assert script["digit_unit"](n, p) == unit % (9 if p == 3 else p)


def test_capacity_agreement() -> None:
    """Both complete small-range capacity scans agree."""
    old, new = script["scan"](500)
    assert len(old) == 45
    assert new == [34, 40, 41, 347]


def test_both_orientations() -> None:
    """Both orientations have the claimed prime-free cube residue."""
    for u in range(2, 201):
        for sign in (-1, 1):
            target = u**3 * (u**3 + sign)
            for p in script["primes"](u):
                if u % p:
                    continue
                exponent, unit = script["strip"](target, p)
                root_exponent, root_unit = script["strip"](u, p)
                assert exponent == 3 * root_exponent
                assert unit % p**3 == (sign * root_unit) ** 3 % p**3
