"""Integer log brackets for the two-band cubic forced-factor obstruction."""

import argparse
from math import isqrt

SCALE = 64
BANDS = ((11, 15, 2), (17, 31, 1))


def root32(x: int) -> int:
    """Return floor(x**(1/32)) without floating-point arithmetic."""
    lo, hi = 0, 1 << ((x.bit_length() + 31) // 32)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**32 <= x:
            lo = mid
        else:
            hi = mid
    return lo


def inert_primes(limit: int) -> list[int]:
    """Enumerate primes congruent to 2 mod 3, excluding 2."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(5, limit + 1, 3) if flags[p]]


def brackets(n: int) -> tuple[int, int, int]:
    """Return L,H for SCALE*log2(D_band) and U >= SCALE*n*log2(n)."""
    if n < 8:
        raise ValueError("n must be at least 8")
    lower = upper = 0
    for a, b, r in BANDS:
        left, right = root32(n**a), root32(n**b)
        for p in inert_primes(right):
            if p <= left:
                continue
            e = n // p + (n // (p * p) if r == 2 else 0)
            if e % 3:
                w = (p**SCALE).bit_length() - 1
                lower += e * w
                upper += e * (w + 1)
    return lower, upper, n * (n**SCALE).bit_length()


def main() -> None:
    """Print the two-band certificate for the requested indices."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("indices", type=int, nargs="+")
    args = parser.parse_args()
    for n in args.indices:
        low, high, up = brackets(n)
        # N=n!/4 <= n**n; using n**n is deliberately conservative.
        # The six-power contradiction uses the existing A8.30 bound.
        rejects = 6 * low > up + 7 * SCALE
        print(n, low, high, up, "rejects" if rejects else "inconclusive")


if __name__ == "__main__":
    main()
