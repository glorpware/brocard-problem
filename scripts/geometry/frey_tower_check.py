"""Exact checks for the Frey tower average; run with Python 3.10+ without -O."""

# --- Imports --- #
import hashlib
import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt, lcm

# --- Configuration --- #
Vector = tuple[int, ...]
Matrix = list[list[int]]


# --- Arithmetic checks --- #
################################################################
def tree(r: int) -> Counter[Q]:
    """Histogram of relative local valuations, after an increasing edge."""
    states = Counter({(Q(1), True): 1})
    for _ in range(r):
        nxt: Counter[tuple[Q, bool]] = Counter()
        for (v, up), count in states.items():
            if up:
                nxt[v * 2, True] += count
                nxt[v / 2, False] += count
            else:
                nxt[v / 2, False] += 2 * count
        states = nxt
    hist: Counter[Q] = Counter()
    for (v, _), count in states.items():
        hist[v] += count
    return hist


################################################################
def torsion(r: int) -> Counter[Q]:
    """Independent count by primitive cyclic kernels in (Z/m)^2."""
    m = 2 ** (r + 1)
    return Counter(Q(gcd(b, m) ** 2, 2 * m) for b in range(0, m, 2))


################################################################
def plus(a: Vector, b: Vector) -> Vector:
    """Add coefficient vectors."""
    return tuple(x + y for x, y in zip(a, b, strict=False))


################################################################
def scale(a: Vector, k: int) -> Vector:
    """Multiply every coefficient by k."""
    return tuple(k * x for x in a)


################################################################
def minus(a: Vector, b: Vector) -> Vector:
    """Subtract coefficient vectors."""
    return plus(a, scale(b, -1))


# --- Types --- #
################################################################
class Tower:
    """Integral arithmetic in nested algebras with z_i^2 = radicand_i."""

    ################################################################
    def __init__(self) -> None:
        """Start with the integer coefficient ring."""
        self.rad: list[Vector] = []

    ################################################################
    def mul(self, a: Vector, b: Vector, depth: int | None = None) -> Vector:
        """Multiply recursively using the defining square relations."""
        if depth is None:
            depth = len(self.rad)
        if depth == 0:
            return (a[0] * b[0],)
        h = 2 ** (depth - 1)
        p, q = a[:h], a[h:]
        u, v = b[:h], b[h:]
        x = self.mul(p, u, depth - 1)
        y = self.mul(q, v, depth - 1)
        low = plus(x, self.mul(y, self.rad[depth - 1], depth - 1))
        high = plus(self.mul(p, v, depth - 1), self.mul(q, u, depth - 1))
        return low + high

    ################################################################
    def extend(self, radicand: Vector) -> Vector:
        """Adjoin a square root and return its basis vector."""
        h = len(radicand)
        self.rad.append(radicand)
        return (0,) * h + (1,) + (0,) * (h - 1)

    ################################################################
    def quotient(self, beta: Vector, gamma: Vector) -> tuple[Vector, Vector]:
        # The dual point is (0,0). Adjoin one of the other two roots.
        """Construct the next nondual quotient."""
        discriminant = minus(self.mul(beta, beta), scale(gamma, 4))
        assert any(discriminant)
        d = self.extend(discriminant)
        h = len(beta)
        beta, gamma = beta + (0,) * h, gamma + (0,) * h
        # First scale x by 4, y by 8, making the new root integral.
        root = scale(minus(d, beta), 2)
        b, c = scale(beta, 4), scale(gamma, 16)
        assert not any(plus(plus(self.mul(root, root), self.mul(b, root)), c))
        b1 = plus(b, scale(root, 3))
        c1 = plus(plus(c, scale(self.mul(b, root), 2)), scale(self.mul(root, root), 3))
        return scale(b1, -2), minus(self.mul(b1, b1), scale(c1, 4))

    ################################################################
    def matrix(self, a: Vector) -> Matrix:
        """Represent multiplication in the current basis."""
        n = len(a)
        cols = [self.mul(a, (0,) * i + (1,) + (0,) * (n - i - 1)) for i in range(n)]
        return [list(row) for row in zip(*cols, strict=False)]

    ################################################################
    def j_matrices(self, b: Vector, c: Vector) -> tuple[Matrix, Matrix]:
        """Construct numerator and denominator matrices for j."""
        b2 = self.mul(b, b)
        c4 = scale(minus(b2, scale(c, 3)), 16)
        delta = scale(self.mul(self.mul(c, c), minus(b2, scale(c, 4))), 16)
        assert any(delta)
        return self.matrix(self.mul(self.mul(c4, c4), c4)), self.matrix(delta)


################################################################
def det(a: Matrix) -> int:
    """Fraction-free Bareiss determinant with row pivots."""
    a = [row[:] for row in a]
    n, sign, last = len(a), 1, 1
    for k in range(n - 1):
        i = next((i for i in range(k, n) if a[i][k]), None)
        if i is None:
            return 0
        if i != k:
            a[k], a[i] = a[i], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                x = a[i][j] * pivot - a[i][k] * a[k][j]
                y, rem = divmod(x, last)
                assert rem == 0
                a[i][j] = y
            a[i][k] = 0
        last = pivot
    return sign * a[-1][-1]


