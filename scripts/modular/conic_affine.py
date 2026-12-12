"""Two exact implementations of the second conic test for factorial fields."""

# --- Imports --- #
from dataclasses import dataclass
from math import gcd, prod
from pathlib import Path
from runpy import run_path

# --- Configuration --- #
FIRST = 4
LAST = 736
HERE = Path(__file__).parent
ORDER = run_path(str(HERE / "order_ranks.py"))
POINTS = run_path(str(HERE / "conic_points.py"))

# --- Types --- #
type Point = tuple[int, int, int]
type Primes = tuple[int, ...]
type Roots = dict[int, dict[int, int]]
type Patterns = frozenset[int]


################################################################
@dataclass(frozen=True)
class Rows:
    """One quadratic field and its tests at a selected exponent."""

    disc: int
    ramified: Primes
    boundary: Primes
    higher: Primes


# --- Inputs --- #


################################################################
def check(ok: bool, message: str) -> None:
    """Keep the entire mathematical audit active under optimization."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def classification(disc: int, primes: Primes, u: int, roots: Roots) -> Rows:
    """Choose ramified primes, the next bits to read and the higher test primes."""
    ramified = [2] if disc % 4 != 1 else []
    boundary: list[int] = []
    higher: list[int] = []
    for p in primes[1:]:
        if disc % p == 0:
            ramified.append(p)
            continue
        order = p - 1 if disc % p in roots[p] else p + 1
        if order % (8 << u) == 0:
            higher.append(p)
        elif order % (4 << u) == 0:
            boundary.append(p)
    return Rows(disc, tuple(ramified), tuple(boundary), tuple(higher))


################################################################
def alternative(disc: int, primes: Primes, u: int) -> Rows:
    """Classify the full prime list from field discriminant and Euler powers."""
    delta = disc if disc % 4 == 1 else 4 * disc
    ramified = tuple(p for p in primes if delta % p == 0)
    levels: dict[int, int] = {}
    for p in primes:
        if p > 2 and delta % p:
            residue = pow(delta, p // 2, p)
            size = p + 1 if residue == p - 1 else p - 1
            levels[p] = (size & -size).bit_length() - 1
    boundary = tuple(p for p, r in levels.items() if r == u + 2)
    higher = tuple(p for p, r in levels.items() if r > u + 2)
    return Rows(disc, ramified, boundary, higher)


# --- Method one, quartic powers and rows --- #


################################################################
def quartic(disc: int, beta: Point, p: int, split: bool) -> int:
    """Return beta/bar(beta) to the quarter order in the quadratic algebra."""
    x, y, _ = beta
    inv = pow(x * x - disc * y * y, -1, p)
    a = (x * x + disc * y * y) * inv % p
    b = 2 * x * y * inv % p
    exponent = (p - 1 if split else p + 1) // 4
    i, j = 1, 0
    while exponent:
        if exponent % 2:
            i, j = (a * i + disc * b * j) % p, (a * j + b * i) % p
        a, b = (a * a + disc * b * b) % p, 2 * a * b % p
        exponent //= 2
    check(j == 0 and i in (1, p - 1), "not a sign")
    return 1 if i == 1 else -1


################################################################
def solve_rows(rows: Rows, beta: Point, roots: Roots) -> Patterns:
    """Impose affine rows and compress solutions to boundary sign patterns."""
    disc = rows.disc
    z = POINTS["denominator"](disc, beta)
    tests: list[int] = []
    read: dict[int, int] = {}
    for p in rows.ramified + rows.higher + rows.boundary:
        if p == 2:
            continue
        a = int(z % p not in roots[p])
        for i, q in enumerate(rows.ramified, 1):
            entry = -(disc // p) if p == q else q
            if entry % p not in roots[p]:
                a |= 1 << i
        if disc % p and quartic(disc, beta, p, disc % p in roots[p]) == -1:
            a ^= 1
        if p in rows.boundary:
            read[p] = a
        else:
            tests.append(a)
    mask = (2 << len(rows.ramified)) - 1
    solutions = ORDER["row_solutions"](mask, tests)
    signs: set[int] = set()
    for word in solutions:
        if word % 2:
            signs.add(
                prod(p for p, row in read.items() if (word & row).bit_count() % 2)
            )
    return frozenset(signs)


# --- Method two, traces of square roots and columns --- #


################################################################
def trace_sign(d: int, beta: Point, p: int) -> int:
    """Use the norm of one plus a square root in the norm-one group."""
    x, _, z = beta
    v = next(i for i in range(1, p) if (i * i - d) % p == 0)
    w = 2 + 2 * x * pow(z * v, -1, p)
    if w % p == 0:
        return 1
    return 1 if pow(w, p // 2, p) == 1 else -1


################################################################
def binary_column(disc: int, ramified: Primes, q: int) -> int:
    """Evaluate every odd ramified character on a candidate ideal norm."""
    mask = 0
    for p in ramified:
        if p == 2:
            continue
        u = q
        while u % p == 0:
            u = (u // p) * -(disc // p)
        mask = 2 * mask + int(pow(u, p // 2, p) != 1)
    return mask


################################################################
def solve_columns(rows: Rows, d: int, beta: Point) -> Patterns:
    """Generate ramified solutions before testing or reading the unramified rows."""
    x, y, t = beta
    disc = rows.disc
    check(x**2 == d * t**2 + disc * y**2 and x > 0 and t > 0, "wrong conic")
    # Denominator of beta on the two elements of the integral basis.
    content = gcd(t, x - y, 2 * y) if disc % 4 == 1 else gcd(t, x, y)
    z = t // content
    check(gcd(z, disc) == 1, "ramified denominator")
    columns = [
        (j, binary_column(disc, rows.ramified, a))
        for j, a in enumerate((z, *rows.ramified))
    ]
    kernel = ORDER["column_solutions"](columns)
    tests = {p: trace_sign(d, beta, p) for p in rows.higher + rows.boundary}
    output: set[int] = set()
    for w in kernel:
        if w % 2 == 0:
            continue
        b = prod(p for j, p in enumerate(rows.ramified, 1) if w >> j & 1)
        minus = {p for p, s in tests.items() if (pow(z * b, p // 2, p) - s) % p}
        if minus.isdisjoint(rows.higher):
            output.add(prod(minus))
    return frozenset(output)


# --- Replay --- #


################################################################
def separate_point(disc: int, d: int, point: Point, primes: Primes) -> Point:
    """Check a different representative obtained by a norm-one multiplier."""
    c = prod(primes)
    x, y, z = point
    a = (c * c + disc) * x + 2 * c * disc * y
    b = (c * c + disc) * y + 2 * c * x
    t = (c * c - disc) * z
    g = gcd(a, b, t)
    triple = abs(a) // g, b // g, abs(t) // g
    check(triple[0] ** 2 == disc * triple[1] ** 2 + d * triple[2] ** 2, "wrong norm")
    check(all(triple[2] % p for p in primes[1:] if disc % p), "bad local unit")
    return triple


################################################################
def compare(d: int, primes: Primes, rows: Rows, other: Rows, roots: Roots) -> Patterns:
    """Verify all signs on two rational points and both affine systems."""
    disc = rows.disc
    check(rows == other, "different prime sets")
    raw = POINTS["find_point"](disc, d, roots, 1)
    point = POINTS["unit_point"](disc, d, raw, primes[1:])
    second = separate_point(disc, d, point, primes)
    for beta in (point, second):
        for p in rows.higher + rows.boundary:
            lhs = quartic(disc, beta, p, disc % p in roots[p])
            check(lhs == trace_sign(d, beta, p), "quartic sign")
    result = solve_rows(rows, point, roots)
    check(result == solve_columns(other, d, second), "independent systems disagree")
    return result


################################################################
def replay(limit: int) -> dict[tuple[int, int, int], Patterns]:
    """Recover every compatible d and all its boundary assignments."""
    left, right = ORDER["sieve"](limit), ORDER["trial_primes"](limit)
    table, columns = ORDER["square_rows"](left), ORDER["euler_columns"](right)
    roots = {p: {k * k % p: k for k in range(1, (p + 1) // 2)} for p in left[1:]}
    factors: dict[int, int] = {}
    value = 1
    data: dict[tuple[int, int, int], Patterns] = {}
    for n in range(2, limit + 1):
        value *= n
        ORDER["update"](factors, n, right)
        if n < FIRST:
            continue
        primes = tuple(p for p in left if p <= n)
        record = ORDER["by_rows"](n, primes, table)
        other = ORDER["by_columns"](tuple(sorted(factors)), columns, factors, value)
        ORDER["verify"](n, record, other)
        for u, words in enumerate(record.selected[:2]):
            if len(words) == 1:
                continue
            rows = classification(record.d, primes, u, roots)
            alt = alternative(other.d, tuple(sorted(factors)), u)
            size = len(record.selected[u + 1]) // len(words)
            for d in sorted(words - {1}):
                if u == 0 and record.d % d:
                    continue
                patterns = compare(d, primes, rows, alt, roots)
                check(len(patterns) in (0, size), "dimension formula")
                data[n, u, d] = patterns
    return data


################################################################
def main() -> None:
    """Report surviving vector and assignment counts by level."""
    data = replay(LAST)
    for u in (0, 1):
        records = {(n, d): x for (n, j, d), x in data.items() if j == u}
        retained = {k: v for k, v in records.items() if v}
        indices = sorted({n for n, _ in retained})
        print("level", u, "input", len(records), "remaining", len(retained))
        print("indices", len(indices), indices)
        print("patterns", sum(map(len, retained.values())))
        print("maximum", max(map(len, retained.values())))
    for key in [(4, 0, 3), (5, 0, 6), (7, 1, 14), (19, 0, 55), (22, 0, 42)]:
        print(key, sorted(data[key]))


if __name__ == "__main__":
    main()
