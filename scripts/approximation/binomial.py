"""Check the simultaneous binomial forms by exact polynomial and interval arithmetic."""

# --- Imports --- #

import itertools
import math
from collections.abc import Sequence
from fractions import Fraction

# --- Configuration --- #

C = 2**12
MAX_SHIFT = 6
MAX_ORDER = 6
SCALES = (1, 3)
MAX_TEST_M = 100
MAX_TEST_A = 100


# --- Types --- #

type Polynomial = list[Fraction]
type Triple = tuple[int, int, int]
type Matrix = list[list[Polynomial]]


# --- Polynomials --- #


################################################################
def require(condition: bool, detail: str) -> None:
    """Stop at a failed control, including when optimization is enabled."""
    if not condition:
        raise ArithmeticError(detail)


################################################################
def binomial(twice_exponent: int, index: int) -> Fraction:
    """Compute a binomial coefficient with half-integral exponent."""
    numerator = math.prod(twice_exponent - 2 * t for t in range(index))
    return Fraction(numerator, 2**index * math.factorial(index))


################################################################
def multiply(p: Sequence[Fraction], q: Sequence[Fraction]) -> Polynomial:
    """Multiply ascending polynomials."""
    result = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


################################################################
def determinant(matrix: Matrix, order: int) -> Polynomial:
    """Expand a three-by-three polynomial determinant by permutations."""
    total = [Fraction(0)] * (3 * order + 1)
    for p in itertools.permutations(range(3)):
        sign = (-1) ** sum(p[i] > p[j] for i, j in itertools.combinations(range(3), 2))
        term = [Fraction(sign)]
        for i, j in enumerate(p):
            term = multiply(term, matrix[i][j])
        total = [s + t for s, t in zip(total, term, strict=True)]
    return total


################################################################
def residue(h: Triple, order: int, i: int, j: int) -> Polynomial:
    """Expand the coefficient of the local power in the residue definition."""
    target = order + int(i == j) - 1
    other = [Fraction(1)]
    for s in range(3):
        if s == j:
            continue
        exponent = order + int(i == s)
        series = [
            binomial(-2 * exponent, t) / (h[j] - h[s]) ** (exponent + t)
            for t in range(target + 1)
        ]
        other = multiply(other, series)[: target + 1]
    result = [Fraction(0)] * (order + 1)
    for d in range(target + 1):
        leading = binomial(2 * order + 1, d) * other[target - d]
        for k in range(order - d + 1):
            result[k + d] += leading * math.comb(order - d, k) * h[j] ** k
    return result


# --- Independent comparisons --- #


################################################################
def check_series(matrix: Matrix, h: Triple, order: int) -> None:
    """Compare direct square root multiplication with the coefficients at infinity."""
    length = 3 * order + 7
    roots = []
    for shift in h:
        roots.append([binomial(1, k) * shift**k for k in range(length)])
    for i, row in enumerate(matrix):
        total = [Fraction(0)] * length
        for p, root in zip(row, roots, strict=True):
            product = multiply(p, root)
            for k in range(length):
                total[k] += product[k]
        require(not any(total[: 3 * order]), "vanishing order too low")
        for b in range(7):
            coefficient = sum(
                math.comb(order + int(i == 1) + k - 1, k)
                * math.comb(order + int(i == 2) + b - k - 1, b - k)
                * h[1] ** k
                * h[2] ** (b - k)
                for k in range(b + 1)
            )
            expected = binomial(2 * order + 1, 3 * order + b) * coefficient
            require(total[3 * order + b] == expected, "residue sum disagreement")


################################################################
def nonnegative(x: Fraction, y: Fraction, v: Fraction) -> bool:
    """Compare x + y sqrt(v) to zero without rounding or squaring a wrong sign."""
    if x >= 0 and y >= 0:
        return True
    if x < 0 and y < 0:
        return False
    if x >= 0:
        return x * x >= y * y * v
    return y * y * v >= x * x


################################################################
def three_terms(x: Fraction, y: int, z: int, u: Fraction, v: Fraction) -> bool:
    """Compare x + y sqrt(u) + z sqrt(v) to zero via one quadratic extension."""
    left = nonnegative(x, Fraction(y), u)
    if left and z >= 0:
        return True
    if not left and z < 0:
        return False
    direction = 1 if left else -1
    return nonnegative(
        direction * (x**2 + y**2 * u - z**2 * v),
        direction * (2 * x * y),
        u,
    )


