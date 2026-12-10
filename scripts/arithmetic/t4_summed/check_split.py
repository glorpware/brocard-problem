"""Check the split-support height certificates by two lattice reductions."""

# --- Imports --- #
from math import isqrt

# --- Configuration --- #
# Fix: optimized Python drops the assertions that establish the reported result.
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O.")

# --- Types --- #
type Vector = tuple[int, ...]


# --- Helpers --- #


################################################################
def primes(n: int) -> list[int]:
    """List primes through n by trial division."""
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


################################################################
def vp_factorial(n: int, p: int) -> int:
    """Return the exponent of p in n factorial."""
    v = 0
    while n:
        n //= p
        v += n
    return v


################################################################
def dot(u: Vector, v: Vector) -> int:
    """Return the dot product of two integer vectors."""
    return sum(x * y for x, y in zip(u, v, strict=False))


################################################################
def nearest(a: int, b: int) -> int:
    """Round a/b to the nearest integer, taking half ties upward."""
    return (2 * a + b) // (2 * b)


################################################################
def gauss(u: Vector, v: Vector) -> tuple[Vector, Vector]:
    """Reduce a rank-two lattice basis by the Gauss algorithm."""
    while True:
        if dot(v, v) < dot(u, u):
            u, v = v, u
        k = nearest(dot(u, v), dot(u, u))
        if not k:
            return u, v
        v = tuple(b - k * a for a, b in zip(u, v, strict=False))


################################################################
def logdigits(base: int, target: int, p: int, precision: int, mod: int) -> int:
    """Recover the discrete logarithm of a unit one base-p digit at a time."""
    # order p**precision. Determine digits using modular powering to order p.
    M = p**precision
    t = 0
    step = 1
    for _ in range(precision):
        # use that target*base**(-t) has log multiple of step
        want = pow(target * pow(base, -t, mod) % mod, M // (step * p), mod)
        z = pow(base, M // p, mod)
        digit = next(d for d in range(p) if pow(z, d, mod) == want)
        t += digit * step
        step *= p
    assert pow(base, t, mod) == target % mod
    return t


################################################################
def map_coeff(q: int, p: int, A: int) -> int:
    """Compute the linearized coefficient of a squared unit at depth A."""
    # map squared units via raising sufficiently far and using first-order product law
    depth = 3 if p == 2 else 1
    prec = A - depth if p == 3 else A + 1 - depth
    assert prec >= 0
    M: int = p**prec
    div: int = p ** (depth + prec)
    modulus = div * M
    v = pow(q, 2 * M, modulus)
    assert (v - 1) % div == 0
    return (v - 1) // div % M


################################################################
def euclid_certificate(t: int, M: int, E: int) -> tuple[Vector, Vector] | None:
    """Find two determinant-M rows meeting the box bound, if they exist."""
    a = (0, M)
    b = (1, t)
    while b[1]:
        if E * (abs(a[0]) + abs(a[1])) < M and E * (abs(b[0]) + abs(b[1])) < M:
            assert abs(a[0] * b[1] - a[1] * b[0]) == M
            return a, b
        q = a[1] // b[1]
        a, b = b, (a[0] - q * b[0], a[1] - q * b[1])
    if E * (abs(a[0]) + abs(a[1])) < M and E * (abs(b[0]) + abs(b[1])) < M:
        assert abs(a[0] * b[1] - a[1] * b[0]) == M
        return a, b
    return None


# --- Entry point --- #
if __name__ == "__main__":
    E = 1 << 31
    n = 101
    ceiling = 230
    for p, fixed in ((2, 3), (3, 2)):
        depth = vp_factorial(n, p) - (2 if p == 2 else 0)
        prec = depth - 2 if p == 2 else depth - 1
        mod = p ** (depth + (p == 2))
        M = p**prec
        stats = []
        for q in primes(ceiling)[2:]:
            t = logdigits(fixed * fixed, q * q, p, prec, mod)
            u, v = gauss((M, 0), (-t, 1))
            assert abs(u[0] * v[1] - u[1] * v[0]) == M
            assert dot(u, u) <= dot(v, v)
            assert 2 * abs(dot(u, v)) <= dot(u, u)
            assert dot(u, u) > 2 * E * E
            t2 = map_coeff(q, p, depth) * pow(map_coeff(fixed, p, depth), -1, M) % M
            c = euclid_certificate(t2, M, E)
            assert c is not None, (p, q, t2)
            stats.append((dot(u, u), q, max(sum(map(abs, row)) for row in c)))
        mn = min(stats)
        print(
            p,
            depth,
            prec,
            len(stats),
            mn,
            "max margin denominator",
            max(x[2] for x in stats),
            "M",
            M,
        )
