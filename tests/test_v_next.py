"""Local checks for the follow-up calculations (standard library plus pytest)."""

# --- Imports --- #
import runpy
from math import gcd, isqrt, prod
from pathlib import Path

# --- Configuration --- #

# -- Research scripts -- #
SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
CUBIC = runpy.run_path(str(SCRIPTS / "v_cubic_kernel.py"))
ENTROPY = runpy.run_path(str(SCRIPTS / "v_entropy_radical.py"))

# -- Computations under test -- #
min_by_gcd = CUBIC["min_by_gcd"]
min_by_linear = CUBIC["min_by_linear"]
survey = CUBIC["survey"]
certificates = ENTROPY["certificates"]
cubic_mass = ENTROPY["cubic_mass"]


# --- Helpers --- #


################################################################
def factor(n: int) -> dict[int, int]:
    """Trial division factorization of a positive integer."""
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


# --- Tests --- #


################################################################
def test_local_allocations() -> None:
    """Check both minimum formulae on all small exponents and actual cubes."""
    for p in (2, 3, 5, 7, 13, 17, 19):
        for e in range(1, 50):
            for second in (False, True):
                for bit in (False, True):
                    for bad in (False, True):
                        assert min_by_gcd(p, e, bit, second, bad) == min_by_linear(
                            p, e, bit, second, bad
                        )
    for x in range(1, 40):
        for y in range(1 - x, x + 1):
            if not y:
                continue
            n = x**3 + y**3
            a = x + y
            g = gcd(x, y)
            b = (x * x - x * y + y * y) // g**2
            d = prod(p for p, e in factor(3 * b).items() if e % 2)
            az = factor(a)
            for p, e in factor(n).items():
                bad = p > 3 and pow(d, (p - 1) // 2, p) == p - 1
                first = min_by_gcd(p, e, d % p == 0, False, bad)
                assert first is not None
                assert first <= az.get(p, 0)
                if d == 1:
                    assert b % 3 == 0
                    z = isqrt(b // 3)
                    assert 3 * z * z == b
                    bit = factor(z).get(p, 0) % 2 == 1
                    second = min_by_linear(p, e, bit, True, False)
                    assert second is not None
                    assert second <= az.get(p, 0)


################################################################
def test_short_range() -> None:
    """Reproduce a small prefix of the full follow-up computation."""
    result = survey(2001, 2035)
    assert result["unresolved"] == []
    assert result["nonzero_first"] > 0


################################################################
def test_rational_certificates() -> None:
    """Run all rational margin certificates."""
    certificates()
    cubic_mass()
