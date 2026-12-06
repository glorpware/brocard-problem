"""The least squarefree d for which n! is a rational norm from Q(sqrt(-d)), n <= 100.

Replaces edition X's SymPy programs. With s the squarefree part of n!, the question is
whether X^2 + d Y^2 = s Z^2 has a solution with Z != 0. Two methods find the minimum:

- the Hilbert symbol (s, -d)_p at 2 and every odd prime dividing s d (Hasse-Minkowski);
- Legendre's criterion for g X^2 + h Y^2 = k Z^2, g = gcd(d, s), h = d/g, k = s/g.

The reference table's integer witnesses are also checked.

Reads field_minimum.csv (the reference); writes field_checks.csv.
"""

import csv
from functools import cache
from math import gcd
from pathlib import Path

THROUGH = 100


@cache
def factorize(value: int) -> tuple[tuple[int, int], ...]:
    """Prime powers of a positive integer by trial division."""
    found = []
    p = 2
    while p * p <= value:
        count = 0
        while value % p == 0:
            value //= p
            count += 1
        if count:
            found.append((p, count))
        p += 1
    if value > 1:
        found.append((value, 1))
    return tuple(found)


def split(value: int, p: int) -> tuple[int, int]:
    """Write value = p^k * unit."""
    count = 0
    while value % p == 0:
        value //= p
        count += 1
    return count, value


def legendre(unit: int, p: int) -> int:
    """The Legendre symbol of a unit modulo an odd prime."""
    return 1 if pow(unit % p, (p - 1) // 2, p) == 1 else -1


def hilbert(a: int, b: int, p: int) -> int:
    """The Hilbert symbol (a, b)_p of nonzero integers."""
    alpha, u = split(a, p)
    beta, v = split(b, p)
    if p > 2:
        sign = -1 if (alpha * beta * ((p - 1) // 2)) % 2 else 1
        return int(sign * legendre(u, p) ** (beta % 2) * legendre(v, p) ** (alpha % 2))
    exponent = ((u % 4) // 2) * ((v % 4) // 2)
    exponent += alpha * (v % 8 in (3, 5)) + beta * (u % 8 in (3, 5))
    return -1 if exponent % 2 else 1


def is_norm(s: int, d: int, support: set[int]) -> bool:
    """Whether s > 0 is a norm from Q(sqrt(-d))."""
    primes = {2} | support | {p for p, _ in factorize(d)}
    return all(hilbert(s, -d, p) == 1 for p in primes)


def passes_legendre(s: int, d: int, support: set[int]) -> bool:
    """Legendre's criterion for squarefree s and d."""
    g = gcd(s, d)
    h = d // g
    k = s // g
    conditions = [(p, h * k) for p, _ in factorize(g)]
    conditions += [(p, g * k) for p, _ in factorize(h)]
    conditions += [(p, -g * h) for p in support if k % p == 0]
    return all(p == 2 or legendre(value, p) == 1 for p, value in conditions)


def minimum(s: int, support: set[int], method: str) -> int:
    """The least squarefree d accepted by one of the two tests."""
    test = is_norm if method == "hilbert" else passes_legendre
    d = 1
    while any(e > 1 for _, e in factorize(d)) or not test(s, d, support):
        d += 1
    return d


def main() -> None:
    """Find every minimum and compare it with the reference table."""
    with Path("field_minimum.csv").open(newline="") as handle:
        reference = [tuple(map(int, row.values())) for row in csv.DictReader(handle)]
    assert [row[0] for row in reference] == list(range(THROUGH + 1))
    support: set[int] = set()
    minima: dict[int, int] = {}
    rows = []
    for n in range(THROUGH + 1):
        if n:
            support ^= {p for p, e in factorize(n) if e % 2}
        s = 1
        for p in support:
            s *= p
        if s not in minima:
            minima[s] = minimum(s, support, "hilbert")
            assert minima[s] == minimum(s, support, "legendre"), n
        _, listed_s, listed_d, x, y, z = reference[n]
        assert (listed_s, listed_d) == (s, minima[s]), (n, listed_d, minima[s])
        assert z != 0, n
        assert x * x + listed_d * y * y == s * z * z, n
        rows.append((n, s, minima[s]))
    with Path("field_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("n", "squarefree_part_nfactorial", "least_d"))
        writer.writerows(rows)
    print(f"n <= {THROUGH}: {len(minima)} square classes, minima and witnesses agree")
    print("largest minimum", max(minima.values()), "at n = 99 and 100:", rows[99][2])


if __name__ == "__main__":
    main()
