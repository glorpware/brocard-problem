"""Independent check of edition IX's atlas of n! = x^2 - d t^2 for |d| dividing 210.

The edition enumerates lattice points (norms.py). This program finds the same sets
with Cornacchia's descent for d < 0 and the LMM continued-fraction algorithm for
d > 0, then rebuilds the counts of successful shift parameters t from its own seeds.

Reads representations.csv, probability.csv and square_classes.csv (as references to
compare with) and writes norm_checks.csv.
"""

import csv
from functools import cache
from itertools import product
from math import factorial, isqrt
from pathlib import Path

CLASSES = [d for d in range(-210, 211) if d not in (0, 1) and 210 % abs(d) == 0]
SIZES = (1000, 10**6, 10**12)
DIRECT_THROUGH = 10**5
SEARCH_BELOW = 1000


def is_prime(n: int) -> bool:
    """Decide primality by trial division."""
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))


def legendre_exponent(n: int, q: int) -> int:
    """Return the exponent of the prime q in n!."""
    total = 0
    while n:
        n //= q
        total += n
    return total


def admissible(d: int) -> list[int]:
    """Indices n < 1000 at which no inert prime divides n! an odd number of times."""
    inert = [
        q
        for q in range(3, SEARCH_BELOW, 2)
        if is_prime(q) and d % q and d % q not in {i * i % q for i in range(q)}
    ]
    return [
        n
        for n in range(SEARCH_BELOW)
        if all(legendre_exponent(n, q) % 2 == 0 for q in inert if q <= n)
    ]


@cache
def prime_power_roots(d: int, q: int, a: int) -> tuple[int, ...]:
    """All z modulo q^a with z^2 = d, lifted one power at a time."""
    roots = [0]
    modulus = 1
    for _ in range(a):
        roots = [
            z
            for r in roots
            for z in range(r, modulus * q, modulus)
            if (z * z - d) % (modulus * q) == 0
        ]
        modulus *= q
    return tuple(roots)


def square_roots(d: int, powers: list[tuple[int, int]]) -> list[int]:
    """All z modulo the product of the prime powers with z^2 = d."""
    modulus = 1
    roots = [0]
    for q, a in powers:
        local = prime_power_roots(d, q, a)
        if not local:
            return []
        block = q**a
        inverse = pow(modulus, -1, block)
        roots = [
            x + modulus * ((r - x) * inverse % block) for x in roots for r in local
        ]
        modulus *= block
    return roots


