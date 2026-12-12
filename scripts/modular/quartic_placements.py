"""Cross-check prescribed quartic lifts and the local fourth powers for 8..736."""

# --- Imports --- #
import sys
from dataclasses import dataclass
from hashlib import sha256
from math import factorial, gcd, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import conic_affine as conics
import conic_points as points
import order_ranks as ranks
from conic_affine import Rows
from conic_points import RootTable, Vector, check
from order_ranks import Primes

# --- Configuration --- #
FIRST = 8
LAST = 736
SEARCH = 32

# --- Types --- #
type Signs = frozenset[tuple[int, int]]


################################################################
@dataclass(frozen=True)
class Result:
    """Upper-class counts and the patterns on the dyadic and boundary primes."""

    n: int
    core: int
    classes: int
    refined: int
    free: int
    words: tuple[tuple[int, Signs, Signs], ...]


# --- Method A, one adapted point and the real norm tests --- #


################################################################
def adapted(primes: Primes, d: int, b: int, side: int, roots: RootTable) -> Vector:
    """Exhibit (12) by a rotation, rejecting any unsuccessful bounded search."""
    if b == 1:
        return 1, 0, 1
    a = d // b
    u, v, r = points.find_point(d, b, roots, 1)
    check(u % b == 0, "missing factor of B")
    support = prod(primes)
    for k in range(1, SEARCH + 1):
        for c, h in ((k, 1), (1, k)):
            factor, other = c * c - a * h * h, 2 * c * h
            x = abs(factor * r - other * a * v)
            y = abs(factor * v + other * r)
            z = (u // b) * (c * c + a * h * h)
            g = gcd(x, y, z)
            x, y, z = x // g, y // g, z // g
            if (
                gcd(x, support) == 1
                and (b * z * z if side else a * y * y) % 32 == 0
                and z
            ):
                check(x * x + a * y * y == b * z * z, "rotation error")
                return x, y, z
    raise ArithmeticError(f"no adapted point for {d=},{b=}")


################################################################
def dyadic_class(number: int) -> tuple[int, int]:
    """Record the valuation parity and the odd unit residue modulo eight."""
    if not number:
        raise ValueError("zero has no dyadic squareclass")
    power = (number & -number).bit_length() - 1
    return power % 2, number >> power & 7


################################################################
def real(
    primes: Primes, rows: Rows, b: int, sides: tuple[int, ...], roots: RootTable
) -> tuple[Signs, Signs]:
    """Use fourth powers in the norm torus, then add the correcting word at 2."""
    d = rows.disc
    w = sides[0]
    x, y, z = adapted(primes, d, b, w, roots)
    tests: list[int] = []
    read: dict[int, int] = {}
    for p in rows.ramified + rows.higher + rows.boundary:
        if p == 2:
            continue
        row = int(x % p not in roots[p])
        if d % p and conics.quartic(d, (b * z, y, x), p, d % p in roots[p]) < 0:
            row ^= 1
        for j, q in enumerate(rows.ramified, 1):
            value = q if p != q else -(d // p)
            row |= int(value % p not in roots[p]) << j
        if p in rows.boundary:
            read[p] = row
        else:
            tests.append(row)
    before: set[tuple[int, int]] = set()
    after: set[tuple[int, int]] = set()
    for word in ranks.row_solutions((2 << len(rows.ramified)) - 1, tests):
        if not word % 2:
            continue
        t = prod(q for j, q in enumerate(rows.ramified, 1) if word >> j & 1)
        mark = prod(p for p, r in read.items() if (word & r).bit_count() % 2)
        for side in sides:
            before.add((side, mark))
            if dyadic_class(t * x << (side + w)) in ((0, 1), dyadic_class(-d)):
                after.add((side, mark))
    return frozenset(before), frozenset(after)


# --- Method B, local squareclasses of a raw dihedral radicand --- #


################################################################
def primitive(d: int, b: int, primes: Primes) -> Vector:
    """Get any primitive integral certificate, without any local adjustment."""
    if b == 1:
        return 1, 0, 1
    negatives = {
        p: {(i * i) % p: (-i) % p for i in range(1, p // 2 + 1)} for p in primes[1:]
    }
    # Fix: the table already negates every root. A second minus undoes it.
    v, y, x = points.find_point(d, b, negatives, 1)
    g = gcd(x, y, v // b)
    x, y, z = x // g, y // g, v // b // g
    check(
        x * x + (d // b) * y * y == b * z * z and x > 0 and z > 0, "invalid raw point"
    )
    return x, y, z


################################################################
def local_two(d: int, b: int, point: Vector, side: int) -> int:
    """Use a rational radical at 2 with enough bits after at most one cancellation."""
    x, y, z = point
    radicand, other, extra = (-(d // b), y, 1) if side else (b, z, 2)
    # A square root modulo 64 fixes a genuine root up to sign modulo 32.
    # X and the other coefficient cannot both be even in a primitive triple.
    for s in range(1, 64, 2):
        value = x + other * s
        if (s * s - radicand) % 64 == 0 and value % 4:
            return extra * value
    raise ArithmeticError("no shallow branch at 2")


################################################################
def local_odd(d: int, b: int, point: Vector, p: int) -> int:
    """Return a unit representative of X+Y sqrt(-A) modulo squares at p."""
    x, y, z = point
    for radicand, other, extra in ((-(d // b), y, 1), (b, z, 2)):
        if radicand % p == 0:
            continue
        for s in range(1, p):
            if (s * s - radicand) % p == 0 and (x + other * s) % p:
                return extra * (x + other * s) % p
    raise ArithmeticError(f"no rational unit representative at {p=}")


################################################################
def split_two(d: int, value: int) -> bool:
    """Check triviality after either rational representative is cleared of squares."""
    # Fix: stripping square factors would never terminate at zero.
    if not value or d <= 0:
        raise ValueError("zero or invalid dyadic representative")
    for r in (value, -d * value):
        while r % 4 == 0:
            r //= 4
        if r % 8 == 1:
            return True
    return False


################################################################
def imaginary(
    primes: Primes, d: int, b: int, sides: tuple[int, ...]
) -> tuple[Signs, Signs]:
    """Twist the raw radical by all available classes using column reduction."""
    triple = primitive(d, b, primes)
    columns = [1, 2, *(p for p in primes[1:] if d % p == 0)]
    vectors = [0] * len(columns)
    read: dict[int, int] = {}
    for p in primes[1:]:
        if d % p and pow(-d, p // 2, p) != 1:
            continue
        value = local_odd(d, b, triple, p)
        # Strip the sign required at a ramified prime. At split primes
        # where 2 is nonsquare, read the upper-placement bit instead.
        if b % p == 0:
            value *= 2
        signs = 0
        for j, q in enumerate(columns):
            e = value if j == 0 else (q if q != p else -(d // p))
            signs |= int(pow(e, p // 2, p) == p - 1) << j
        if d % p and pow(2, p // 2, p) != 1:
            read[p] = signs
            continue
        for j in range(len(columns)):
            vectors[j] = 2 * vectors[j] + (signs >> j & 1)
    before: set[tuple[int, int]] = set()
    after: set[tuple[int, int]] = set()
    for word in ranks.column_solutions(list(enumerate(vectors))):
        if not word & 1:
            continue
        twist = prod(q for j, q in enumerate(columns) if word >> j & 1)
        mark = prod(p for p, r in read.items() if (word & r).bit_count() % 2)
        for side in sides:
            value = twist * local_two(d, b, triple, side) << side
            if d % 4 == 1:
                # The real field has no ramified 2 here. The parity of the
                # twist must be normalized even before comparing odd patterns.
                parity = value
                while parity % 4 == 0:
                    parity //= 4
                if parity % 2 == 0:
                    continue
            before.add((side, mark))
            if split_two(d, value):
                after.add((side, mark))
    return frozenset(before), frozenset(after)


# --- Cross-checks --- #


################################################################
def passes(d: int, b: int, primes: Primes) -> tuple[int, ...]:
    """Recover Q directly from local tests, returning the possible dyadic bits."""
    if d % b:
        return ()
    a = d // b
    for p in primes[1:]:
        if pow(b, p // 2, p) != 1 and pow(-a, p // 2, p) != 1:
            return ()
    return tuple(side for side, s in enumerate((b, -a)) if s % 8 == 1)


################################################################
def check_index(
    n: int, primes: Primes, left: ranks.Profile, right: ranks.Profile, roots: RootTable
) -> Result:
    """Compare every class, every boundary pattern and the dimension predictions."""
    ranks.verify(n, left, right)
    d = left.d
    rows = conics.classification(d, primes, 0, roots)
    yt = {b for b in left.selected[0] if d % b == 0 and split_two(d, b)}
    ht = {(0, 1), (1, 1) if d % 8 == 7 else dyadic_class(-d)}
    zt = {b for b in left.selected[1] if dyadic_class(b) in ht}
    pairs = {b: bits for b in right.base if (bits := passes(d, b, primes))}
    check(set(pairs) == yt, "quadratic projection mismatch")
    words = []
    for b, sides in sorted(pairs.items()):
        before, after = real(primes, rows, b, sides, roots)
        check(
            (before, after) == imaginary(primes, d, b, sides), "different lift patterns"
        )
        check(after <= before, "lift added signs")
        check(not after or len(after) * len(yt) == len(zt), "refined count")
        check(b != 1 or bool(after), "identity lost")
        words.append((b, before, after))
    return Result(n, d, len(yt), len(zt), len(rows.higher), tuple(words))


################################################################
def collect(limit: int) -> list[Result]:
    """Run the two prime, valuation and elimination pipelines in parallel order."""
    a, c = ranks.sieve(limit), ranks.trial_primes(limit)
    roots = {p: {i * i % p: i for i in range(1, p // 2 + 1)} for p in a[1:]}
    table, columns = ranks.square_rows(a), ranks.euler_columns(c)
    factors: dict[int, int] = {}
    results = []
    for n in range(2, limit + 1):
        ranks.update(factors, n, c)
        if n < FIRST:
            continue
        primes = tuple(p for p in a if p <= n)
        left = ranks.by_rows(n, primes, table)
        right = ranks.by_columns(tuple(sorted(factors)), columns, factors, factorial(n))
        results.append(check_index(n, primes, left, right, roots))
    return results


################################################################
def show(patterns: Signs) -> str:
    """Serialize a dyadic bit and a product of marked boundary primes."""
    return ",".join(f"{side}:{value}" for side, value in sorted(patterns)) or "-"


################################################################
def report(records: list[Result]) -> None:
    """Hash all patterns, including the trivial class and empty pattern sets."""
    lines = []
    n0 = n1 = n2 = n3 = 0
    before_count = after_count = 0
    print("n B before after")
    for record in records:
        for b, before, after in record.words:
            line = f"{record.n} {b} {show(before)} {show(after)}"
            lines.append(f"{record.core} {record.refined} {record.free} " + line + "\n")
            if b == 1:
                n3 += int(len(after) > 1)
                continue
            n0 += 1
            n1 += int(bool(before))
            n2 += int(bool(after))
            before_count += len(before)
            after_count += len(after)
            print(line)
    print("indices and class rows", len(records), len(lines))
    print("nontrivial Q, odd, refined", n0, n1, n2)
    print("nontrivial patterns before and after", before_count, after_count)
    print("multiple refined patterns over B=1", n3)
    print("SHA-256", sha256("".join(lines).encode("ascii")).hexdigest())


# --- Entry point --- #


if __name__ == "__main__":
    report(collect(LAST))
