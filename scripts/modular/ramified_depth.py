"""Cross-check ramified words, every odd order height and dyadic depth for 4..736."""

# --- Imports --- #
import hashlib
import json
import sys
from collections import Counter
from dataclasses import astuple, dataclass
from math import isqrt, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ramified_lifts as lifts
import ramified_tree as tree
from conic_points import RootTable, check
from order_ranks import Primes, floor_exponent, sieve, trial_primes, update

# --- Configuration --- #
FIRST = 4
DIRECT_LIMIT = 54
LAST = 736
SAMPLE = (4, 5, 7, 11, 40, 59, 96, 474, 511, 704, 727, 736)
EXPECTED = (4, 5, 7)

# --- Types --- #


################################################################
@dataclass(frozen=True)
class Record:
    """Canonical measured quantities, with primes in increasing order."""

    n: int
    d: int
    layers: list[tuple[int, ...]]
    heights: tuple[int, ...]
    depth: int
    cube: tuple[int, int]
    solves: int
    odd: tuple[int, ...]
    both: tuple[int, ...]
    top: int
    target: int
    assigned: bool


# --- Independent small controls --- #


################################################################
def pell(d: int) -> tuple[int, int]:
    """Find the smallest positive solution in the integer order by convergents."""
    base = isqrt(d)
    m, q, digit = 0, 1, base
    x, previous_x = digit, 1
    y, previous_y = 1, 0
    while x * x - d * y * y != 1:
        m = q * digit - m
        q = (d - m * m) // q
        digit = (base + m) // q
        x, previous_x = digit * x + previous_x, x
        y, previous_y = digit * y + previous_y, y
    return x, y


################################################################
def direct_order(d: int, x: int, y: int, p: int) -> int:
    """Multiply until the unit itself returns, including at a ramified prime."""
    a, b = 1, 0
    u, v = x % p, y % p
    for j in range(1, 2 * p + 1):
        a, b = (a * u + d * b * v) % p, (a * v + b * u) % p
        if a == 1 and not b:
            return (j & -j).bit_length() - 1
    raise ArithmeticError("no direct return")


################################################################
def direct(record: Record, primes: Primes) -> None:
    """The integer-order generator is an odd power, sufficient for all three tests."""
    d = record.d
    x, y = pell(d)
    (delta,) = record.layers[-1]
    q, rem = divmod(2 * (x + 1), delta)
    check(not rem and isqrt(q) ** 2 == q, "direct squareclass")
    scores = tuple(direct_order(d, x, y, p) for p in primes[1:])
    check(scores == record.heights, "direct heights")
    # For epsilon^6 = a + b sqrt(d), epsilon^12 - 1 = 2b sqrt(d) epsilon^6.
    b = 2 * (4 * x**3 - 3 * x) * (4 * x**2 - 1) * y
    check((b & -b).bit_length() == record.depth, "direct dyadic depth")


# --- Word filters --- #


