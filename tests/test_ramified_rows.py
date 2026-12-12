"""Check the row restrictions independently of linearization and rank code."""

# --- Imports --- #
import runpy
from math import factorial, isqrt
from pathlib import Path

import pytest

# --- Configuration --- #
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/arithmetic/ramified_rows.py"
ROWS = runpy.run_path(str(SCRIPT))


# --- Helpers --- #


################################################################
def divisors(n: int) -> set[int]:
    """Use paired small divisors for exhaustive split enumeration."""
    return {f for k in range(1, isqrt(n) + 1) if n % k == 0 for f in (k, n // k)}


################################################################
def trivial_squarefree(k: int) -> int:
    """Find the smallest representative of a positive square class."""
    return min(d for d in divisors(k) if isqrt(k // d) ** 2 == k // d)


# --- Tests --- #


################################################################
@pytest.mark.parametrize("n", range(4, 17))
def test_direct_splits(n: int) -> None:
    """Exhaust full prime-power assignments and test unit squares literally."""
    whole = factorial(n) // 4
    primes = tuple(p for p in range(2, n + 1) if divisors(p) == {1, p})
    blocks = []
    d = 1
    for p in primes:
        part = p
        while whole % (part * p) == 0:
            part *= p
        blocks.append(part)
        if isqrt(part) ** 2 != part:
            d *= p
    allowed: set[int] = set()
    extra: set[int] = set()
    squares = {p: {j * j % p for j in range(p)} for p in primes[1:]}
    for mask in range(1 << len(primes)):
        b = 1
        for j, part in enumerate(blocks):
            if mask & (1 << j):
                b *= part
        a = whole // b
        failed = {
            p for p, sq in squares.items() if (b if a % p == 0 else -a) % p not in sq
        }
        if all(d % p for p in failed):
            allowed.add(trivial_squarefree(b))
        if not failed:
            extra.add(trivial_squarefree(b))
    result = ROWS["check_index"](n, d, primes)
    assert result.ramified == allowed
    assert result.extended == extra


################################################################
def test_projection_controls(monkeypatch: pytest.MonkeyPatch) -> None:
    """Catch silent column losses and keep the last exceptional index."""
    check = ROWS["check_index"]
    primes = ROWS["prime_list"]
    assert ROWS["by_rows"](474, primes(474)).extended != {1}
    assert ROWS["by_rows"](475, primes(475)).extended == {1}
    monkeypatch.setitem(check.__globals__, "column_relations", lambda _: {1})
    with pytest.raises(ArithmeticError, match="row and column mismatch"):
        check(4, 6, primes(4))
