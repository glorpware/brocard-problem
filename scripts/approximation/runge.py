"""Check the Runge denominator, disjoint supports, and boundary controls exactly."""

# --- Imports --- #

import itertools
import math
from collections.abc import Iterator, Sequence

# --- Configuration --- #

MAX_OFFSET = 15
MAX_NEUTRAL_SIZE = 8
CRT_RANGE = range(12, 15)
BROWN_PAIRS = ((4, 5), (5, 11), (7, 71))


# --- Types --- #

type Polynomial = list[int]


# --- Polynomial helpers --- #


################################################################
def require(condition: bool, detail: str) -> None:
    """Fail closed even with Python's optimization flags enabled."""
    if not condition:
        raise ArithmeticError(detail)


################################################################
def multiply(p: Sequence[int], q: Sequence[int]) -> Polynomial:
    """Multiply ascending integer polynomials."""
    coefficients = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            coefficients[i + j] += a * b
    return coefficients


################################################################
def evaluate(p: Sequence[int], x: int) -> int:
    """Use integer Horner evaluation."""
    value = 0
    for coefficient in reversed(p):
        value = x * value + coefficient
    return value


################################################################
def is_square(n: int) -> bool:
    """Test a nonnegative integer for squareness."""
    return math.isqrt(n) ** 2 == n


################################################################
def product_polynomial(offsets: tuple[int, ...]) -> Polynomial:
    """Return the coefficients of the product of shifted probes."""
    p = [1]
    for a in offsets:
        p = multiply(p, [a * a + 1, 2 * a])
    return p


################################################################
def top_by_recursion(p: Sequence[int], w: int) -> Polynomial:
    """Recover the polynomial part at infinity, scaled by the denominator."""
    degree = (len(p) - 1) // 2
    b = math.isqrt(p[-1])
    series = [b]
    require(b * b == p[-1], "b * b == p[-1]")
    for j in range(1, degree + 1):
        previous = sum(series[i] * series[j - i] for i in range(1, j))
        target = p[-1 - j] * w**j
        value, remainder = divmod(target - previous, 2 * b)
        require(not remainder, "not remainder")
        series.append(value)
    return [coefficient * w**j for j, coefficient in enumerate(reversed(series))]


################################################################
def top_by_catalan(offsets: tuple[int, ...], w: int) -> Polynomial:
    """Multiply scaled square-root series by the closed binomial formula."""
    degree = len(offsets) // 2
    leading = math.isqrt(math.prod(2 * a for a in offsets))
    series = [leading]
    for a in offsets:
        parameter, remainder = divmod((a * a + 1) * w, 8 * a)
        require(not remainder, "not remainder")
        factor = [1]
        for j in range(1, degree + 1):
            catalan = math.comb(2 * j - 2, j - 1) // j
            factor.append(2 * (-1) ** (j - 1) * catalan * parameter**j)
        series = multiply(series, factor)[: degree + 1]
    return [coefficient * w**j for j, coefficient in enumerate(reversed(series))]


# --- Squareclass helpers --- #