################################################################
def dyadic_class(a: int) -> tuple[int, int]:
    """Encode the squareclass by parity of valuation and odd part modulo 8."""
    low = a & -a
    return (low.bit_length() - 1) % 2, (a // low) % 8


################################################################
def screens(
    n: int, d: int, words: tuple[int, ...], primes: Primes
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Apply the odd and dyadic tests of PRO-01 separately from class divisibility."""
    tests: list[int] = []
    for p in primes[1:]:
        symbol = pow(d, p // 2, p)
        if symbol and (p - (1 if symbol == 1 else -1)) % 8 == 0:
            tests.append(p)
    odd: list[int] = []
    both: list[int] = []
    allowed = {(0, 1), (1, 1) if d % 8 == 7 else dyadic_class(-d)}
    for word in words:
        if all(pow(word, p // 2, p) == 1 for p in tests):
            odd.append(word)
            if n < 8 or dyadic_class(word) in allowed:
                both.append(word)
    return tuple(odd), tuple(both)


################################################################
def canonical(d: int, cube: tuple[int, int]) -> tuple[int, int]:
    """Modulo 4 an odd power can exchange an order-four unit with its inverse."""
    x, y = cube
    inverse = ((x + int(d % 4 == 1) * y) % 4, -y % 4)
    return min(cube, inverse)


################################################################
def assignment(n: int, heights: tuple[int, ...], primes: Primes) -> bool:
    """Use only the order maxima for odd blocks, allowing either side at 2."""
    top = max(heights)
    upper = lower = 1
    for p, height in zip(primes[1:], heights, strict=True):
        if height == top:
            upper *= p ** floor_exponent(n, p)
        else:
            lower *= p ** floor_exponent(n, p)
    two = 1 << (floor_exponent(n, 2) - 2)
    return upper - two * lower == 1 or two * upper - lower == 1


# --- Cross-checks --- #


################################################################
def compare(
    n: int, primes: Primes, factors: dict[int, int], roots: RootTable
) -> Record:
    """Require the same groups and local readings from both implementations."""
    d = prod(p for p in primes if floor_exponent(n, p) % 2)
    other = prod(p for p, e in factors.items() if e % 2)
    check(other == d and set(primes) == set(factors), "factorial disagreement")
    f = lifts.field(d, primes, roots)
    layers, heights, depth, residue, solves = lifts.profile(f, primes)
    search = tree.build(other, tuple(sorted(factors)))
    paths = tree.filtration(search)
    check(paths == layers, f"{n} class layers")
    scores, b, cube = tree.measures(search, primes, paths)
    check(scores == heights and b == depth, f"{n} order heights or depth")
    code = canonical(d, residue)
    check(code == canonical(d, cube), f"{n} dyadic cube")
    odd, both = screens(n, d, layers[0], primes)
    (word,) = layers[-1]
    allowed = {(0, 1), (1, 1) if d % 8 == 7 else dyadic_class(-d)}
    threshold = 4 if d % 2 == 0 or d % 8 == 3 else 5
    check((dyadic_class(word) in allowed) == (depth >= threshold), "row vs depth")
    check(factors[2] == n - n.bit_count(), "dyadic factorial exponent")
    target = factors[2] // 2 + 2
    passed = assignment(n, heights, primes)
    record = Record(
        n,
        d,
        layers,
        heights,
        depth,
        code,
        solves,
        odd,
        both,
        max(scores),
        target,
        passed,
    )
    if n <= DIRECT_LIMIT:
        direct(record, primes)
    return record


################################################################
def collect(last: int) -> list[Record]:
    """Build the fields by Legendre floors and by factoring successive integers."""
    check(FIRST <= last <= LAST, "range")
    first = sieve(last)
    second = trial_primes(last)
    check(first == second, "primes")
    roots: RootTable = {}
    for p in first[1:]:
        roots[p] = {i**2 % p: i for i in range(1, p // 2 + 1)}
    factors: dict[int, int] = {}
    rows: list[Record] = []
    for n in range(2, last + 1):
        update(factors, n, second)
        if n >= FIRST:
            primes = tuple(p for p in first if p <= n)
            rows.append(compare(n, primes, factors, roots))
    return rows


# --- Reporting --- #


################################################################
def counts(rows: list[Record]) -> None:
    """Count surviving nonidentity words and individual distinguished classes."""
    total: list[int] = []
    for depth in range(max(len(r.layers) for r in rows)):
        total.append(sum(len(r.layers[min(depth, len(r.layers) - 1)]) for r in rows))
    print("indices, levels", len(rows), total)
    print("first singleton", sorted(Counter(len(r.layers) for r in rows).items()))
    print(
        "words passing odd, both",
        sum(len(r.odd) for r in rows),
        sum(len(r.both) for r in rows),
    )
    for label in ("odd", "both"):
        kept = [r.n for r in rows if r.layers[-1][0] in getattr(r, label)]
        print("true relation passing", label, len(kept), kept[-5:])
    print(
        "solves",
        sum(r.solves for r in rows),
        "odd entries",
        sum(len(r.heights) for r in rows),
    )


################################################################
def report(rows: list[Record]) -> None:
    """Print scope, controls, equality test, reconstruction and checksum."""
    counts(rows)
    counts([r for r in rows if r.odd])
    print("depth at two", sorted(Counter(r.depth for r in rows).items()))
    print("maximum at odd primes", sorted(Counter(r.top for r in rows).items()))
    print("deepest layers", [r.n for r in rows if len(r.layers) == 5])
    print(
        "depth floor",
        [r.n for r in rows if r.depth + (r.n + 1).bit_length() - 2 >= r.target],
    )
    hits = [r.n for r in rows if r.top and r.depth + r.top - 1 == r.target]
    print("matching depth", hits)
    passed = tuple(r.n for r in rows if r.assigned)
    check(passed == EXPECTED, "assignment controls")
    print("assignment", passed)
    for r in rows:
        if r.n in SAMPLE:
            print(
                "n, delta, max, depth, target",
                r.n,
                r.layers[-1][0],
                r.top,
                r.depth,
                r.target,
            )
    data = json.dumps([astuple(r) for r in rows], separators=(",", ":"))
    print("sha256", hashlib.sha256(data.encode("ascii")).hexdigest())


# --- Entry point --- #
if __name__ == "__main__":
    report(collect(LAST))
