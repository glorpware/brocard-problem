"""Lift bases of ramified relations in a real quadratic field using norm equations."""

# --- Imports --- #
import sys
from dataclasses import dataclass
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from conic_points import Basis, RootTable, add, check, impose, pairing, reduce_basis

# --- Configuration --- #
SEARCH = (0, 1, -1, 2, -2, 3, -3)
DYADIC_POWER = 12

# --- Types --- #
type Pair = tuple[int, int]
type Expression = tuple[tuple[Pair, int], ...]
type Primes = tuple[int, ...]


################################################################
@dataclass(frozen=True)
class Field:
    """A squarefree radicand with the complete ramified list and square roots."""

    d: int
    ramified: Primes
    roots: RootTable
    trace: int
    constant: int


################################################################
@dataclass(frozen=True)
class Ideal:
    """A primitive ideal (t, omega - r) with monic relation omega² = trace omega + c."""

    t: int
    r: int


################################################################
@dataclass(frozen=True)
class Lift:
    """Keep (word, z, tail) with (z) = J_word - (-2)^level tail modulo rationals."""

    word: int
    terms: Expression
    tail: Ideal


################################################################
@dataclass(frozen=True)
class Step:
    """The new lifts are independent on projection, in addition to the older doubles."""

    level: int
    older: tuple[Lift, ...]
    current: tuple[Lift, ...]


# --- Integral basis and ideals --- #


################################################################
def field(d: int, primes: Primes, roots: RootTable) -> Field:
    """Use omega = (1 + sqrt(d))/2 when d is 1 modulo 4, otherwise sqrt(d)."""
    trace = int(d % 4 == 1)
    constant = (d - 1) // 4 if trace else d
    delta = d if trace else 4 * d
    ramified = tuple(p for p in primes if delta % p == 0)
    check(d > 1 and prod(p for p in ramified if d % p == 0) == d, "bad radicand")
    return Field(d, ramified, roots, trace, constant)


################################################################
def times(f: Field, a: Pair, b: Pair) -> Pair:
    """Multiply in the maximal order."""
    x, y = a
    u, v = b
    return x * u + f.constant * y * v, x * v + y * (u + f.trace * v)


################################################################
def norm(f: Field, a: Pair) -> int:
    """Return the signed norm of an integral pair."""
    x, y = a
    return x * (x + f.trace * y) - f.constant * y * y


################################################################
def normalize(f: Field, generators: list[Pair], index: int) -> Ideal:
    """Divide out rational content and identify the remaining cyclic quotient."""
    minors: list[int] = []
    content = 0
    for i, (x, y) in enumerate(generators):
        content = gcd(content, x, y)
        minors.extend(x * v - y * u for u, v in generators[:i])
    check(gcd(*minors) == index > 0, "ideal index")
    check(index % content**2 == 0, "content")
    t = index // content**2
    # In the primitive lattice a Bezout combination has omega coefficient 1.
    a, b = 0, t
    for x, y in generators:
        u, v = x // content, y // content
        while v:
            q = b // v
            a, b, u, v = u, v, a - q * u, b - q * v
    check(abs(b) == 1, "noncyclic quotient")
    r = (-a * b) % t
    check((r * (r - f.trace) - f.constant) % t == 0, "nonroot")
    check(all((x + y * r) % (t * content) == 0 for x, y in generators), "orientation")
    return Ideal(t, r)


################################################################
def compose(f: Field, a: Ideal, b: Ideal) -> Ideal:
    """Form all four products of the two ideal bases."""
    cross = times(f, (-a.r, 1), (-b.r, 1))
    columns = [(a.t * b.t, 0), (-a.t * b.r, a.t), (-b.t * a.r, b.t), cross]
    return normalize(f, columns, a.t * b.t)


################################################################
def combined_root(f: Field, tail: Ideal, word: int) -> int:
    """Combine the split orientation and the unique roots at ramified primes."""
    even_root = word // 2 if word % 2 == 0 and f.d % 2 else 0
    r = pow(2, -1, word) if f.trace else even_root
    t = tail.t
    offset = (r - tail.r) * pow(t, -1, word) % word
    return tail.r + t * offset


