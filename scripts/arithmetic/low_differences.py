"""Check square relations of t²-F below √F for positive multiples F of n!."""

# --- Imports --- #
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod

# --- Configuration --- #
SMALL_INDICES = range(4, 13)
SMALL_MULTIPLIERS = range(1, 13)
SMALL_WIDTH = 14
LARGE_INDICES = range(13, 101)
LARGE_MULTIPLIERS = (1, 2)
LARGE_WIDTH_FACTOR = 4
SERIES_WIDTH = 12
KNOWN_SOLUTIONS = ((4, 5), (5, 11), (7, 71))
CONTROL_WIDTHS = range(2, 16)

# -- Totals from the reviewed finite comparison -- #
EXPECTED_SMALL = (108, 1_639_248, 12, 3, 36)
EXPECTED_LARGE = (176, 39_776)
EXPECTED_SERIES = 2_047

# --- Types --- #
type Polynomial = list[int]


# --- Exact relation tests --- #


################################################################
def require(statement: bool, message: str) -> None:
    """Keep every arithmetic check enabled with optimized Python."""
    if not statement:
        raise ArithmeticError(message)


################################################################
def square(value: int) -> bool:
    """Test a signed integer for squareness."""
    return value >= 0 and isqrt(value) ** 2 == value


################################################################
def direct_relations(f: int, width: int) -> set[int]:
    """Test every signed product, using one binary digit for each offset."""
    # Fix: the square test accepts zero, which has no squareclass.
    require(width >= 0 and f > width**2, "negative differences required")
    products = [1]
    for t in range(1, width + 1):
        products += [value * (t**2 - f) for value in products]
    return {mask for mask, value in enumerate(products) if square(value)}


################################################################
def prime_rows(f: int, width: int) -> dict[int, int]:
    """Factor each absolute value independently and include a sign row."""
    require(width >= 0 and f > width**2, "negative differences required")
    rows = {-1: (1 << width) - 1}
    for t in range(1, width + 1):
        remainder = f - t * t
        p = 2
        bit = 1 << (t - 1)
        while p * p <= remainder:
            while remainder % p == 0:
                rows[p] = rows.get(p, 0) ^ bit
                remainder //= p
            p += 1
        if remainder > 1:
            rows[remainder] = rows.get(remainder, 0) ^ bit
    return rows


################################################################
def parity_relations(rows: dict[int, int], width: int) -> set[int]:
    """Solve all valuation parity equations by binary elimination."""
    require(width >= 0, "negative bit width")
    pivots: dict[int, int] = {}
    for row in rows.values():
        require(0 <= row < 1 << width, "row exceeds bit width")
        while row:
            index = row.bit_length() - 1
            if index not in pivots:
                pivots[index] = row
                break
            row ^= pivots[index]
    solutions = {0}
    for i in range(width):
        bit = 1 << i
        if i not in pivots:
            solutions |= {v | bit for v in solutions}
            continue
        solutions = {
            v | bit if (v & pivots[i]).bit_count() % 2 else v for v in solutions
        }
    return solutions


################################################################
def check_relations(f: int, width: int) -> set[int]:
    """Compare every mask and check that all its odd valuations can be shared."""
    rows = prime_rows(f, width)
    masks = parity_relations(rows, width)
    require(masks == direct_relations(f, width), f"kernels disagree at F={f}")
    for mask in masks:
        require(mask.bit_count() % 2 == 0, "missing sign")
        # A prime shared by two positions divides (s-t)(s+t), so p ≤ 2·width.
        for p, row in rows.items():
            if p > 2 * width:
                require((row & mask) == 0, "large prime on relation")
    return masks


################################################################
def check_small() -> tuple[int, int, int, int, int]:
    """Count complete relation spaces, including the empty mask in each."""
    cases = 0
    products = 0
    dependent = 0
    maximum = 0
    nonempty = 0
    for n in SMALL_INDICES:
        for multiplier in SMALL_MULTIPLIERS:
            f = factorial(n) * multiplier
            width = min(SMALL_WIDTH, isqrt(f - 1))
            masks = check_relations(f, width)
            cases += 1
            products += 1 << width
            dependent += int(len(masks) > 1)
            maximum = max(maximum, len(masks).bit_length() - 1)
            nonempty += len(masks) - 1
    return cases, products, dependent, maximum, nonempty


# --- Private factors --- #


################################################################
def strip_small_factors(value: int, bound: int) -> int:
    """Return the factor with all primes through the bound removed."""
    require(value > 0, "positive factorization input required")
    for candidate in range(2, bound + 1):
        while value % candidate == 0:
            value //= candidate
    return value


################################################################
def private_part(f: int, t: int, width: int) -> int:
    """Strip every prime dividing another value via the product of differences."""
    require(1 <= t <= width, "position outside the tested interval")
    require(f > width**2, "negative differences required")
    value = f - t**2
    # Split |t²-s²| into |s-t| and s+t, omitting s=t from both products.
    numerator = factorial(width - t) * factorial(width + t)
    differences, remainder = divmod(numerator, 2 * t**2)
    require(remainder == 0, "nonintegral product of differences")
    while True:
        common = gcd(value, differences)
        if common == 1:
            return value
        value //= common


