"""Small exact regression checks for the two-band pointwise diagnostic."""

import runpy
from math import factorial, isqrt
from pathlib import Path

_script = runpy.run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "scripts/arithmetic/cubic_band_certificate.py"
    )
)
brackets = _script["brackets"]
root32 = _script["root32"]
SCALE = _script["SCALE"]


def test_root32_boundaries() -> None:
    """Check the integer root at and adjacent to perfect 32nd powers."""
    for m in range(1, 100):
        for x in (m**32 - 1, m**32, m**32 + 1):
            k = root32(x)
            assert k**32 <= x < (k + 1) ** 32


def test_exact_products() -> None:
    """Check log brackets against exact prime products for n up to 500."""
    for n in range(8, 501):
        product = 1
        for p in range(5, n + 1):
            if p % 3 != 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                continue
            if not (n**11 < p**32 <= n**15 or n**17 < p**32 <= n**31):
                continue
            k, exponent = n, 0
            while k:
                k //= p
                exponent += k
            if exponent % 3:
                product *= p**exponent
        low, high, upper = brackets(n)
        actual = (product**SCALE).bit_length() - 1
        assert low <= actual <= high
        assert upper >= (n ** (n * SCALE)).bit_length() - 1
        if 6 * low > upper + 7 * SCALE:
            assert product**6 > 128 * (factorial(n) // 4)