def cornacchia(c: int, m: int, root: int) -> tuple[int, int] | None:
    """A primitive x, y >= 0 with x^2 + c y^2 = m and x = root * y, if one exists."""
    a, b = m, root % m
    while b * b > m:
        a, b = b, a % b
    rest = m - b * b
    if rest % c:
        return None
    y = isqrt(rest // c)
    return (b, y) if y * y == rest // c else None


def definite_solutions(d: int, m: int, roots: list[int]) -> set[tuple[int, int]]:
    """All coprime x, y >= 0 with x^2 - d y^2 = m, for d < 0."""
    c = -d
    found = set()
    if m <= 4 * c * c:
        for y in range(isqrt(m // c) + 1):
            x = isqrt(m - c * y * y)
            if x * x == m - c * y * y:
                found.add((x, y))
        return found
    for root in roots:
        solution = cornacchia(c, m, root)
        if solution:
            found.add(solution)
        if c == 1 and solution:
            found.add((solution[1], solution[0]))
    return found


def pell_unit(d: int) -> tuple[int, int]:
    """The fundamental solution of u^2 - d v^2 = 1, from the continued fraction."""
    a0 = isqrt(d)
    p, q, a = 0, 1, a0
    h_old, h, k_old, k = 1, a0, 0, 1
    while h * h - d * k * k != 1:
        p = a * q - p
        q = (d - p * p) // q
        a = (a0 + p) // q
        h_old, h = h, a * h + h_old
        k_old, k = k, a * k + k_old
    return h, k


def negative_unit(d: int) -> tuple[int, int] | None:
    """A solution of u^2 - d v^2 = -1, if there is one."""
    u, v = pell_unit(d)
    # If a^2 - d b^2 = -1, its square u + v sqrt d has u = 2 d b^2 - 1.
    if (u + 1) % (2 * d):
        return None
    b = isqrt((u + 1) // (2 * d))
    if b * b != (u + 1) // (2 * d) or b == 0:
        return None
    a = v // (2 * b)
    return (a, b) if a * a - d * b * b == -1 else None


def lmm_step(d: int, m: int, z: int) -> tuple[int, int, int] | None:
    """Expand (z + sqrt d)/m until a complete quotient has denominator +-1."""
    root = isqrt(d)
    p, q = z, m
    g_old, g = -z, m
    b_old, b = 1, 0
    seen: set[tuple[int, int]] = set()
    while (p, q) not in seen:
        seen.add((p, q))
        a = (p + root) // q if q > 0 else (p + root + 1) // q
        g_old, g = g, a * g + g_old
        b_old, b = b, a * b + b_old
        p = a * q - p
        q = (d - p * p) // q
        if abs(q) == 1:
            return g, b, g * g - d * b * b
    return None


def reduce_forward(d: int, x: int, y: int, u: int, v: int) -> tuple[int, int]:
    """Move a solution with x > 0 into the sector y >= 0, u y < v x."""
    while y < 0:
        x, y = u * x + d * v * y, v * x + u * y
    while u * y >= v * x:
        x, y = u * x - d * v * y, u * y - v * x
    return x, y


def indefinite_seeds(d: int, m: int, roots: list[int]) -> set[tuple[int, int]]:
    """Reduced coprime solutions of x^2 - d y^2 = m, for d > 0."""
    u, v = pell_unit(d)
    minus = negative_unit(d)
    found = set()
    for root in roots:
        z = root - m if 2 * root > m else root
        result = lmm_step(d, m, z)
        if result is None:
            continue
        x, y, norm = result
        if norm == -m and minus:
            a, b = minus
            x, y, norm = x * a + d * y * b, x * b + y * a, -norm
        if norm != m:
            continue
        for sign in (1, -1):
            sx, sy = (x, sign * y) if x >= 0 else (-x, -sign * y)
            found.add(reduce_forward(d, sx, sy, u, v))
    return found


def representations(d: int, n: int) -> set[tuple[int, int]]:
    """Pairs with x^2 - d t^2 = n!: all of them for d < 0, orbit seeds for d > 0."""
    value = factorial(n)
    powers = [(q, legendre_exponent(n, q)) for q in range(2, n + 1) if is_prime(q)]
    pairs = set()
    for halves in product(*(range(a // 2 + 1) for _, a in powers)):
        g = 1
        rest = []
        for half, (q, a) in zip(halves, powers, strict=True):
            g *= q**half
            if a > 2 * half:
                rest.append((q, a - 2 * half))
        m = value // (g * g)
        roots = square_roots(d, rest) if m > 1 else [0]
        if m == 1:
            if d > 0:
                pairs.add((g, 0))
            else:
                for x, y in definite_solutions(d, 1, roots):
                    if g * x >= 2 and y:
                        pairs.add((g * x, g * y))
            continue
        if not roots:
            continue
        if d > 0:
            pairs.update((g * x, g * y) for x, y in indefinite_seeds(d, m, roots))
        else:
            pairs.update(
                (g * x, g * y)
                for x, y in definite_solutions(d, m, roots)
                if g * x >= 2 and y
            )
    return pairs


def orbit_parameters(
    d: int, seeds: dict[int, set[tuple[int, int]]], bound: int
) -> dict[int, set[int]]:
    """Map each t <= bound to the factorial values it reaches."""
    u, v = pell_unit(d)
    hits: dict[int, set[int]] = {}
    for value, pairs in seeds.items():
        for x, t in pairs:
            while t <= bound:
                if t:
                    hits.setdefault(t, set()).add(value)
                x, t = u * x + d * v * t, v * x + u * t
    return hits


def read(name: str) -> list[dict[str, str]]:
    """Read a CSV file next to this script."""
    with Path(name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    """Compare every class with the edition's tables and write a summary."""
    table: dict[tuple[int, int], set[tuple[int, int]]] = {}
    for row in read("representations.csv"):
        key = (int(row["d"]), int(row["n"]))
        table.setdefault(key, set()).add((int(row["x"]), int(row["t"])))
    sampled = {
        (int(r["d"]), int(r["T"])): (int(r["unique_t"]), r["incidences_by_factorial"])
        for r in read("probability.csv")
    }
    local_max = {int(r["d"]): int(r["local_max"]) for r in read("square_classes.csv")}
    summary: list[tuple[object, ...]] = [
        ("d", "last_admissible_n", "realized_n", "pairs_or_seeds")
    ]
    finite = seeds_total = overlaps = 0
    for d in CLASSES:
        indices = admissible(d)
        assert max(indices) == local_max[d], (d, max(indices))
        realized = []
        count = 0
        by_value: dict[int, set[tuple[int, int]]] = {}
        for n in indices:
            pairs = representations(d, n)
            expected = table.get((d, n), set())
            assert pairs == expected, (d, n, pairs - expected, expected - pairs)
            for x, t in pairs:
                assert x * x - d * t * t == factorial(n)
            if pairs:
                realized.append(n)
                by_value[factorial(n)] = pairs
            count += len(pairs)
        if d < 0:
            finite += count
        else:
            seeds_total += count
            values = sorted(by_value)
            bound = max(max(SIZES), (values[-1] - values[0]) // 2)
            hits = orbit_parameters(d, by_value, bound)
            overlaps += sum(len(found) > 1 for found in hits.values())
            for size in SIZES:
                unique = sum(t <= size for t in hits)
                per_value = " ".join(
                    str(sum(t <= size and value in found for t, found in hits.items()))
                    for value in values
                )
                assert sampled[d, size] == (unique, per_value), (d, size)
            for t in range(1, DIRECT_THROUGH + 1):
                direct = set()
                for value in values:
                    square = value + d * t * t
                    if isqrt(square) ** 2 == square:
                        direct.add(value)
                assert direct == hits.get(t, set()), (d, t, direct)
        summary.append((d, max(indices), " ".join(map(str, realized)), count))
    assert (finite, seeds_total, overlaps) == (154, 282, 3)
    with Path("norm_checks.csv").open("w", newline="") as handle:
        csv.writer(handle, lineterminator="\n").writerows(summary)
    print(f"{len(CLASSES)} classes; {finite} finite pairs; {seeds_total} orbit seeds;")
    print(overlaps, "parameters shared by two factorials; all tables agree")


if __name__ == "__main__":
    main()
