"""Check ramified divisibility by a separate tree of oriented ideal square roots."""

# --- Imports --- #
import sys
from dataclasses import dataclass
from itertools import product
from math import gcd, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from conic_points import Basis, RootTable, add, check, impose, reduce_basis
from order_ranks import row_solutions

# --- Configuration --- #
COEFFICIENTS = (0, -1, 1, -2, 2, -3, 3)

# --- Types --- #
type Pair = tuple[int, int]
type PathValues = tuple[Pair, ...]
type Primes = tuple[int, ...]


################################################################
@dataclass(frozen=True)
class Search:
    """One genus matrix with all ramified prime columns, including a possible 2."""

    d: int
    ramified: Primes
    tests: Primes
    rows: tuple[int, ...]
    squares: RootTable


# --- Genus preimages --- #


################################################################
def build(d: int, primes: Primes) -> Search:
    """Build the binary equations directly with square tables, highest roots first."""
    tests = tuple(p for p in primes[1:] if d % p == 0)
    ramified = tests if d % 4 == 1 else (*tests, 2)
    roots: RootTable = {}
    equations: list[int] = []
    for p in tests:
        table = {i**2 % p: i for i in range(1, p)}
        roots[p] = table
        row = 0
        for j, q in enumerate(ramified, 1):
            value = -(d // p) if p == q else q
            if value % p not in table:
                row |= 1 << j
        equations.append(row)
    return Search(d, ramified, tests, tuple(equations), roots)


################################################################
def choices(f: Search, norm: int) -> list[int]:
    """List every ramified correction that puts an ideal in twice the group."""
    equations: list[int] = []
    for p, row in zip(f.tests, f.rows, strict=True):
        check(norm % p != 0, "tree tail ramified")
        equations.append(row | int(norm % p not in f.squares[p]))
    masks = row_solutions((2 << len(f.ramified)) - 1, equations)
    result: list[int] = []
    for mask in masks:
        if mask % 2:
            result.append(prod(q for j, q in enumerate(f.ramified, 1) if mask >> j & 1))
    return sorted(result)


# --- Independent reconstruction of the square ideal --- #


################################################################
def multiply(a: Pair, b: Pair, trace: int, c: int) -> Pair:
    """Multiply two power basis vectors using three scalar products."""
    x, y = a
    u, v = b
    low, high = x * u, y * v
    return low + c * high, (x + y) * (u + v) - low + (trace - 1) * high


################################################################
def reconstruct(columns: list[Pair], z: int, trace: int, c: int) -> Pair:
    """Extract the square root from four generators and an exact square index."""
    content = gcd(*(gcd(x, y) for x, y in columns))
    check(z % content == 0, "nonintegral square-root norm")
    t = z // content
    a, b = 0, 0
    determinant = 0
    for i, (x, y) in enumerate(columns):
        for u, v in columns[:i]:
            determinant = gcd(determinant, x * v - y * u)
        # Compute a vector in the column span whose second coordinate is
        # the gcd of all second coordinates considered so far.
        while b:
            x, y, a, b = a, b, x - (y // b) * a, y % b
        a, b = x, y
    check(determinant == z * z, "index of the quotient")
    check(abs(b) == content, "imprimitive ideal after normalization")
    r = (-a // b) % (t * t)
    check((r**2 - trace * r - c) % (t * t) == 0, "bad lifted root")
    for x, y in columns:
        check((x + y * r) % (t * z) == 0, "ideal orientation")
    check(gcd(2 * r - trace, t) == 1, "tail ramification")
    return t, r % t


################################################################
def next_ideal(d: int, tail: Pair, word: int, value: Pair, z: int) -> Pair:
    """Multiply the element by both conjugate bases instead of combining roots."""
    t, r = tail
    x, y = value
    trace = int(d % 4 == 1)
    c = (d - trace) // (4 if trace else 1)
    check(x > 0 and z > 0 and x**2 - d * y**2 == t * word * z**2, "wrong conic")
    element = (x - y, 2 * y) if trace else value
    w = (word + 1) // 2 if trace else d % word
    check((w**2 - trace * w - c) % word == 0, "ramified root")
    columns: list[Pair] = []
    for a in ((word, 0), (trace - w, -1)):
        left = multiply(element, a, trace, c)
        for b in ((t, 0), (trace - r, -1)):
            u, v = multiply(left, b, trace, c)
            check(u % (word * t) == v % (word * t) == 0, "bad oriented point")
            columns.append((u // (word * t), v // (word * t)))
    return reconstruct(columns, z, trace, c)


# --- Tree of conics --- #


################################################################
def point_lattice(f: Search, tail: Pair, g: int, b: int, a: int) -> Basis:
    """Use reversed local equations and the larger of the two modular roots."""
    t, r = tail
    ratio = (1 - 2 * r) if f.d % 4 == 1 else -r
    width = t * gcd(2, t)
    residue = ratio * pow(g, -1, width) % width
    basis = [(residue, 1, 0), (width, 0, 0), (0, 0, 1)]
    for p in reversed(f.tests):
        if b % p == 0:
            s = f.squares[p][a * pow(g, -1, p) % p]
            basis = impose(basis, (1, 0, s), p)
        else:
            s = f.squares[p][-a * pow(b, -1, p) % p]
            basis = impose(basis, (0, 1, s), p)
    if t % 2 == 0:
        return basis
    if a % 2 == 0:
        rows = [((g - b) // 2, 0, 1), (1, 1, 0)]
    elif b % 2 == 0:
        rows = [(0, 1, (g - a) // 2), (1, 0, 1)]
    elif g % 2 == 0:
        rows = [(1, 0, (a + b) // 2), (0, 1, 1)]
    else:
        rows = [(1, 1, 1)]
    for row in rows:
        basis = impose(basis, row, 2)
    return basis


################################################################
def descend(f: Search, tail: Pair, word: int) -> tuple[Pair, Pair]:
    """Exhibit and certify one point. No failure can prune a branch."""
    g = gcd(f.d, word)
    b = f.d // g
    a = word // g * tail[0]
    basis = point_lattice(f, tail, g, b, a)
    u, v, w = reduce_basis((g, b, a), basis)
    for k, j, i in product(COEFFICIENTS, repeat=3):
        x, y, z = add(add(add((0, 0, 0), k, w), j, v), i, u)
        if z and g * x**2 == b * y**2 + a * z**2:
            pair = (g * abs(x), y if x > 0 else -y)
            return pair, next_ideal(f.d, tail, word, pair, abs(z))
    raise ArithmeticError(f"unresolved conic {f.d=}, {tail=}, {word=}")


################################################################
def extend(f: Search, tail: Pair, word: int, length: int) -> PathValues | None:
    """Return one valid branch or exhaust all subsequent ramified corrections."""
    point, child = descend(f, tail, word)
    if length == 1:
        return (point,)
    for option in choices(f, child[0]):
        branch = extend(f, child, option, length - 1)
        if branch is not None:
            return (point, *branch)
    return None


################################################################
def filtration(f: Search) -> list[tuple[int, ...]]:
    """Record all nonidentity words with enough class-group divisibility."""
    words = tuple(d for d in choices(f, 1) if d > 1)
    layers = [words]
    while len(words) > 1:
        next_layer: list[int] = []
        for d in words:
            if extend(f, (1, 0), d, len(layers) + 1) is not None:
                next_layer.append(d)
        words = tuple(next_layer)
        check(bool(words), "empty tree")
        layers.append(words)
    check(len(words) == 1, "missing ramified principal word")
    return layers


# --- Residue checks without basis lifts --- #


################################################################
def valuation(n: int, p: int) -> int:
    """Extract the exact exponent of a nonzero integer."""
    check(n != 0, "valuation of zero")
    j = 0
    while n % p == 0:
        n //= p
        j += 1
    return j


################################################################
def padic_root(d: int, p: int, digits: int, start: int) -> int:
    """Lift sqrt(d) itself, fixing the negative root modulo 4 for split 2."""
    root = start
    modulus = p
    if p == 2:
        root, modulus = 3, 8
    for _ in range(valuation(modulus, p), digits + int(p == 2)):
        error = (d - root**2) // modulus
        if p == 2:
            root += error % 2 * (modulus // 2)
        else:
            root += error * pow(2 * root, -1, p) % p * modulus
        modulus *= p
    check((root**2 - d) % modulus == 0, "lift did not reach precision")
    return root


################################################################
def components(
    d: int, path: PathValues, p: int, digits: int, start: int
) -> tuple[int, int]:
    """Evaluate the two split components separately to their first unit digits."""
    needed = max(valuation(x * x - d * y * y, p) for x, y in path)
    root = padic_root(d, p, digits + needed, start)
    m = p**digits
    left = right = 1
    for x, y in reversed(path):
        a, b = x + y * root, x - y * root
        u = a // p ** valuation(a, p)
        v = b // p ** valuation(b, p)
        left, right = u * right**2 % m, v * left**2 % m
    return left, right


################################################################
def field_height(d: int, path: PathValues, p: int) -> int:
    """At an inert prime test when a power of the element becomes rational."""
    a, b = 1, 0
    for x, y in reversed(path):
        common = gcd(x, y)
        x, y = x // common, y // common
        u, v = a**2 + d * b**2, -2 * a * b
        a, b = (x * u + d * y * v) % p, (x * v + y * u) % p
    check(a != 0 or b != 0, "zero in the residue field")
    bound = valuation(p + 1, 2)
    odd = (p + 1) >> bound
    u, v = 1, 0
    for digit in bin(odd)[2:]:
        u, v = (u**2 + d * v**2) % p, 2 * u * v % p
        if digit == "1":
            u, v = (a * u + d * b * v) % p, (a * v + b * u) % p
    for j in range(bound + 1):
        if v == 0:
            return j
        u, v = (u**2 + d * v**2) % p, 2 * u * v % p
    raise ArithmeticError("inert height")


################################################################
def order_bits(d: int, path: PathValues, p: int, delta: int) -> int:
    """Read the ramified sign, split ratio order or inert scalar return."""
    if d % p == 0:
        return int(delta % p == 0)
    root = next((i for i in range(1, p) if (i * i - d) % p == 0), 0)
    if not root:
        return field_height(d, path, p)
    first, second = components(d, path, p, 1, root)
    m = p - 1
    while m % 2 == 0 and pow(first, m // 2, p) == pow(second, m // 2, p):
        m //= 2
    return valuation(m, 2)


################################################################
def nonsplit_ratio(d: int, path: PathValues, modulus: int) -> Pair:
    """Form the entire signed product over the integers before dividing locally."""
    a, b = 1, 0
    for x, y in reversed(path):
        u, v = a**2 + d * b**2, -2 * a * b
        a, b = x * u + d * y * v, x * v + y * u
    denominator = a * a - d * b * b
    low = denominator & -denominator
    x, y = a * a + d * b * b, 2 * a * b
    if d % 4 == 1:
        x, y = x - y, 2 * y
    check(low > 0 and x % low == y % low == 0, "nonintegral quotient")
    factor = pow(denominator // low, -1, modulus)
    return x // low * factor % modulus, y // low * factor % modulus


################################################################
def at_two(d: int, path: PathValues, bits: int) -> tuple[int, Pair]:
    """Compute powers by direct repeated multiplication in the integral basis."""
    m = 2 ** (bits + 2)
    if d % 8 == 1:
        x, y = components(d, path, 2, bits + 2, 3)
        base = (x * pow(y, -1, m) % m, 0)
    else:
        base = nonsplit_ratio(d, path, m)
    trace = int(d % 4 == 1)
    c = (d - trace) // (4 if trace else 1)
    u = (1, 0)
    for _ in range(3):
        u = multiply(u, base, trace, c)
    x, y = multiply(u, u, trace, c)
    a, b = multiply((x, y), (x, y), trace, c)
    depth = min(valuation((a - 1) % m + m, 2), valuation(b % m + m, 2))
    return depth, (u[0] % 4, u[1] % 4)


################################################################
def measures(
    f: Search, primes: Primes, layers: list[tuple[int, ...]]
) -> tuple[tuple[int, ...], int, Pair]:
    """Reconstruct independently at a uniform initial depth for all primes."""
    (delta,) = layers[-1]
    # The prime bound covers both p-1 and p+1, in either splitting type.
    bits = max(2, (primes[-1] + 1).bit_length() - 1)
    while True:
        chain = extend(f, (1, 0), delta, len(layers) + bits - 1)
        if chain is None:
            raise ArithmeticError("principal chain ended")
        # Later factors would enter with exponent divisible by 2**bits.
        path = chain[:bits]
        depth, residue = at_two(f.d, path, bits)
        if depth < bits + 2:
            break
        bits += 1
    scores = tuple(order_bits(f.d, path, p, delta) for p in primes[1:])
    return scores, depth, residue
