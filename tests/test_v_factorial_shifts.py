"""Direct checks for V2.4 and the finite part of V2.6."""

import runpy
from math import factorial, prod
from pathlib import Path

MODULE = runpy.run_path(
    str(Path(__file__).parents[1] / "scripts/v_factorial_shifts.py")
)


def test_band_filters() -> None:
    """Test the undivided signed factorials modulo squared primes for small j."""
    pairs = set()
    triples = set()
    for j in range(2, 41):
        band = [p for p in range(j // 2 + 1, j + 1) if all(p % d for d in range(2, p))]
        modulus = prod(band) ** 2
        for k in range(j + 1, 2 * j):
            for s in (-1, 1):
                lower = factorial(k) + s * factorial(j)
                if lower % modulus == 0:
                    pairs.add((j, k, s))
                    continue
                for n in range(k + 1, 2 * j):
                    for t in (-1, 1):
                        if (factorial(n) + t * lower) % modulus == 0:
                            triples.add((j, k, s, n, t))
    assert len(pairs) == 7
    assert len(triples) == 14
    for name in ("grouped", "individual"):
        assert MODULE[name](41) == (pairs, triples)


def test_square_exceptions() -> None:
    """Independently bracket square roots over an enlarged finite range."""
    pairs, triples = MODULE["individual"](41)
    expected = {(2, 3, 1, 4, -1), (4, 5, 1, 6, -1)}
    assert MODULE["square_checks"]((pairs, triples)) == expected
    # Include all seven offsets through 201, even the two open families.
    candidates = triples | {
        (j, k, s, n, t) for j, k, s in pairs for n in range(k + 1, 202) for t in (1, -1)
    }
    for j, k, s, n, t in candidates:
        value = prod(range(2, n + 1)) + t * (
            prod(range(2, k + 1)) + s * prod(range(2, j + 1))
        )
        low, high = 0, 1 << ((value.bit_length() + 1) // 2)
        while high - low > 1:
            mid = (low + high) // 2
            if mid**2 > value:
                high = mid
            else:
                low = mid
        assert (low**2 == value) == (
            (j, k, s, n, t) in expected or (j, k, s, n, t) == (4, 5, 1, 7, 1)
        )