################################################################
def check_large() -> tuple[int, int]:
    """Certify rank twice by proving private odd valuation at every position."""
    cases = 0
    positions = 0
    for n in LARGE_INDICES:
        width = LARGE_WIDTH_FACTOR * n
        for multiplier in LARGE_MULTIPLIERS:
            f = prod(range(2, n + 1)) * multiplier
            require(f > width**2, "private tests require negative differences")
            for t in range(1, width + 1):
                rough = strip_small_factors(f - t * t, 2 * width)
                private = private_part(f, t, width)
                require(private % rough == 0, "rough factors must be private")
                require(not square(rough), f"rough factor at {n}, {multiplier}, {t}")
                require(
                    not square(private), f"private factor at {n}, {multiplier}, {t}"
                )
                positions += 1
            cases += 1
    return cases, positions


# --- Polynomial checks --- #


################################################################
def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    """Multiply coefficient lists ordered by increasing degree."""
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return product


################################################################
def root_by_recursion(p: Polynomial) -> Polynomial:
    """Compute coefficients of the polynomial part at infinity scaled by 4^u."""
    u = len(p) // 2
    expansion = [1]
    for i in range(1, u + 1):
        cross = sum(expansion[j] * expansion[i - j] for j in range(1, i))
        coefficient, remainder = divmod(4**i * p[-1 - i] - cross, 2)
        require(remainder == 0, "unexpected binomial denominator")
        expansion.append(coefficient)
    return [4**j * coefficient for j, coefficient in enumerate(reversed(expansion))]


################################################################
def root_by_catalan(offsets: tuple[int, ...]) -> Polynomial:
    """Expand each scaled factor independently by the Catalan formula."""
    u = len(offsets) // 2
    expansion = [1]
    for t in offsets:
        factor = [1]
        for i in range(1, u + 1):
            catalan = comb(2 * i - 2, i - 1) // i
            factor.append(-2 * catalan * t ** (2 * i))
        expansion = multiply(expansion, factor)[: u + 1]
    return [expansion[u - j] * 4**j for j in range(u + 1)]


################################################################
def check_expansion(offsets: tuple[int, ...]) -> None:
    """Check two expansions, the residual norm and a large nonsquare input."""
    k = len(offsets)
    require(k > 0 and k % 2 == 0, "nonempty even subset required")
    require(
        min(offsets) >= 1 and len(set(offsets)) == k,
        "distinct positive offsets required",
    )
    t = max(offsets)
    polynomial = [1]
    for offset in offsets:
        polynomial = multiply(polynomial, [-(offset**2), 1])
    top = root_by_recursion(polynomial)
    require(top == root_by_catalan(offsets), "binomial and recursive forms disagree")
    residual = [
        4**k * x - y for x, y in zip(polynomial, multiply(top, top), strict=True)
    ]
    bound = (32 * t**2) ** k + (8 * t**2) ** k
    require(0 < sum(map(abs, residual)) <= bound, "invalid residual norm")
    require(not any(residual[k // 2 :]), "uncanceled leading coefficient")
    f = bound + 1
    exact = prod(f - s * s for s in offsets)
    approximate = sum(c * f**j for j, c in enumerate(top))
    require(not square(exact), "unexpected square just beyond bound")
    require(approximate > 0, "positive polynomial part required")
    require(
        (approximate - 1) ** 2 < 4**k * exact < (approximate + 1) ** 2,
        "approximation error exceeds the reciprocal denominator",
    )


################################################################
def check_boundaries() -> None:
    """Check all known roots, signed products and an explicit private-factor oracle."""
    for n, m in KNOWN_SOLUTIONS:
        f = factorial(n)
        require(m * m - f == 1 and (m + 2) ** 2 - f == 4 * m + 5, "root control")
        require(square(4 * m + 5), "square above the root")
    for n in SMALL_INDICES:
        known = any(n == index for index, _ in KNOWN_SOLUTIONS)
        require(square(factorial(n) + 1) == known, "finite controls")
    # At F=5 both absolute values are squares. Only the pair is a signed relation.
    rows = prime_rows(5, 2)
    require(parity_relations(rows, 2) == direct_relations(5, 2) == {0, 3}, "sign")
    del rows[-1]
    require(parity_relations(rows, 2) == {0, 1, 2, 3}, "deleted sign was not detected")
    for width in CONTROL_WIDTHS:
        f = width**2 + 1
        for t in range(1, width + 1):
            others = prod(f - s * s for s in range(1, width + 1) if s != t)
            value = f - t * t
            while gcd(value, others) != 1:
                value //= gcd(value, others)
            require(private_part(f, t, width) == value, "private-factor oracle")


# --- Entry point --- #


################################################################
def main() -> None:
    """Print exact control counts, with no inference about the asymptotic cutoff."""
    check_boundaries()
    # Fix: comparisons can pass vacuously if a replay skips an input range.
    small = check_small()
    require(small == EXPECTED_SMALL, f"unexpected small table totals {small}")
    large = check_large()
    require(large == EXPECTED_LARGE, f"unexpected large table totals {large}")
    expansions = 0
    for k in range(2, SERIES_WIDTH + 1, 2):
        for offsets in combinations(range(1, SERIES_WIDTH + 1), k):
            check_expansion(offsets)
            expansions += 1
    require(expansions == EXPECTED_SERIES, f"unexpected expansion count {expansions}")
    print("small cases, products, dependent, maximum nullity, nonempty")
    print(*small)
    print("large cases, private witnesses")
    print(*large)
    print(f"{expansions} monic expansion comparisons")


if __name__ == "__main__":
    main()
