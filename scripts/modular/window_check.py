"""Count Wilson prime-witness incidences and distinct witnessed factorial indices.

The default experiment uses n in [X, 2X) and p in (n, n+D] for D = 8 and
X = 10_000, 100_000 and 1_000_000. All counts use exact integer arithmetic.
"""

import argparse
import sys
from bisect import bisect_left
from math import factorial
from pathlib import Path

# The sibling module is found in isolated mode (python3 -I) too.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bounded_witnesses import jacobi, sieve_primes


def count_window(x: int, width: int) -> tuple[int, int, int]:
    """Count interval primes, witness pairs, and distinct witnessed indices."""
    if x < 2 or width < 1:
        raise ValueError("X must be at least two and the window must be positive")
    primes = sieve_primes(2 * x + width)
    interval_primes = bisect_left(primes, 2 * x) - bisect_left(primes, x)
    witnessed = bytearray(x)
    incidences = 0
    for offset in range(2, width + 1):
        tail = factorial(offset - 1)
        sign = 1 if offset % 2 == 0 else -1
        scaled = tail * (tail + sign)
        first = bisect_left(primes, x + offset)
        end = bisect_left(primes, 2 * x + offset)
        for i in range(first, end):
            p = primes[i]
            if jacobi(scaled, p) == -1:
                incidences += 1
                witnessed[p - offset - x] = 1
    return interval_primes, incidences, sum(witnessed)


def main() -> None:
    """Print one row for every requested dyadic interval."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--x", nargs="+", type=int, default=[10_000, 100_000, 1_000_000]
    )
    parser.add_argument("--width", type=int, default=8)
    args = parser.parse_args()
    if min(args.x) < 2 or args.width < 1:
        parser.error("--x values must be at least two and --width must be positive")
    print("X,width,interval_primes,witness_incidences,distinct_witnessed_indices")
    for x in args.x:
        prime_count, incidences, distinct = count_window(x, args.width)
        print(f"{x},{args.width},{prime_count},{incidences},{distinct}")


if __name__ == "__main__":
    main()
