"""Find and verify small rational generators for second order tests."""

# --- Imports --- #
from itertools import product
from math import gcd

# --- Types --- #
type Vector = tuple[int, int, int]
type Basis = list[Vector]
type RootTable = dict[int, dict[int, int]]


# --- Lattice search --- #


################################################################
def check(ok: bool, message: str) -> None:
    """Reject an invalid certificate even with optimization."""
    if not ok:
        raise ArithmeticError(message)


################################################################
def add(x: Vector, t: int, y: Vector) -> Vector:
    """Add an integral multiple of one vector to another."""
    return x[0] + t * y[0], x[1] + t * y[1], x[2] + t * y[2]


################################################################
def pairing(diag: Vector, x: Vector, y: Vector) -> int:
    """Integral bilinear form with a diagonal matrix."""
    a, b, c = diag
    return a * x[0] * y[0] + b * x[1] * y[1] + c * x[2] * y[2]


################################################################
def impose(basis: Basis, row: Vector, p: int) -> Basis:
    """Pass to the sublattice with a vanishing dot product modulo p."""
    image = [pairing((1, 1, 1), row, v) % p for v in basis]
    if not any(image):
        return basis
    index = next(i for i, t in enumerate(image) if t)
    inverse = pow(image[index], -1, p)
    v = basis[index]
    result = [
        add(w, -((s * inverse) % p), v) for w, s in zip(basis, image, strict=True)
    ]
    result[index] = add(v, p - 1, v)
    return result


################################################################
def constraints(g: int, b: int, a: int, roots: RootTable, sign: int) -> Basis:
    """Constrain g X^2 - b Y^2 - a Z^2 to vanish modulo twice g b a."""
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for p, table in roots.items():
        if g % p == 0:
            t = -a * pow(b, -1, p) % p
            basis = impose(basis, (0, 1, sign * table[t]), p)
        elif b % p == 0:
            t = a * pow(g, -1, p) % p
            basis = impose(basis, (1, 0, sign * table[t]), p)
    if g % 2 == 0:
        basis = impose(basis, (0, 1, 1), 2)
        return impose(basis, (1, 0, (a + b) // 2), 2)
    if b % 2 == 0:
        basis = impose(basis, (1, 0, 1), 2)
        return impose(basis, (0, 1, (g - a) // 2), 2)
    if a % 2 == 0:
        basis = impose(basis, (1, 1, 0), 2)
        return impose(basis, ((g - b) // 2, 0, 1), 2)
    return impose(basis, (1, 1, 1), 2)


################################################################
def nearest(num: int, den: int) -> int:
    """Use a deterministic nearest integer for either sign."""
    return (num + den // 2) // den


################################################################
def reduce_basis(diag: Vector, basis: Basis) -> Basis:
    """Reduce two directions then project out the plane using exact arithmetic."""
    x, y, z = basis
    while True:
        a = pairing(diag, x, x)
        y = add(y, -nearest(pairing(diag, x, y), a), x)
        c = pairing(diag, y, y)
        if c < a:
            x, y = y, x
            continue
        b = pairing(diag, x, y)
        num = a * pairing(diag, y, z) - b * pairing(diag, x, z)
        z = add(z, -nearest(num, a * c - b * b), y)
        z = add(z, -nearest(pairing(diag, x, z), a), x)
        if pairing(diag, z, z) >= c:
            return [x, y, z]
        y, z = z, y


################################################################
def find_point(disc: int, d: int, roots: RootTable, sign: int) -> Vector:
    """Return x,y,z positive or nonnegative with x^2-D y^2=d z^2."""
    g = gcd(disc, d)
    b, a = disc // g, d // g
    basis = constraints(g, b, a, roots, sign)
    u, v, w = reduce_basis((g, b, a), basis)
    # This bounded search is used only to exhibit a point, verified separately.
    for i, j, k in product((0, 1, -1, 2, -2, 3, -3), repeat=3):
        vec = add(add(add((0, 0, 0), i, u), j, v), k, w)
        if vec[2] and pairing((g, -b, -a), vec, vec) == 0:
            return g * abs(vec[0]), abs(vec[1]), abs(vec[2])
    raise ArithmeticError("no point found")


################################################################
def unit_point(disc: int, d: int, point: Vector, primes: tuple[int, ...]) -> Vector:
    """Remove denominator primes by a rational transformation on the conic."""
    x, y, z = point
    check(x * x - disc * y * y == d * z * z and z > 0, "input norm")
    h = gcd(x, y, z)
    x, y, z = x // h, y // h, z // h
    if any(z % p == 0 for p in primes):
        c = 1
        for p in primes:
            if z % p:
                c *= p
        w = (c * c + d) * z - 2 * c * x
        x, y, z = (c * c + d) * x - 2 * c * d * z, (c * c - d) * y, w
        h = gcd(x, y, z)
        x, y, z = abs(x) // h, y // h, abs(z) // h
    check(x * x - disc * y * y == d * z * z and min(x, z) > 0, "transformed norm")
    check(all(z % p for p in primes), "not a unit")
    return x, y, z


################################################################
def denominator(disc: int, point: Vector) -> int:
    """Find the least positive z with z*beta integral in the maximal order."""
    x, y, z = point
    if disc % 4 == 1 and (x - y) % 2 == 0 and z % 2 == 0:
        return z // 2
    return z