################################################################
def quotient_root(f: Field, tail: Ideal, word: int, value: Pair, z: int) -> Ideal:
    """Certify a positive element and take the ideal square root without factoring z."""
    x, y = value
    m = tail.t * word
    r = combined_root(f, tail, word)
    check(2 * x + f.trace * y > 0 and norm(f, value) == m * z**2, "wrong norm")
    h = x * (f.trace - r) - f.constant * y
    k = -(x + r * y)
    check(h % m == k % m == 0, "element outside ideal")
    square = normalize(f, [value, (h // m, k // m)], z**2)
    root = isqrt(square.t)
    check(root**2 == square.t, "nonsquare quotient")
    check(gcd(root, 2 * f.d if not f.trace else f.d) == 1, "ramified tail")
    result = Ideal(root, square.r % root)
    check(compose(f, result, result) == square, "wrong ideal square")
    return result


# --- A norm point in the required ideal --- #


################################################################
def parity(basis: Basis, g: int, b: int, a: int) -> Basis:
    """Choose one compatible mod-2 lattice for the diagonal conic."""
    if g % 2 == 0:
        sub = impose(basis, (0, 1, 1), 2)
        return impose(sub, (1, 0, (a + b) // 2), 2)
    if b % 2 == 0:
        sub = impose(basis, (1, 0, 1), 2)
        return impose(sub, (0, 1, (g - a) // 2), 2)
    if a % 2 == 0:
        sub = impose(basis, (1, 1, 0), 2)
        return impose(sub, ((g - b) // 2, 0, 1), 2)
    return impose(basis, (1, 1, 1), 2)


################################################################
def solve(f: Field, tail: Ideal, word: int) -> tuple[Pair, Ideal]:
    """Find a witness on a reduced ternary lattice. Failure is a hard error."""
    g = gcd(f.d, word)
    b = f.d // g
    a = tail.t * (word // g)
    modulus = tail.t * (2 if tail.t % 2 == 0 else 1)
    root = 2 * tail.r - 1 if f.trace else tail.r
    s = (-root * pow(g, -1, modulus)) % modulus
    basis = [(modulus, 0, 0), (s, 1, 0), (0, 0, 1)]
    for p in f.ramified:
        if p == 2:
            continue
        if g % p == 0:
            t = f.roots[p][(-a * pow(b, -1, p)) % p]
            basis = impose(basis, (0, 1, t), p)
        else:
            t = f.roots[p][(a * pow(g, -1, p)) % p]
            basis = impose(basis, (1, 0, t), p)
    if tail.t % 2:
        basis = parity(basis, g, b, a)
    u, v, w = reduce_basis((g, b, a), basis)
    for i, j, k in product(SEARCH, repeat=3):
        vec = add(add(add((0, 0, 0), i, u), j, v), k, w)
        if not vec[2] or pairing((g, -b, -a), vec, vec):
            continue
        x, y = g * vec[0], vec[1]
        if x < 0:
            x, y = -x, -y
        value = (x - y, 2 * y) if f.trace else (x, y)
        return value, quotient_root(f, tail, word, value, abs(vec[2]))
    raise ArithmeticError(f"no norm witness found at {f.d=}, {tail=}, {word=}")


# --- Linear dependence and lifting --- #


################################################################
def genus(f: Field, t: int) -> int:
    """Pack odd ramified characters of a split norm or of one ramified prime."""
    column = 0
    for p in f.ramified:
        if p == 2:
            continue
        unit = -(f.d // p) if t == p else t
        check(unit % p != 0, "unstripped ramified factor")
        column = 2 * column + int(pow(unit, p // 2, p) != 1)
    return column


################################################################
def relations(columns: list[int], start: int) -> list[int]:
    """Keep dependencies with a new leading bit among the last columns."""
    pivots: dict[int, tuple[int, int]] = {}
    kernel: list[int] = []
    for i, column in enumerate(columns):
        row = column
        word = 1 << i
        while row:
            bit = row & -row
            if bit not in pivots:
                pivots[bit] = row, word
                break
            c, mask = pivots[bit]
            row ^= c
            word ^= mask
        if not row and i >= start:
            kernel.append(word)
    return kernel


################################################################
def initial(f: Field) -> Step:
    """Solve once per basis element of the first ramified kernel."""
    columns = [genus(f, p) for p in f.ramified]
    lifts: list[Lift] = []
    for mask in relations(columns, 0):
        word = prod(p for j, p in enumerate(f.ramified) if mask >> j & 1)
        value, tail = solve(f, Ideal(1, 0), word)
        lifts.append(Lift(word, ((value, 1),), tail))
    check(bool(lifts), "missing initial relation")
    return Step(1, (), tuple(lifts))


################################################################
def double(f: Field, lift: Lift) -> Lift:
    """Double the element and invert its tail, with trivial projected word."""
    terms = tuple((x, 2 * a) for x, a in lift.terms)
    t = lift.tail.t
    inverse = Ideal(t, (f.trace - lift.tail.r) % t)
    return Lift(1, terms, inverse)


################################################################
def combine(f: Field, group: list[Lift], correction: int, level: int) -> Lift:
    """Extend a combination having trivial genus after the ramified adjustment."""
    exponents: dict[Pair, int] = {}
    tail = Ideal(1, 0)
    word = 1
    for term in group:
        word = word * term.word // gcd(word, term.word) ** 2
        tail = compose(f, tail, term.tail)
        for x, a in term.terms:
            exponents[x] = exponents.get(x, 0) + a
    value, target = solve(f, tail, correction)
    exponents[value] = exponents.get(value, 0) + (-2) ** level
    return Lift(word, tuple(exponents.items()), target)


################################################################
def advance(f: Field, step: Step) -> Step:
    """Use all old tail signs, solving only for a basis of the next projection."""
    base = len(f.ramified)
    all_lifts = step.older + step.current
    columns = [genus(f, p) for p in f.ramified]
    columns.extend(genus(f, term.tail.t) for term in all_lifts)
    new: list[Lift] = []
    for mask in relations(columns, base + len(step.older)):
        word = prod(p for j, p in enumerate(f.ramified) if mask >> j & 1)
        chosen = [t for i, t in enumerate(all_lifts, base) if mask >> i & 1]
        new.append(combine(f, chosen, word, step.level))
    check(bool(new), "lost principal relation")
    return Step(step.level + 1, tuple(double(f, t) for t in all_lifts), tuple(new))


# --- Reduction at odd primes and at 2 --- #


################################################################
def power(f: Field, a: Pair, n: int, m: int) -> Pair:
    """Power a nonzero pair to a nonnegative exponent in the quotient ring."""
    check(n >= 0 and m > 1, "bad power arguments")
    result = (1, 0)
    while n:
        if n & 1:
            x, y = times(f, result, a)
            result = x % m, y % m
        x, y = times(f, a, a)
        a = x % m, y % m
        n //= 2
    return result


################################################################
def split_root(f: Field, p: int, m: int) -> int | None:
    """Select one of the two evaluations, or keep the entire local algebra."""
    if p == 2:
        if f.d % 8 != 1:
            return None
        r = 0
        precision = 2
        while precision < m:
            # At a simple dyadic root exactly one of the two next digits works.
            if (r * (r - 1) - f.constant) // precision % 2:
                r += precision
            precision *= 2
        check(r * (r - 1) % m == f.constant % m, "dyadic split root")
        return r
    square = f.roots[p].get(f.d % p)
    if square is None:
        return None
    return (square + 1) * pow(2, -1, p) % p if f.trace else square


################################################################
def angular(f: Field, value: Pair, p: int, m: int, root: int | None) -> Pair:
    """Remove valuations before dividing, even at split denominator primes."""
    x, y = value
    scale = gcd(x, y)
    check(scale > 0, "zero element")
    x, y = x // scale, y // scale
    unit = norm(f, (x, y))
    check(unit != 0, "zero local norm")
    divisor = 1
    while unit % p == 0:
        unit //= p
        divisor *= p
    if root is not None:
        # At least one coordinate of a primitive pair is a unit. The unit
        # part of the norm recovers the other without a high precision lift.
        direct = (x + y * root) % m
        if direct % p:
            return direct**2 * pow(unit, -1, m) % m, 0
        other = (x + y * (f.trace - root)) % m
        return unit * pow(other, -2, m) % m, 0
    a, b = times(f, (x, y), (x, y))
    check(a % divisor == b % divisor == 0, "unequal local valuations")
    inverse = pow(unit, -1, m)
    return (a // divisor) * inverse % m, (b // divisor) * inverse % m


################################################################
def evaluate(f: Field, terms: Expression, p: int, m: int) -> Pair:
    """Multiply the angular quotients of the signed factors in one local ring."""
    root = split_root(f, p, m)
    result = (1, 0)
    for value, exponent in terms:
        x, y = value
        # Conjugation inverts the quotient. This also handles negative powers
        # in a chosen scalar component at a split prime.
        element = (x + f.trace * y, -y) if exponent < 0 else value
        ratio = angular(f, element, p, m, root)
        factor = power(f, ratio, abs(exponent), m)
        a, b = times(f, result, factor)
        result = a % m, b % m
    return result


################################################################
def order_bound(f: Field, p: int) -> int:
    """Return the size of the norm-one group at an odd unramified prime."""
    return p - 1 if f.d % p in f.roots[p] else p + 1


################################################################
def local_height(f: Field, lift: Lift, p: int) -> int:
    """Count squarings after removing the odd part of the group order."""
    if f.d % p == 0:
        # Fix: the tree already reads this bit from the word. Use the actual
        # element here. Frobenius kills the square-zero part of the local ring.
        sign = power(f, evaluate(f, lift.terms, p, p), p, p)
        check(sign in {(1, 0), (p - 1, 0)}, "ramified sign")
        return int(sign[0] != 1)
    m = order_bound(f, p)
    cap = m & -m
    z = power(f, evaluate(f, lift.terms, p, p), m // cap, p)
    for j in range(cap.bit_length()):
        if z == (1, 0):
            return j
        z = power(f, z, 2, p)
    raise ArithmeticError("order outside the norm-one group")


################################################################
def precision(f: Field, primes: Primes) -> int:
    """Cover every odd test and the exponent of the dyadic group modulo 4."""
    orders = [order_bound(f, p) for p in primes[1:] if f.d % p]
    return max([2] + [(m & -m).bit_length() - 1 for m in orders])


################################################################
def dyadic(f: Field, lift: Lift, bits: int) -> tuple[int, Pair]:
    """Read the exact depth if visible and the odd-order-free ratio modulo 4."""
    modulus = 1 << (bits + 2)
    u = evaluate(f, lift.terms, 2, modulus)
    x, y = power(f, u, DYADIC_POWER, modulus)
    depth = gcd(x - 1, y, modulus).bit_length() - 1
    check(depth >= 2, "bad dyadic component")
    return depth, power(f, u, 3, 4)


################################################################
def span(step: Step) -> tuple[int, ...]:
    """List actual nonidentity words for comparison with the tree search."""
    words = [1]
    for lift in step.current:
        d = lift.word
        words += [x * d // gcd(x, d) ** 2 for x in words]
    check(len(set(words)) == len(words), "dependent lift basis")
    return tuple(sorted(words[1:]))


################################################################
def profile(
    f: Field, primes: Primes
) -> tuple[list[tuple[int, ...]], tuple[int, ...], int, Pair, int]:
    """Stop when every odd height and the dyadic depth are certified."""
    step = initial(f)
    layers = [span(step)]
    while len(step.current) > 1:
        step = advance(f, step)
        layers.append(span(step))
    first = step.current[0].word
    bits = precision(f, primes)
    while True:
        while step.level < len(layers) + bits - 1:
            step = advance(f, step)
        (lift,) = step.current
        check(lift.word == first, "changed principal relation")
        depth, residue = dyadic(f, lift, bits)
        if depth < bits + 2:
            break
        bits += 1
    heights = tuple(local_height(f, lift, p) for p in primes[1:])
    count = sum(len(layer).bit_length() for layer in layers) + bits - 1
    return layers, heights, depth, residue, count
