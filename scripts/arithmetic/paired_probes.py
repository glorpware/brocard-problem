"""Check square relations of a²+2aM+1 at both roots of M²=F+1."""

# --- Imports --- #
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm, prod

# --- Configuration --- #
SMALL_INDICES = range(4, 14)
SMALL_MULTIPLIERS = range(1, 13)
AUTOMATIC_SIGN_START = 12
LARGE_INDICES = range(14, 101)
LARGE_MULTIPLIERS = (1, 2)
SERIES_OFFSETS = range(2, 14)
KNOWN_SOLUTIONS = ((4, 5), (5, 11), (7, 71))

# -- Totals from the reviewed finite comparison -- #
EXPECTED_SMALL = (120, 49_104, 13)
EXPECTED_LARGE = (174, 9_570)
EXPECTED_SERIES = (2_047, 2_953)

# --- Types --- #
type Polynomial = list[int]
type RootRows = dict[tuple[int, int], int]


# --- Arithmetic --- #


################################################################
def require(statement: bool, message: str) -> None:
    """Keep checks enabled under optimized Python."""
    if not statement:
        raise ArithmeticError(message)


################################################################
def square(value: int) -> bool:
    """Decide if an integer is a rational square."""
    return value >= 0 and isqrt(value) ** 2 == value


################################################################
def prime_factors(value: int) -> dict[int, int]:
    """Factor a positive integer by trial division."""
    require(value > 0, "positive factorization input required")
    factors: dict[int, int] = {}
    p = 2
    while p * p <= value:
        while value % p == 0:
            factors[p] = factors.get(p, 0) + 1
            value //= p
        p = 3 if p == 2 else p + 2
    if value > 1:
        factors[value] = 1
    return factors


################################################################
def algebra_square(x: int, y: int, d: int) -> bool:
    """Test x + y M in Q[M]/(M²-d) using both choices of the signed norm root."""
    require(d > 0, "positive radicand required")
    norm = x * x - d * y * y
    if not square(norm):
        return False
    s = isqrt(norm)
    # For a root u+vM of norm t, (2u)²=2(x+t) and (2dv)²=2d(x-t).
    # Conversely these squares give |2uv|=|y|, so the signs can match y.
    return any(square(2 * (x + t)) and square(2 * d * (x - t)) for t in (s, -s))


################################################################
def direct_masks(f: int, offsets: tuple[int, ...]) -> tuple[set[int], set[int]]:
    """Expand all paired products and test both algebra and ordinary norm squares."""
    require(f > 0, "positive F required")
    d = f + 1
    m = isqrt(d)
    pairs = [(1, 0)]
    for a in offsets:
        pairs += [
            (x * (a * a + 1) + 2 * a * d * y, y * (a * a + 1) + 2 * a * x)
            for x, y in pairs
        ]
    norm_masks: set[int] = set()
    algebra_masks: set[int] = set()
    for i, (x, y) in enumerate(pairs):
        if square(x * x - d * y * y):
            norm_masks.add(i)
        if algebra_square(x, y, d):
            algebra_masks.add(i)
        if m * m == d:
            split = square(x + m * y) and square(x - m * y)
            require(split == (i in algebra_masks), "split square comparison")
    return norm_masks, algebra_masks


# --- Valuation parity --- #


################################################################
def solve(rows: list[int], width: int) -> set[int]:
    """Compute the nullspace masks for a list of binary rows."""
    require(width >= 0, "negative bit width")
    pivot: dict[int, int] = {}
    for row in rows:
        require(0 <= row < 1 << width, "row exceeds bit width")
        while row:
            bit = row.bit_length() - 1
            if bit not in pivot:
                pivot[bit] = row
                break
            row ^= pivot[bit]
    result = {0}
    for i in range(width):
        if i not in pivot:
            result |= {a | (1 << i) for a in result}
        else:
            result = {
                a | (1 << i) if (pivot[i] & a).bit_count() % 2 else a for a in result
            }
    return result


