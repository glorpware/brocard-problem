"""Count the solutions of m^2 = n! + t^2 by gcd(m, t), listing every factor pair.

For 4 <= n <= 25 all divisors u of H = n!/4 are generated from the prime factorization;
each u < H/u gives m = u + H/u and t = H/u - u. The counts for g <= n are compared with
the predicted table: B = 2^(pi(n)-1), except 0 for a prime g in (n/2, n] and B/2 for
g = p or 2p with a prime p in (n/3, n/2].

Writes spectrum_check.csv.
"""

import csv
from collections import Counter
from math import factorial, gcd, isqrt
from pathlib import Path

THROUGH = 25


def main() -> None:
    """Enumerate, compare with the table and write which indices agree."""
    rows = []
    for n in range(4, THROUGH + 1):
        primes = [p for p in range(2, n + 1) if all(p % q for q in range(2, p))]
        half = factorial(n) // 4
        divisors = [1]
        for p in primes:
            rest, count = half, 0
            while rest % p == 0:
                rest //= p
                count += 1
            divisors = [d * p**e for d in divisors for e in range(count + 1)]
        root = isqrt(half)
        assert root * root != half
        counts: Counter[int] = Counter()
        for u in divisors:
            if u <= root:
                v = half // u
                counts[gcd(u + v, v - u)] += 1
        full = 2 ** (len(primes) - 1)
        expected = [full] * (n + 1)
        for p in primes:
            if 2 * p > n:
                expected[p] = 0
            elif 3 * p > n:
                expected[p] = expected[2 * p] = full // 2
        agrees = all(counts[g] == expected[g] for g in range(1, n + 1))
        rows.append((n, sum(counts.values()), int(agrees)))
    assert [row[0] for row in rows if not row[2]] == list(range(4, 12))
    with Path("spectrum_check.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("n", "solutions", "table_holds"))
        writer.writerows(rows)
    print(f"4 <= n <= {THROUGH}: the table fails exactly for 4..11")


if __name__ == "__main__":
    main()
