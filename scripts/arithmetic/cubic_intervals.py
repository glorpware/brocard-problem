"""Independent interval certificate using Legendre's formula and prime prefix sums."""

import argparse
from bisect import bisect_right
from math import factorial, isqrt

SCALE = 64


def prime_list(limit: int) -> list[int]:
    """Sieve primes without the pointwise implementation's SPF array."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def exponent(n: int, p: int) -> int:
    """Return v_p(n!/4) for n >= 4 using Legendre's formula."""
    e = 0
    while n:
        n //= p
        e += n
    return e - (2 if p == 2 else 0)


class Certificate:
    """Prime-prefix weights for bounds on closed intervals of indices."""

    def __init__(self, limit: int) -> None:
        """Build the prefix sums for all primes up to ``limit``."""
        self.primes = prime_list(limit)
        self.lower = [0]
        self.upper = [0]
        self.forced = [0]
        for p in self.primes:
            lw = (p**SCALE).bit_length() - 1
            self.lower.append(self.lower[-1] + lw)
            self.upper.append(self.upper[-1] + lw + 1)
            self.forced.append(self.forced[-1] + (lw if p % 3 == 2 else 0))

    def bounds(self, a: int, b: int) -> tuple[int, int, int, int]:
        """Bound log N below/above, cube mass above and forced mass below."""
        primes = self.primes
        root = isqrt(b)
        end = bisect_right(primes, root)
        lower = upper = cube = forced = 0
        for i in range(end):
            p = primes[i]
            x, y = exponent(a, p), exponent(b, p)
            lw = self.lower[i + 1] - self.lower[i]
            h = lw + 1
            lower += x * lw
            upper += y * h
            s = y - y % 3
            if s >= x:
                cube += s * h
            if x % 3 and x + (3 - x % 3) > y and p % 3 == 2:
                forced += x * lw
        # All larger primes have valuation floor(n/p), including at a.
        for r in range(1, a // (root + 1) + 1):
            i = bisect_right(primes, max(root, a // (r + 1)))
            j = bisect_right(primes, a // r)
            if i < j:
                lower += r * (self.lower[j] - self.lower[i])
        for r in range(1, b // (root + 1) + 1):
            cut = max(root, b // (r + 1))
            top = b // r
            i = bisect_right(primes, cut)
            j = bisect_right(primes, top)
            if i >= j:
                continue
            upper += r * (self.upper[j] - self.upper[i])
            s = r - r % 3
            if s:
                k = bisect_right(primes, max(cut, a // (s + 1)))
                if k < j:
                    cube += s * (self.upper[j] - self.upper[k])
            if r % 3:
                k = bisect_right(primes, min(top, a // r))
                if i < k:
                    forced += r * (self.forced[k] - self.forced[i])
        return lower, upper, cube, forced

    def survivors(self, limit: int) -> tuple[list[int], int]:
        """Bisect intervals only when neither inequality excludes the whole interval."""
        if limit < 4:
            return [], 0
        todo = [(4, limit)]
        hits: list[int] = []
        visited = 0
        while todo:
            a, b = todo.pop()
            visited += 1
            low, high, cube, forced = self.bounds(a, b)
            if 2 * cube + SCALE < low or 6 * forced > high + 7 * SCALE:
                continue
            if a == b:
                hits.append(a)
                continue
            mid = (a + b) // 2
            todo.extend(((mid + 1, b), (a, mid)))
        return hits, visited


def exact_residuals(indices: list[int], primes: list[int]) -> list[int]:
    """Enumerate all cubic unitary divisors at the residual indices."""
    remaining = []
    for n in indices:
        blocks = [
            p**e for p in primes if p <= n and (e := exponent(n, p)) > 0 and e % 3 == 0
        ]
        target = factorial(n) // 4
        # All possible normalized cubic factors are products of a subset of blocks.
        candidates = [1]
        for block in blocks:
            candidates += [c * block for c in candidates]
        if any(c * (c + 1) == target or c * (c - 1) == target for c in candidates):
            remaining.append(n)
    return remaining


def main() -> None:
    """Run the interval certificate and independent residual enumeration."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    cert = Certificate(args.limit)
    hits, visited = cert.survivors(args.limit)
    print("both", len(hits), hits, "intervals", visited)
    print("residual cubic indices", exact_residuals(hits, cert.primes))


if __name__ == "__main__":
    main()