################################################################
def primitive(coeff: list[Q]) -> Vector:
    """Clear denominators and normalize the leading sign."""
    den = lcm(*(c.denominator for c in coeff))
    ints = [int(c * den) for c in coeff]
    g = gcd(*ints)
    assert g
    assert ints[-1]
    return tuple(x // (g if ints[-1] > 0 else -g) for x in ints)


################################################################
def pencil(p: Matrix, q: Matrix) -> Vector:
    """Primitive det(X M_delta - M_c4^3) by exact interpolation."""
    d = len(p)
    values = [
        det([[x * q[i][j] - p[i][j] for j in range(d)] for i in range(d)])
        for x in range(d + 1)
    ]
    coeff = [Q(0)] * (d + 1)
    basis = [Q(1)]
    for k in range(d + 1):
        for i, v in enumerate(basis):
            coeff[i] += values[0] * v
        values = [b - a for a, b in itertools.pairwise(values)]
        if k < d:
            nxt = [Q(0)] * (len(basis) + 1)
            for i, v in enumerate(basis):
                nxt[i] -= v * k / (k + 1)
                nxt[i + 1] += v / (k + 1)
            basis = nxt
    return primitive(coeff)


################################################################
def multiply(a: list[list[Q]], b: list[list[Q]]) -> list[list[Q]]:
    """Multiply two rational matrices."""
    n = len(a)
    return [
        [sum((a[i][k] * b[k][j] for k in range(n)), Q(0)) for j in range(n)]
        for i in range(n)
    ]


################################################################
def trace_method(p: Matrix, q: Matrix) -> Vector:
    """Independent matrix division and Newton trace recurrence."""
    n = len(p)
    aug = [[Q(x) for x in u + v] for u, v in zip(q, p, strict=False)]
    for k in range(n):
        i = next(i for i in range(k, n) if aug[i][k])
        aug[k], aug[i] = aug[i], aug[k]
        pivot = aug[k][k]
        aug[k] = [x / pivot for x in aug[k]]
        for i in range(n):
            if i != k:
                f = aug[i][k]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[k], strict=False)]
    mat = [row[n:] for row in aug]
    traces = [Q(0)]
    power = mat
    for k in range(1, n + 1):
        traces.append(sum((power[i][i] for i in range(n)), Q(0)))
        if k < n:
            power = multiply(power, mat)
    c = [Q(1)]
    for k in range(1, n + 1):
        c.append(-sum((c[k - i] * traces[i] for i in range(1, k + 1)), Q(0)) / k)
    return primitive(c[::-1])


################################################################
def scalar_checks() -> list[list[int]]:
    """Check tower bounds by integer powers."""
    rows = []
    for n in (100000, 10**9):
        hs = (
            (709, 822, 878, 907, 921, 928)
            if n == 100000
            else (1709, 1922, 2028, 2082, 2108, 2122)
        )
        for r, h in enumerate(hs):
            d = 2 ** (r + 1)
            a = 3 * d - 1
            # Compare (n/3)^(a/d)/4^7 against 10^(h/100).
            assert n ** (100 * a) > 3 ** (100 * a) * 4 ** (700 * d) * 10 ** (h * d)
            assert 2 ** (10 + 7 * r) < 10 ** (n // 100)
            rows.append([n, r, h, (h - 1) * (n // 100)])
    return rows


# --- Entry point --- #
################################################################
def main() -> None:
    """Compare local counts and characteristic polynomials."""
    counts = []
    for r in range(15):
        h = tree(r)
        assert h == torsion(r)
        assert sum(h.values()) == 2**r
        assert sum(v * c for v, c in h.items()) / 2**r == Q(3, 2) - Q(1, 2 ** (r + 1))
        counts.append(sum(h.values()))
    records = []
    for A in [sign * 32 * k for k in range(1, 5) for sign in (-1, 1)]:
        e, o = abs(A), abs(A + 1)
        y = e // 16
        # All three outgoing rational quotients; each branch is tested
        # only when some decreasing valuation is odd, forcing full degree.
        cases = []
        if isqrt(e) ** 2 != e:
            cases.append(("odd", 2 * (A - 1), (A + 1) ** 2))
        if isqrt(o) ** 2 != o:
            cases.append(("even", 2 * (A + 2), A**2))
        cases.append(("central", -2 * (2 * A + 1), 1))
        for name, beta, gamma in cases:
            tower = Tower()
            b: Vector = (beta,)
            c: Vector = (gamma,)
            for r in range(3):
                p, q = tower.j_matrices(b, c)
                f, g = pencil(p, q), trace_method(p, q)
                assert f == g
                d = 2**r
                target = {
                    "odd": y * o ** (6 * d - 2),
                    "even": o * y ** (6 * d - 2),
                    "central": y * o,
                }[name]
                assert f[-1] == target
                records.append(
                    [
                        A,
                        name,
                        r,
                        len(f) - 1,
                        str(f[-1]),
                        hashlib.sha256(
                            json.dumps(f, separators=(",", ":")).encode()
                        ).hexdigest(),
                    ]
                )
                if r < 2:
                    b, c = tower.quotient(b, c)
    # A square even factor is outside the forced-degree theorem. Its
    # first branch can already split over Q: A=-64, sqrt(-A)=8.
    assert 8 * 8 == 64
    print(
        json.dumps(
            {
                "path_depths": len(counts),
                "path_histogram_sizes": counts,
                "model_parameters": len({a[0] for a in records}),
                "model_depth_rows": len(records),
                "model_rows_sha256": hashlib.sha256(
                    json.dumps(records, separators=(",", ":")).encode()
                ).hexdigest(),
                "scalar_benchmarks": scalar_checks(),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