################################################################
def parity_rows(
    f: int, n: int, offsets: tuple[int, ...]
) -> tuple[dict[int, int], RootRows]:
    """Factor each norm and refine the larger prime rows by split root."""
    d = f + 1
    norms: dict[int, int] = {}
    graph: RootRows = {}
    for i, a in enumerate(offsets):
        value = (a * a - 1) ** 2 - 4 * a * a * f
        require(value < 0, "negative norms")
        factors = prime_factors(-value)
        if n >= AUTOMATIC_SIGN_START:
            require((value // 2 ** factors.get(2, 0)) % 8 == 1, "unit at 2")
        for p, exponent in factors.items():
            if exponent % 2 == 0:
                continue
            norms[p] = norms.get(p, 0) | (1 << i)
            root = 0
            # At an unramified odd prime exactly one root kills H_a.
            # Its row receives the full norm valuation. Zero marks an unsplit row.
            if p > 2 and 3 * p > n and d % p:
                root = (-(a * a + 1) * pow(2 * a, -1, p)) % p
                require(root**2 % p == d % p and root != 0, "split root")
            elif n >= AUTOMATIC_SIGN_START:
                require(3 * p > n, "odd valuation at a small prime")
            key = p, root
            graph[key] = graph.get(key, 0) | (1 << i)
    for (p, _), row in graph.items():
        if p > 2 and 3 * p > n:
            require(row.bit_count() <= 2, "large root row")
    return norms, graph


################################################################
def parity_masks(f: int, n: int, offsets: tuple[int, ...]) -> tuple[set[int], set[int]]:
    """Solve both kernels and check when the graph already enforces the sign."""
    norms, graph = parity_rows(f, n, offsets)
    width = len(offsets)
    sign = (1 << width) - 1
    norm_masks = solve([*norms.values(), sign], width)
    split_masks = solve([*graph.values(), sign], width)
    if n >= AUTOMATIC_SIGN_START:
        require(solve(list(graph.values()), width) == split_masks, "automatic sign")
    return norm_masks, split_masks


################################################################
def check_small() -> tuple[int, int, int]:
    """Compare complete norm kernels and verify both graph containments."""
    cases = 0
    products = 0
    split = 0
    for n in SMALL_INDICES:
        offsets = tuple(range(2, n))
        for multiplier in SMALL_MULTIPLIERS:
            f = multiplier * factorial(n)
            norm, algebra = direct_masks(f, offsets)
            rows, graph = parity_masks(f, n, offsets)
            case = f"n={n}, multiplier={multiplier}"
            require(norm == rows, f"norm kernels disagree at {case}")
            require(algebra <= graph <= rows, f"kernel containment at {case}")
            require(rows == {0}, f"unexpected dependence at {case}")
            cases += 1
            products += 1 << len(offsets)
            split += int(square(f + 1))
    return cases, products, split


# --- Private odd valuations --- #


################################################################
def private(value: int, others: int) -> int:
    """Remove all powers of primes dividing the second argument."""
    # Fix: negative inputs could look nonsquare and zero can stall division.
    require(value > 0 and others > 0, "positive norm magnitudes required")
    while True:
        common = gcd(value, others)
        if common == 1:
            return value
        value //= common


################################################################
def check_large() -> tuple[int, int]:
    """Find private odd valuations by norm products and by resultants."""
    cases = 0
    positions = 0
    for n in LARGE_INDICES:
        for multiplier in LARGE_MULTIPLIERS:
            f = multiplier * prod(range(2, n + 1))
            values = {a: 4 * a * a * f - (a * a - 1) ** 2 for a in range(2, n)}
            total = prod(values.values())
            for a, value in values.items():
                direct = private(value, total // value)
                # b² Q_a - a² Q_b includes every prime shared by the two norms.
                # A prime in this product need not actually divide another norm.
                resultant = prod(
                    abs((a * a - b * b) * (a * a * b * b - 1)) for b in values if a != b
                )
                alternate = private(value, resultant)
                case = f"n={n}, multiplier={multiplier}, a={a}"
                require(direct % alternate == 0, f"private containment at {case}")
                require(not square(direct), f"missing private witness at {case}")
                require(not square(alternate), f"missing resultant witness at {case}")
                positions += 1
            cases += 1
    return cases, positions


# --- Polynomial part --- #


################################################################
def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    """Multiply ascending integer coefficient lists."""
    output = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            output[i + j] += x * y
    return output


################################################################
def scaled_series(offsets: tuple[int, ...], w: int) -> Polynomial:
    """Expand the scaled square root of each factor separately by Catalan numbers."""
    u = len(offsets) // 2
    coefficients = [1]
    for a in offsets:
        lam, remainder = divmod(w * (a * a - 1) ** 2, 16 * a * a)
        require(remainder == 0, "integral scaled root")
        factor = [1] + [
            -2 * (comb(2 * j - 2, j - 1) // j) * lam**j for j in range(1, u + 1)
        ]
        coefficients = multiply(coefficients, factor)[: u + 1]
    b = prod(2 * a for a in offsets)
    return [b * coefficients[u - j] * w**j for j in range(u + 1)]


################################################################
def check_expansion(offsets: tuple[int, ...]) -> int:
    """Compare scaled coefficients and test the unique large prime obstruction."""
    k = len(offsets)
    require(k > 0 and k % 2 == 0, "nonempty even subset required")
    require(
        min(offsets) >= 2 and len(set(offsets)) == k, "distinct offsets ≥ 2 required"
    )
    u = k // 2
    n = max(offsets) + 1
    w = 16 * lcm(*offsets) ** 2
    p = [1]
    for a in offsets:
        p = multiply(p, [-((a * a - 1) ** 2), 4 * a * a])
    # Match the leading u+1 coefficients of S² and P using exact rationals.
    # The independent Catalan expansion clears denominators before multiplying.
    root = [Fraction(isqrt(p[-1]))]
    for j in range(1, u + 1):
        cross = sum(root[t] * root[j - t] for t in range(1, j))
        root.append((p[-1 - j] - cross) / (2 * root[0]))
    top = scaled_series(offsets, w)
    require([w**u * x for x in reversed(root)] == top, "scaled coefficients")
    residual = [w**k * x - y for x, y in zip(p, multiply(top, top), strict=True)]
    b = prod(2 * a for a in offsets)
    bound = w**k * ((5 * n**4) ** k + b**2 * 2 ** (2 * k) * (2 * n**2) ** k)
    require(0 < sum(map(abs, residual)) <= bound, "residual height")
    require(not any(residual[u:]), "residual degree")
    f = factorial(n)
    value = sum(c * f**j for j, c in enumerate(top))
    count = 0
    for prime in prime_factors(w):
        if prime <= max(k, isqrt(n)):
            continue
        if sum(a % prime == 0 for a in offsets) != 1:
            continue
        require(value % prime == 0 and value % (prime**2) != 0, "constant term")
        require(value % w**u != 0, "denominator obstruction")
        count += 1
    return count


################################################################
def controls() -> None:
    """Distinguish a norm square from an algebra square and one root from both."""
    for n, m in KNOWN_SOLUTIONS:
        require(m * m == factorial(n) + 1 and square(5 + 4 * m), "positive root")
        require(not square(5 - 4 * m), "negative root")
    require(direct_masks(114, (2, 8)) == ({0, 3}, {0, 3}), "algebra square")
    require(direct_masks(144, (5, 11)) == ({0, 3}, {0}), "norm alone")
    require(direct_masks(288, (5, 13)) == ({0, 3}, {0}), "split norm alone")
    require(direct_masks(120, (2, 2)) == ({0, 3}, {0, 3}), "repeated offset")


# --- Entry point --- #


################################################################
def main() -> None:
    """Print reproducible finite counts."""
    controls()
    # Fix: comparisons can pass vacuously if a replay skips an input range.
    small = check_small()
    require(small == EXPECTED_SMALL, f"unexpected small table totals {small}")
    large = check_large()
    require(large == EXPECTED_LARGE, f"unexpected large table totals {large}")
    count = 0
    unique = 0
    for k in range(2, len(SERIES_OFFSETS) + 1, 2):
        for offsets in combinations(SERIES_OFFSETS, k):
            unique += check_expansion(offsets)
            count += 1
    require(
        (count, unique) == EXPECTED_SERIES, f"unexpected series totals {count, unique}"
    )
    print("small inputs, subset products, split inputs")
    print(*small)
    print("large inputs, private witnesses")
    print(*large)
    print("expansions, unique large prime checks")
    print(count, unique)


if __name__ == "__main__":
    main()
