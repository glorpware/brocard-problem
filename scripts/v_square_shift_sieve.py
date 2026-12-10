"""Independent Wilson-offset sweeps for the three square factorial shifts."""

# --- Imports --- #
import argparse
from bisect import bisect_right
from math import factorial, isqrt
from typing import TypedDict

from v_cubic_kernel import primes_sieve

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

SHIFTS = (1, 2, 12)


# --- Types --- #


################################################################
class ShiftResult(TypedDict):
    """Unsieved indices, exact square hits and largest witness offset."""

    residual: list[int]
    hits: list[tuple[int, int]]
    max_offset: int


# --- Helpers --- #


################################################################
def jacobi(a: int, n: int) -> int:
    """Quadratic character for odd positive n, via reciprocity."""
    a %= n
    j = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                j = -j
        a, n = n, a
        if a % 4 == n % 4 == 3:
            j = -j
        a %= n
    return j if n == 1 else 0


################################################################
def sweep(limit: int, width: int, ps: list[int]) -> list[list[int]]:
    """Sweep by witness prime, testing a cleared Wilson denominator."""
    out = [[0] * (limit + 1) for _ in SHIFTS]
    for p in ps:
        t = 1
        for k in range(1, min(width, p - 4) + 1):
            n = p - k
            if n <= limit:
                for a, witnesses in zip(SHIFTS, out, strict=True):
                    if witnesses[n]:
                        continue
                    q = t * (a * a * t + (-1 if k % 2 else 1)) % p
                    if pow(q, (p - 1) // 2, p) == p - 1:
                        witnesses[n] = p
            t = t * k % p
    return out


################################################################
def by_index(limit: int, width: int, ps: list[int]) -> list[list[int]]:
    """Sweep by factorial index, invert the exact small tail and use Jacobi."""
    tails = [1]
    for k in range(1, width):
        tails.append(tails[-1] * k)
    out = [[0] * (limit + 1) for _ in SHIFTS]
    for n in range(4, limit + 1):
        start = bisect_right(ps, n)
        stop = bisect_right(ps, n + width)
        alive = len(SHIFTS)
        for p in ps[start:stop]:
            k = p - n
            residue = pow(tails[k - 1], -1, p) * (-1 if k % 2 else 1)
            for a, witnesses in zip(SHIFTS, out, strict=True):
                if witnesses[n] == 0 and jacobi(residue + a * a, p) == -1:
                    witnesses[n] = p
                    alive -= 1
            if alive == 0:
                break
    return out


################################################################
def newton_square_root(n: int) -> int:
    """Integer Newton iteration independent of math.isqrt."""
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


# --- Computation --- #


################################################################
def scan(limit: int, width: int) -> dict[int, ShiftResult]:
    """Return exact classifications, checking every unsieved index."""
    ps = primes_sieve(limit + width)
    a = sweep(limit, width, ps)
    b = by_index(limit, width, ps)
    if a != b:
        raise ArithmeticError("witness arrays disagree")
    report: dict[int, ShiftResult] = {}
    for shift, witnesses in zip(SHIFTS, a, strict=True):
        residual = [n for n in range(4, limit + 1) if not witnesses[n]]
        hits = []
        for n in residual:
            value = factorial(n) + shift**2
            x = isqrt(value)
            assert x == newton_square_root(value)
            if x * x == value:
                hits.append((n, x))
        report[shift] = {
            "residual": residual,
            "hits": hits,
            "max_offset": max((p - n for n, p in enumerate(witnesses) if p), default=0),
        }
    return report


# --- Entry point --- #
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=100000)
    parser.add_argument("--width", type=int, default=512)
    args = parser.parse_args()
    if args.limit < 4 or args.width < 1:
        parser.error("require limit >= 4 and width >= 1")
    print(scan(args.limit, args.width), flush=True)