################################################################
def factorial_roots(n: int) -> Iterator[int]:
    """Build the roots of 1 modulo n! by prime-power decomposition and CRT."""
    modulus = 1
    residues = [0]
    remaining = math.factorial(n)
    for p in range(2, n + 1):
        if remaining % p:
            continue
        block = 1
        while remaining % p == 0:
            remaining //= p
            block *= p
        signs = [1, block - 1]
        if p == 2:
            signs.extend([block // 2 + 1, block // 2 - 1])
        next_residues = []
        for prior, sign in itertools.product(residues, signs):
            shift = (sign - prior) * pow(modulus, -1, block) % block
            next_residues.append(prior + modulus * shift)
        residues = next_residues
        modulus *= block
    require(remaining == 1, "remaining == 1")
    require(len(set(residues)) == len(residues), "len(set(residues)) == len(residues)")
    for m in residues:
        if m >= 2:
            yield m


################################################################
def gcd_columns(values: Sequence[int]) -> list[int]:
    """Split shared factors until nonsquares in distinct columns are coprime."""
    columns = [(value, 1 << i) for i, value in enumerate(values)]
    while True:
        columns = [(a, mask) for a, mask in columns if mask and not is_square(a)]
        for i, j in itertools.combinations(range(len(columns)), 2):
            a, left = columns[i]
            b, right = columns[j]
            shared = math.gcd(a, b)
            if shared > 1:
                columns[i] = (a // shared, left)
                columns[j] = (b // shared, right)
                columns.append((shared, left ^ right))
                break
        else:
            return [mask for _, mask in columns]


################################################################
def component_relations(values: Sequence[int]) -> set[int]:
    """Build all relation masks using the disjoint unmarked components."""
    distinguished = 0
    components = [1 << i for i in range(len(values))]
    for column in gcd_columns(values):
        require(column.bit_count() <= 2, "column.bit_count() <= 2")
        if column.bit_count() == 1:
            distinguished |= column
            continue
        merged = 0
        disjoint = []
        for component in components:
            if component & column:
                merged |= component
            else:
                disjoint.append(component)
        components = [*disjoint, merged]
    relations = {0}
    for component in components:
        if component & distinguished == 0:
            relations |= {prior | component for prior in relations}
    return relations


################################################################
def direct_relations(values: Sequence[int]) -> set[int]:
    """Enumerate all products and test them by integer square root."""
    products = [1]
    for value in values:
        products += [prior * value for prior in products]
    return {i for i, value in enumerate(products) if is_square(value)}


# --- Checks --- #


################################################################
def check_neutral(offsets: tuple[int, ...]) -> None:
    """Check polynomial integrality, nonvanishing, and the threshold plus one."""
    n = max(offsets)
    k = len(offsets)
    w = 8 * math.lcm(*offsets)
    p = product_polynomial(offsets)
    top = top_by_recursion(p, w)
    require(top == top_by_catalan(offsets, w), "top == top_by_catalan(offsets, w)")
    square = multiply(top, top)
    residual = [w**k * x - y for x, y in zip(p, square, strict=True)]
    require(any(residual), "any(residual)")
    require(
        all(value == 0 for value in residual[k // 2 :]), "check failed for all(value"
    )
    bound = (32 * n * n * w) ** k
    require(sum(map(abs, residual)) <= bound, "sum(map(abs, residual)) <= bound")
    m = bound + 1
    direct = math.prod(2 * a * m + a * a + 1 for a in offsets)
    require(evaluate(p, m) == direct, "evaluate(p, m) == direct")
    require(not is_square(direct), "not is_square(direct)")
    require(evaluate(residual, m) != 0, "evaluate(residual, m) != 0")


################################################################
def check_components() -> tuple[int, int]:
    """Compare graph and direct relations at every selected CRT representative."""
    roots = 0
    products = 0
    for n in CRT_RANGE:
        for m in factorial_roots(n):
            require(
                (m * m - 1) % math.factorial(n) == 0,
                "(m * m - 1) % math.factorial(n) == 0",
            )
            values = [2 * a * m + a * a + 1 for a in range(2, n)]
            require(
                direct_relations(values) == component_relations(values),
                "check failed for direct_relations(values)",
            )
            roots += 1
            products += 2 ** len(values)
    return roots, products


################################################################
def check_boundaries() -> None:
    """Exercise exact Brown and nonneutral controls, including repeated offsets."""
    for values, expected in (([2, 6, 3], {0, 7}), ([2, 6, 15], {0})):
        require(component_relations(values) == expected, "connected component control")
        require(direct_relations(values) == expected, "direct component control")
    for n, m in BROWN_PAIRS:
        require(m * m == math.factorial(n) + 1, "m * m == math.factorial(n) + 1")
        require(is_square(4 * m + 5), "is_square(4 * m + 5)")
    for n in range(1, 16):
        require(
            is_square(math.factorial(n) + 1) == (n in (4, 5, 7)),
            "check failed for is_square(math.factorial(n)",
        )
    a = 11
    z = 1 + a + 2 * a * 10**8
    m, remainder = divmod(z * z - a * a - 1, 2 * a)
    require(not remainder, "not remainder")
    require(m > 32 * a * a * 8 * a, "m > 32 * a * a * 8 * a")
    require(2 * a * m + a * a + 1 == z * z, "2 * a * m + a * a + 1 == z * z")
    repeated = product_polynomial((a, a))
    require(is_square(evaluate(repeated, m**2)), "is_square(evaluate(repeated, m**2))")


# --- Entry point --- #


################################################################
def main() -> None:
    """Report the ranges of the exact comparisons."""
    neutral_count = 0
    for size in range(2, MAX_NEUTRAL_SIZE + 1, 2):
        for offsets in itertools.combinations(range(2, MAX_OFFSET + 1), size):
            if is_square(math.prod(offsets)):
                check_neutral(offsets)
                neutral_count += 1
    roots, products = check_components()
    check_boundaries()
    print(f"{neutral_count} neutral tests at the bound plus one")
    print(f"{roots} CRT roots and {products} direct products, all controls passed")


if __name__ == "__main__":
    main()