################################################################
def check_bound(
    matrix: Matrix, h: Triple, order: int, scale: int, denominator: int
) -> None:
    """Use dyadic interval enclosures at the stated threshold, with exact endpoints."""
    top = h[2]
    a = 2 * C**2 * scale**3 * top**10
    height = C * top**4 * a
    decay = Fraction(a**2, C * scale**3 * top**6)
    require(decay == 2 * height, "threshold ratio")
    for row in matrix:
        coefficients = []
        for p in row:
            scaled = [denominator * x for x in p]
            require(all(x.denominator == 1 for x in scaled), "denominator")
            value = sum(
                int(x) * a ** (order - j) * scale**j for j, x in enumerate(scaled)
            )
            require(abs(value) <= height**order, "height")
            coefficients.append(value)
        u, v = (Fraction(a + scale * h[j], a) for j in (1, 2))
        constant, first, last = coefficients
        for sign in (-1, 1):
            require(
                three_terms(
                    decay ** (-order) + sign * constant,
                    sign * first,
                    sign * last,
                    u,
                    v,
                ),
                "radical comparison",
            )
        error_sum = sum(map(abs, coefficients))
        bits = ((1 + error_sum) * decay.numerator**order).bit_length() + 10
        unit = 1 << bits
        roots = [math.isqrt(unit * unit * (a + scale * shift) // a) for shift in h]
        centered = sum(x * y for x, y in zip(roots, coefficients, strict=True))
        require((abs(centered) + error_sum) * decay**order <= unit, "linear form")


################################################################
def square_pairs() -> tuple[int, int]:
    """Count triples by testing products for each possible first offset."""
    count = 0
    nontrivial = 0
    for m in range(2, MAX_TEST_M + 1):
        values = [(m + a) ** 2 - (m**2 - 1) for a in range(1, MAX_TEST_A + 1)]
        for i, value in enumerate(values):
            matches = sum(
                math.isqrt(value * y) ** 2 == value * y for y in values[i + 1 :]
            )
            count += math.comb(matches, 2)
            if math.isqrt(value) ** 2 != value:
                nontrivial += math.comb(matches, 2)
    return count, nontrivial


################################################################
def check_collisions() -> tuple[int, int]:
    """Exercise exact ratio errors for actual common squareclasses at small heights."""
    count = 0
    nontrivial = 0
    for m in range(2, MAX_TEST_M + 1):
        classes: dict[int, list[tuple[int, int]]] = {}
        for a in range(1, MAX_TEST_A + 1):
            value = 2 * a * m + a * a + 1
            q = max(z for z in range(1, math.isqrt(value) + 1) if value % (z * z) == 0)
            classes.setdefault(value // (q * q), []).append((a, q))
        # Test both ratio identities for every triple with the same denominator.
        # These loops keep the common m, class, triple and its two tests together.
        for d, group in classes.items():
            for triple in itertools.combinations(group, 3):
                (a, q), (b, r), (f, s) = triple
                for index, z in ((b, r), (f, s)):
                    require(
                        d * (a * z * z - index * q * q)
                        == (index - a) * (a * index - 1),
                        "squareclass ratio",
                    )
                count += 1
                nontrivial += int(d != 1)
    require(0 < nontrivial < count, "exercise both trivial and nontrivial classes")
    require((count, nontrivial) == square_pairs(), "independent triple count")
    return count, nontrivial


# --- Entry point --- #


################################################################
def main() -> None:
    """Report exact coefficient, determinant, and interval checks."""
    total = 0
    for first, last in itertools.combinations(range(1, MAX_SHIFT + 1), 2):
        h = (0, first, last)
        delta = first * last * (last - first)
        for order in range(1, MAX_ORDER + 1):
            denominator = 4**order * delta ** (2 * order)
            matrix = []
            for i in range(3):
                matrix.append([residue(h, order, i, j) for j in range(3)])
            det = determinant(matrix, order)
            require(not any(det[:-1]) and det[-1] != 0, "determinant")
            check_series(matrix, h, order)
            for scale in SCALES:
                check_bound(matrix, h, order, scale, denominator)
            total += 1
    print(
        f"{total} determinant and series tests, {total * len(SCALES)} scaled matrices"
    )
    count, nonsquares = check_collisions()
    print(f"{count} repeated-squareclass triples, {nonsquares} nonsquare")


if __name__ == "__main__":
    main()
