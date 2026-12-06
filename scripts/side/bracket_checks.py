"""Square brackets x^2 = n! - a t, y^2 = n! + b t for coprime weights a, b <= 12.

Replaces edition X's SymPy programs. A bracket is a solution of
X^2 + d Y^2 = b (a+b) n!, where ab = d u^2, X = b x and Y = u y. Two methods list the
primitive solutions of each reduced equation: Cornacchia's descent (norm_checks.py)
and the lattice enumeration of edition IX's norms.py.

Also checks bracket_cover.csv: for each d, inert primes p whose intervals [start, 2p-1]
cover every index from 1000 up to 100 Q^2, Q the absolute fundamental discriminant.

Reads brackets.csv (the reference) and bracket_cover.csv; writes bracket_checks.csv.
"""

import csv
import importlib
from itertools import product
from math import factorial, gcd, isqrt
from pathlib import Path

HEIGHT = 12
SEARCH_BELOW = 1000

# Copied next to this script when it is run: edition IX's norms.py and
# scripts/distances/norm_checks.py.
lattice = importlib.import_module("norms")
mine = importlib.import_module("norm_checks")


def squarefree_part(value: int) -> int:
    """The product of the primes dividing value an odd number of times."""
    result = 1
    p = 2
    while value > 1:
        count = 0
        while value % p == 0:
            value //= p
            count += 1
        if count % 2:
            result *= p
        p += 1
    return result


def prime_powers(value: int, n: int) -> list[tuple[int, int]]:
    """Factor value * n!, where value has no prime above max(n, 300)."""
    found = []
    for p in range(2, max(n, 300) + 1):
        if not mine.is_prime(p):
            continue
        count = mine.legendre_exponent(n, p)
        rest = value
        while rest % p == 0:
            rest //= p
            count += 1
        if count:
            found.append((p, count))
    return found


def allowed_indices(d: int) -> list[int]:
    """n < 1000 where no inert prime of Q(sqrt(-d)) has odd exponent in n!."""
    inert = [
        p
        for p in range(3, SEARCH_BELOW, 2)
        if mine.is_prime(p) and (-d) % p and pow((-d) % p, (p - 1) // 2, p) == p - 1
    ]
    return [
        n
        for n in range(SEARCH_BELOW)
        if all(mine.legendre_exponent(n, p) % 2 == 0 for p in inert if p <= n)
    ]


def representations(d: int, value: int, n: int, method: str) -> set[tuple[int, int]]:
    """Positive X, Y with X^2 + d Y^2 = value * n!."""
    total = value * factorial(n)
    powers = prime_powers(value, n)
    found: set[tuple[int, int]] = set()
    for halves in product(*(range(count // 2 + 1) for _, count in powers)):
        g = 1
        rest = []
        for half, (p, count) in zip(halves, powers, strict=True):
            g *= p**half
            if count > 2 * half:
                rest.append((p, count - 2 * half))
        m = total // (g * g)
        roots = mine.square_roots(-d, rest) if m > 1 else [0]
        if not roots:
            continue
        if method == "cornacchia":
            solutions = mine.definite_solutions(-d, m, roots)
        else:
            solutions = {
                pair
                for z in roots
                for pair in lattice.solve_primitive(-d, m, z, (0, 0))
            }
        found.update((g * x, g * y) for x, y in solutions if x > 0 and y > 0)
    return found


def brackets(a: int, b: int, n: int, method: str) -> list[tuple[int, ...]]:
    """All brackets (a, b, n, t, x, y) with t > 0 and x > 0."""
    d = squarefree_part(a * b)
    u = isqrt(a * b // d)
    value = factorial(n)
    found = []
    for big_x, big_y in representations(d, b * (a + b), n, method):
        if big_x % b or big_y % u:
            continue
        x, y = big_x // b, big_y // u
        t, remainder = divmod(value - x * x, a)
        if remainder == 0 and t > 0:
            assert y * y - value == b * t
            found.append((a, b, n, t, x, y))
    return sorted(found)


def check_cover(classes: set[int]) -> int:
    """Each interval lies in [p, 2p-1], so p is in (n/2, n] for every n of it."""
    with Path("bracket_cover.csv").open(newline="") as handle:
        rows = [tuple(map(int, row.values())) for row in csv.DictReader(handle)]
    assert {row[0] for row in rows} <= classes
    for d in classes:
        discriminant = d if d % 4 == 3 else 4 * d
        reached = SEARCH_BELOW
        for _, start, p, end in (row for row in rows if row[0] == d):
            assert (start, end) == (reached, 2 * p - 1), (d, start)
            assert p <= start <= end, (d, start)
            assert mine.is_prime(p), p
            assert pow((-d) % p, (p - 1) // 2, p) == p - 1, (d, p)
            reached = end + 1
        assert reached >= 100 * discriminant**2, (d, reached)
    return len(rows)


def main() -> None:
    """Enumerate every ratio with both methods and compare with the reference."""
    weights = [
        (a, b)
        for a in range(1, HEIGHT + 1)
        for b in range(1, HEIGHT + 1)
        if gcd(a, b) == 1
    ]
    cache: dict[int, list[int]] = {}
    found = []
    for a, b in weights:
        d = squarefree_part(a * b)
        if d not in cache:
            cache[d] = allowed_indices(d)
        for n in cache[d]:
            first = brackets(a, b, n, "cornacchia")
            assert first == brackets(a, b, n, "lattice"), (a, b, n)
            found += first
    with Path("brackets.csv").open(newline="") as handle:
        reference = sorted(
            tuple(int(cell) for cell in row.values()) for row in csv.DictReader(handle)
        )
    assert sorted(found) == reference, len(set(found) ^ set(reference))
    with Path("bracket_checks.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("a", "b", "n", "t", "lower_root", "upper_root"))
        writer.writerows(sorted(found))
    intervals = check_cover(set(cache))
    realized = len({row[:2] for row in found})
    print(f"{len(weights)} ratios, {realized} realized, {len(found)} brackets,")
    print(f"largest index {max(row[2] for row in found)}; both methods agree")
    print(f"{intervals} covering intervals checked")


if __name__ == "__main__":
    main()
