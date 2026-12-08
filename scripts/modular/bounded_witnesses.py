"""Compare two exact searches for the first prime witnessing that n! + 1 is nonsquare.

The first prime q must satisfy n < q <= n + window. Both methods cover every
n from 0 through the inclusive bound. An entry of 0 means no witness in the
window. The SHA-256 covers ASCII data rows "n,q" followed by LF, in
increasing n order. The optional CSV prepends a header excluded from the hash.
"""

import argparse
from bisect import bisect_right
from functools import cache
from hashlib import sha256
from math import factorial, isqrt, prod
from pathlib import Path


def sieve_primes(bound: int) -> list[int]:
    """Generate candidate primes by the sieve of Eratosthenes."""
    flags = bytearray([1]) * (bound + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if flags[p]]


def wilson_witnesses(through: int, window: int) -> list[int]:
    """Search primes per index with Wilson's theorem and Euler's criterion."""
    primes = sieve_primes(through + window)
    witnesses = [0] * (through + 1)
    tail_factorial = cache(factorial)
    for n in range(through + 1):
        # Modulo 2 both residues are squares.
        first = bisect_right(primes, max(n, 2))
        end = bisect_right(primes, n + window)
        for i in range(first, end):
            q = primes[i]
            gap = q - n
            tail = tail_factorial(gap - 1) % q
            sign = -1 if gap % 2 else 1
            # n! = (-1)^gap / tail (mod q); scale n!+1 by the square tail².
            scaled = tail * (tail + sign) % q
            if pow(scaled, (q - 1) // 2, q) == q - 1:
                witnesses[n] = q
                break
    return witnesses


def jacobi(a: int, b: int) -> int:
    """Compute the Jacobi symbol by quadratic reciprocity for odd positive b."""
    a %= b
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if b % 8 in (3, 5):
                sign = -sign
        if a % 4 == b % 4 == 3:
            sign = -sign
        a, b = b % a, a
    return sign if b == 1 else 0


def direct_witnesses(through: int, window: int) -> list[int]:
    """Search indices per trial-tested prime with forward products and reciprocity."""
    block_size = 256
    blocks = [
        prod(range(start, start + block_size))
        for start in range(1, through - block_size + 2, block_size)
    ]
    witnesses = [0] * (through + 1)
    for q in range(3, through + window + 1, 2):
        if any(q % d == 0 for d in range(3, isqrt(q) + 1, 2)):
            continue
        first = max(0, q - window)
        last = min(through, q - 1)
        # Compute first! directly. Block products are exact integers independent
        # of q; reducing each block modulo q keeps intermediate values small.
        complete = first // block_size
        residue = 1
        for block in blocks[:complete]:
            residue = residue * (block % q) % q
        for j in range(complete * block_size + 1, first + 1):
            residue = residue * j % q
        for n in range(first, last + 1):
            if not witnesses[n] and jacobi(residue + 1, q) == -1:
                witnesses[n] = q
            residue = residue * (n + 1) % q
    return witnesses


def scan(through: int, window: int, table: Path | None) -> None:
    """Verify every first witness and summarize the bounded search."""
    first = wilson_witnesses(through, window)
    direct = direct_witnesses(through, window)
    if first != direct:
        n = next(i for i, q in enumerate(first) if q != direct[i])
        raise AssertionError(
            f"first witness mismatch at n={n}: {first[n]}, {direct[n]}"
        )
    small_values = [factorial(n) + 1 for n in range(min(3, through) + 1)]
    if any(isqrt(value) ** 2 == value for value in small_values):
        raise AssertionError("unexpected square at n <= 3")
    for n, m in ((4, 5), (5, 11), (7, 71)):
        if n <= through and (factorial(n) + 1 != m * m or first[n] != 0):
            raise AssertionError(f"known square at n={n} failed")

    rows = "".join(f"{n},{q}\n" for n, q in enumerate(first)).encode("ascii")
    if table is not None:
        table.write_bytes(b"n,q\n" + rows)
    print(f"range=0..{through} window={window} sha256={sha256(rows).hexdigest()}")
    print(f"n<=3 factorial_plus_one={small_values}")
    missing = [n for n, q in enumerate(first) if not q]
    print(f"no_witness={len(missing)} first_20={missing[:20]}")
    gaps = [(q - n, n) for n, q in enumerate(first) if q]
    if gaps:
        maximum = max(gap for gap, _ in gaps)
        at_max = [n for gap, n in gaps if gap == maximum]
        print(f"max_first_gap={maximum} count={len(at_max)} first_20={at_max[:20]}")
    if window > 256:
        beyond = next((n for gap, n in gaps if gap > 256), None)
        print(f"earliest_verified_first_gap_above_256={beyond}")
    for prefix in (0, 1, 4):
        if prefix <= through:
            totals = {
                width: sum(n >= prefix and gap <= width for gap, n in gaps)
                for width in sorted({4, 16, 64, 128, 256, window})
                if width <= window
            }
            print(f"witnesses_{prefix}..{through}_by_window={totals}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=100_000)
    parser.add_argument("--window", type=int, default=256)
    parser.add_argument(
        "--table", type=Path, help="write the verified first-witness CSV"
    )
    args = parser.parse_args()
    if args.through < 0 or args.window < 1:
        parser.error("--through must be nonnegative and --window must be positive")
    scan(args.through, args.window, args.table)
