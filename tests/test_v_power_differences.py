"""Independent small-input and non-factorial tests for the cubic sieve."""

import runpy
from math import isqrt
from pathlib import Path

CODE = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/v_power_differences.py")
)


def test_gap_search() -> None:
    """Exercise two nonempty branches and the single-candidate case at n=78."""
    assert CODE["survey"](163) == ({78: 1, 163: 1388}, set())


def test_synthetic_cubes() -> None:
    """Keep actual solutions of both signs, including all gcd and 3-adic choices."""
    seen = set()
    for x in range(1, 60):
        for y in range(1 - x, x + 1):
            n = x**3 + y**3
            if y == 0 or n % 9:
                continue
            a, q = x + y, x * x - x * y + y * y
            es: dict[int, int] = {}
            r = n
            for p in range(2, isqrt(n) + 1):
                while r % p == 0:
                    es[p] = es.get(p, 0) + 1
                    r //= p
            if r > 1:
                es[r] = 1
            d = 1
            for p in es:
                z = 3 * q
                while z % p == 0:
                    z //= p
                    d *= p
                    if z % p == 0:
                        z //= p
                        d //= p
            assert d in CODE["rows"](es)
            assert d in CODE["columns"](es)
            assert a in CODE["gaps"](es, d, n)
            assert q in CODE["cofactors"](es, d, n)
            assert CODE["recover"](a, n) == CODE["solve"](q, n) == (x, y)
            seen.add((y < 0, d == 1))
    assert len(seen) == 4
