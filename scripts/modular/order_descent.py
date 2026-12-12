"""Replay both power descents on the initial range left open by the order ranks."""

# --- Imports --- #
from dataclasses import dataclass
from math import factorial, prod
from pathlib import Path
from runpy import run_path

# --- Configuration --- #
FIRST = 4
LAST = 736
ORDER = run_path(str(Path(__file__).with_name("order_ranks.py")))
KNOWN = {4, 5, 7}


# --- Types --- #
type Rows = tuple[int, ...]
type Powers = dict[int, int]
type Congruences = list[tuple[int, int]]


################################################################
@dataclass(frozen=True)
class Residue:
    """The unique candidate in a period, and whether the period suffices."""

    d: int
    level: int
    value: int
    period: int
    sufficient: bool
    hit: bool
    fits: bool
    dyadic: bool


################################################################
@dataclass(frozen=True)
class Evidence:
    """Mass bound, primitive candidates and first square-root candidates."""

    mass: int
    primitive: bool
    no_high: bool
    tests: tuple[Residue, ...]


# --- Helpers --- #


################################################################
def ensure(ok: bool, message: str) -> None:
    """Fail closed even if interpreter assertions have been removed."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def combine(congruences: Congruences) -> tuple[int, int]:
    """Solve incrementally with pairwise coprime moduli."""
    value, period = 0, 1
    for target, block in congruences:
        k = (target - value) * pow(period, -1, block) % block
        value += period * k
        period *= block
    return value, period


################################################################
def project(congruences: Congruences) -> tuple[int, int]:
    """Sum the orthogonal idempotents of the residue ring."""
    period = prod(block for _, block in congruences)
    value = 0
    for target, block in congruences:
        other = period // block
        value += target * other * pow(other, -1, block)
    return value % period, period


# --- First method, level groups and residues --- #


################################################################
def legendre(x: int, p: int) -> int:
    """Return a sign at a unit using Euler powers."""
    symbol = pow(x, (p - 1) // 2, p)
    ensure(symbol in (1, p - 1), "nonunit")
    return 1 if symbol == 1 else -1


################################################################
def level_blocks(disc: int, factors: Powers) -> tuple[Powers, Powers]:
    """Split the first two levels by the order of the norm-one group."""
    first: Powers = {}
    second: Powers = {}
    for p, e in factors.items():
        if p == 2:
            continue
        if disc % p == 0:
            first[p] = p**e
            continue
        m = p - legendre(disc, p)
        if m % 4:
            first[p] = p**e
        elif m % 8:
            second[p] = p ** (e // 2)
    return first, second


################################################################
def by_levels(
    n: int, disc: int, primitive: Rows, doubled: Rows, factors: Powers
) -> Evidence:
    """Solve directly for a=(m-1)/2 or for the positive square root t."""
    value = factorial(n)
    first, second = level_blocks(disc, factors)
    w = prod(first.values())
    small = 4 * w * (w + 1)
    records: list[Residue] = []
    for level, candidates in enumerate((primitive, doubled)):
        for d in candidates:
            equations: Congruences = []
            for p, block in first.items():
                minus = d % p == 0 if disc % p == 0 else legendre(d, p) < 0
                low = 1 if level else 0
                equations.append((-1 if minus else low, block))
            if level:
                for p, root in second.items():
                    if legendre(d, p) < 0:
                        equations.append((0, root))
            x, period = combine(equations)
            if level:
                unique = period**4 >= value
                hit = x > 1 and 4 * x**2 * (x**2 - 1) == value
            else:
                unique = small > value
                hit = x > 0 and 4 * x * (x + 1) == value
            a = x**2 - 1 if level else x
            fits = a > 0 and 4 * a * (a + 1) <= value
            two = 2 ** (factors[2] - 2)
            dyadic = (a * (a + 1)) % two == 0
            records.append(Residue(d, level, x, period, unique, hit, fits, dyadic))
    return Evidence(w, small > value, 4 * small * (small + 1) > value, tuple(records))


# --- Second method, stripped units and simultaneous projections --- #


################################################################
def by_units(
    value: int, primitive: Rows, doubled: Rows, squares: dict[int, set[int]]
) -> Evidence:
    """Recover the sign of 2a+1 and the root using stripped factorials."""
    first: Powers = {}
    second: Powers = {}
    for p, units in squares.items():
        if value % p:
            continue
        unit = value
        power = 1
        e = 0
        while unit % p == 0:
            unit //= p
            power *= p
            e += 1
        if e % 2 or -unit % p not in units:
            first[p] = power
        elif p % 8 in (3, 5):
            second[p] = p ** (e // 2)
    w = prod(first.values())
    unique_a = w * (w + 1) > value // 4
    no_high = 16 * w * (w + 1) * (2 * w + 1) ** 2 > value
    records: list[Residue] = []
    for level, candidates in enumerate((primitive, doubled)):
        for d in candidates:
            eqs = [(1 if d % p in squares[p] else -1, b) for p, b in first.items()]
            if level:
                for p, b in second.items():
                    if d % p not in squares[p]:
                        eqs.append((0, b))
            sign, period = project(eqs)
            if level:
                x = sign
                unique = period * period >= -(-value // (period * period))
                m = x * x * 2 - 1
            else:
                x = (sign - 1) * pow(2, -1, period) % period
                unique = unique_a
                m = 2 * x + 1
            hit = m > 1 and (m - 1) * (m + 1) == value
            fits = m > 1 and m * m <= value + 1
            dyadic = (m * m - 1) % (value & -value) == 0
            records.append(Residue(d, level, x, period, unique, hit, fits, dyadic))
    return Evidence(w, unique_a, no_high, tuple(records))


# --- Replay --- #


################################################################
def replay(limit: int) -> dict[int, Evidence]:
    """Use both B5.18 constructions and compare every intermediate certificate."""
    left, right = ORDER["sieve"](limit), ORDER["trial_primes"](limit)
    rows, columns = ORDER["square_rows"](left), ORDER["euler_columns"](right)
    squares = {p: {k * k % p for k in range(1, p)} for p in right if p > 2}
    value = 1
    factors: Powers = {}
    result: dict[int, Evidence] = {}
    for n in range(2, limit + 1):
        value *= n
        ORDER["update"](factors, n, right)
        if n < FIRST:
            continue
        primes = tuple(p for p in left if p <= n)
        record = ORDER["by_rows"](n, primes, rows)
        other = ORDER["by_columns"](tuple(sorted(factors)), columns, factors, value)
        ORDER["verify"](n, record, other)
        f2, f3, _ = record.selected
        primitive = tuple(sorted(d for d in f2 if d != 1 and record.d % d == 0))
        doubled = tuple(sorted(f3 - {1}))
        floors = {p: ORDER["floor_exponent"](n, p) for p in primes}
        first = by_levels(n, record.d, primitive, doubled, floors)
        second = by_units(value, primitive, doubled, squares)
        ensure(first == second, f"power-test mismatch at {n}")
        if n in KNOWN:
            ensure(any(t.hit or not t.sufficient for t in first.tests), f"lost {n}")
        result[n] = first
    return result


################################################################
def main() -> None:
    """Separate rank and size survivors, exact hits and inconclusive cases."""
    data = replay(LAST)
    print("first, last, indices", FIRST, LAST, len(data))
    print("first modulus too small", [n for n, x in data.items() if not x.primitive])
    print("higher powers unresolved", [n for n, x in data.items() if not x.no_high])
    rank_only = [
        n
        for n, x in data.items()
        if not x.no_high or any(not t.level or not x.primitive for t in x.tests)
    ]
    print("mass and ranks", len(rank_only), rank_only)
    for level in (0, 1):
        rows = [(n, t) for n, v in data.items() for t in v.tests if t.level == level]
        print("level", level, "records", len(rows))
        print("direct hits", [(n, t.d, t.value) for n, t in rows if t.hit])
        print("inconclusive", [(n, t.d) for n, t in rows if not t.sufficient])
    remaining: list[int] = []
    for n, rec in data.items():
        ordinary = [t for t in rec.tests if t.level == 0 or not rec.primitive]
        possible = False
        for t in ordinary:
            if t.fits and t.sufficient:
                print("fits", n, t.level, t.d, t.value, "dyadic", t.dyadic)
            if (t.fits and t.dyadic) or not t.sufficient:
                possible = True
        if not rec.no_high or possible:
            remaining.append(n)
    print("remaining", remaining)
    ensure(set(remaining) >= KNOWN, "missing Brown pair")


if __name__ == "__main__":
    main()
