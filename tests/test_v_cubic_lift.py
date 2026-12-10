"""Check the second character system on signed cubes and factorials."""

import runpy
from math import gcd, isqrt
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
A = runpy.run_path(str(SCRIPTS / "v_cubic_lift.py"))
B = runpy.run_path(str(SCRIPTS / "v_cubic_second.py"))


def test_signed_examples() -> None:
    """Check admissibility on actual sums and differences, including even gcd."""
    seen = set()
    for x in range(1, 100):
        for y in range(1 - x, x + 1):
            q = x * x - x * y + y * y
            w = isqrt(q // 3)
            if not y or 3 * w**2 != q:
                continue
            g = gcd(x, y)
            z = w // g
            n = x**3 + y**3
            a = x + y
            es: dict[int, int] = {}
            d = 1
            for p in B["_factor"](n):
                es[p] = es.get(p, 0) + 1
            for p, e in es.items():
                i = 0
                while a % p == 0:
                    i += 1
                    a //= p
                bit = 0
                while z % p == 0:
                    bit ^= 1
                    z //= p
                if bit:
                    d *= p
                assert i in A["powers"](p, e, bool(bit))
                assert i in B["_exponents"](p, e)[bit]
            assert d in A["characters"](es)
            assert {p for p in es if d % p == 0} in B["_classes"](es)
            seen.add((y < 0, g % 2))
    assert len(seen) == 4


def test_factorials() -> None:
    """Compare both implementations across the two search ranges."""
    for n in (6, 33, 78, 163, 218, 800, 801, 1301, 2000):
        assert A["check"](n) == B["check"](n) == set()
