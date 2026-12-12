"""Exact controls for PRO-11, run with python3 -I scripts/distances/pair_arithmetic.py.

The finite checks cover the truncated character sums, prime tables, endpoint
margins and four-cell identities. They do not decide the asymptotic claims.
"""

# --- Imports --- #
from collections.abc import Callable, Sequence
from fractions import Fraction as Q
from functools import cache
from math import factorial, gcd, isqrt, prod

# --- Configuration --- #
type Interval = tuple[Q, Q]
type Logarithm = Callable[[Q], Interval]
type Cells = tuple[int, int, int, int]

# Entries encode twice the real and imaginary parts. For modulus 9,
# the imaginary coordinate is also divided by the square root of three.
EVEN_16 = ((2, 0), (0, 2), (0, -2), (-2, 0), (-2, 0), (0, -2), (0, 2), (2, 0))
ODD_16 = ((2, 0), (0, 2), (0, 2), (2, 0), (-2, 0), (0, -2), (0, -2), (-2, 0))
EVEN_9 = ((2, 0), (-1, 1), (0, 0), (-1, -1), (-1, -1), (0, 0), (-1, 1), (2, 0), (0, 0))
PRIMES = (3, 5, 7, 11, 13, 19, 23, 31, 43, 61, 89)
ENDPOINT = 25 * 10**13


# --- Rational logarithms --- #


################################################################
def require(valid: bool, message: str) -> None:
    """Raise on a failed certificate even when Python optimization is enabled."""
    if not valid:
        raise ArithmeticError(message)


################################################################
def symmetric(v: Q) -> Interval:
    """Enclose log(v) for 1 <= v <= 2 by ten odd powers."""
    require(1 <= v <= 2, "outside the symmetric series range")
    t = (v - 1) / (v + 1)
    lower = sum((2 * t**j / j for j in range(1, 21, 2)), Q(0))
    return lower, lower + 2 * t**21 / (21 * (1 - t**2))


################################################################
@cache
def log_a(x: Q) -> Interval:
    """Remove powers of two, then apply the odd-power formula."""
    require(x >= 1, "log input below one")
    exponent = (x.numerator // x.denominator).bit_length() - 1
    low, high = symmetric(x / 2**exponent)
    lo2, hi2 = symmetric(Q(2))
    return low + exponent * lo2, high + exponent * hi2


################################################################
@cache
def log_b(x: Q) -> Interval:
    """Use -log(1-t) on each step from x towards 1, with 0 <= t <= 1/2."""
    require(x >= 1, "log input below one")
    low = high = Q(0)
    while x > 1:
        previous = max(Q(1), x / 2)
        t = 1 - previous / x
        term = sum((t**j / j for j in range(1, 41)), Q(0))
        low += term
        high += term + t**41 / (41 * (1 - t))
        x = previous
    return low, high


################################################################
def signed_sum(values: Sequence[int], log: Logarithm) -> tuple[Interval, Interval]:
    """Enclose the B and C partial sums on one encoded real coordinate."""
    b = lo = hi = Q(0)
    for m, value in enumerate(values, 1):
        weight = Q(value, 2 * m)
        if not weight:
            continue
        left, right = log(Q(m))
        b += weight
        lo += weight * (left if weight > 0 else right)
        hi += weight * (right if weight > 0 else left)
    return (b, b), (lo, hi)


################################################################
def verify_table(
    table: Sequence[tuple[int, int]], last: int, expected: tuple[int, int, int, int]
) -> None:
    """Check both logarithm enclosures against the printed open millesimal bins."""
    for coordinate in range(2):
        values = [table[i % len(table)][coordinate] for i in range(last)]
        for idx, (a, b) in enumerate(
            zip(signed_sum(values, log_a), signed_sum(values, log_b), strict=True)
        ):
            n = expected[coordinate + 2 * idx]
            lower, upper = min(a[0], b[0]), max(a[1], b[1])
            require(max(a[0], b[0]) <= min(a[1], b[1]), "disjoint logarithm bounds")
            if n == 0:
                require(lower == upper == 0, "imaginary coordinate not zero")
            else:
                require(n < 1000 * lower <= 1000 * upper < n + 1, "wrong bin")


################################################################
def check_characters() -> None:
    """Reproduce the bounds for characters used at moduli 16 and 9."""
    even = tuple(item for pair in EVEN_16 for item in (pair, (0, 0)))
    odd = tuple(item for pair in ODD_16 for item in (pair, (0, 0)))
    squared = tuple(((a * a - b * b) // 2, a * b) for a, b in even)
    verify_table(even, 32, (820, 121, -330, 27))
    verify_table(squared, 32, (622, 0, -397, 0))
    verify_table(odd, 127, (1018, 417, -14, 404))
    verify_table(EVEN_9, 53, (589, 99, -374, -18))


# --- Finite inequalities in the proofs --- #


################################################################
def check_primes() -> tuple[int, ...]:
    """Independently verify primality, the coloring intervals and primorials."""
    primes = tuple(
        x for x in range(2, 201) if all(x % d for d in range(2, isqrt(x) + 1))
    )
    wilson = tuple(x for x in range(2, 201) if (factorial(x - 1) + 1) % x == 0)
    require(wilson == primes and set(PRIMES) <= set(primes), "bad prime list")
    extra = {6: 5, 10: 7, 22: 13}
    for length in range(6, 201, 2):
        p = next(p for p in PRIMES if 2 * p <= length < 3 * p)
        if length == 2 * p:
            q = extra[length]
            require(p < q < length and q in primes, "bad boundary prime")
    ends = [q for q in primes if 43 <= q <= 101]
    require(len(ends) == 13, "primorial endpoint count")
    for q in ends:
        product = prod(p for p in primes if p < q)
        require(product**4 * 1000 ** (3 * q) > 2719 ** (3 * q), "primorial")
        require(4 * log_b(Q(product))[0] > 3 * q, "primorial logarithm")
    return primes


################################################################
def check_endpoints(log: Logarithm, primes: Sequence[int]) -> None:
    """Check the adjacent cutoff, three exponent tests and quartic estimates."""
    low, high = log(Q(10**9))
    require(Q("20.72") < low <= high < Q("20.724"), "initial logs")
    upper = log(Q(ENDPOINT))[1]
    r = 15 + Q(6, 5) * log(upper / low)[1]
    factor = log(Q(ENDPOINT + 1))[1] / 4 + log(Q(2))[1]
    require(Q("1.00001") ** 2 * ENDPOINT > ENDPOINT + 1, "ratio")
    require(215 * r**2 * upper * Q("1.00001") * factor < 15_560_000, "cutoff")
    require(ENDPOINT > 15_800_000**2, "lower cutoff")
    split = [p for p in primes if p % 5 in (1, 4)]
    require(sum(log(Q(p))[0] for p in split) > 86, "split weight")
    require(sum(log(Q(p))[1] / (p - 1) for p in split) < Q("1.39"), "fifths")
    root = isqrt(10**9)
    for ell, price in ((3, Q(13, 6)), (5, Q(23, 10)), (7, Q(25, 14))):
        m = ell - 1
        b = Q("1.00001") / 17
        error = Q(".538") * m * (price * b + Q(12, root))
        error += Q("5.388") * (1 + Q(2, ell)) / root
        error += 3 * m * (high + 9) / 10**9
        error += m * high * (2 * b / root + log(Q(2 * ell))[1] / 10**9) / log(Q(2))[0]
        require(error < Q(ell - 2, 2 * ell), "radical estimate")
    term = Q(".538") * (32 * Q("1.00001") / 35 + 171 * log(Q(2))[1] / root)
    term += 17 * Q("5.388") / root + 64 * (high + 9) / 10**9
    term += 32 * high * (Q(1, 10**9) + 2 * Q("1.00001") / (35 * root * log(Q(2))[0]))
    require(term < Q(".499"), "quartic estimate")


# --- Synthetic simultaneous pairs --- #


################################################################
def by_blocks(a: int, b: int) -> Cells:
    """Place each whole prime power in one of four cells."""
    remainder = a * (a + 1)
    cells = [1, 1, 1, 1]
    divisor = 2
    while remainder > 1:
        if divisor**2 > remainder:
            divisor = remainder
        power = 1
        while remainder % divisor == 0:
            power *= divisor
            remainder //= divisor
        divisor += 1
        if power == 1:
            continue
        row = int(a % power != 0)
        col = int(b % power != 0)
        require((a + row) % power == (b + col) % power == 0, "missing block")
        cells[2 * row + col] *= power
    return cells[0], cells[1], cells[2], cells[3]


################################################################
def check_pair(x: int, y: int) -> tuple[Cells, int, int, int, int]:
    """Check the two trace identities and both diagonals without a factorial."""
    require(1 < x < y and x % 2 == y % 2 == 1, "bad roots")
    ratio, residual = divmod(y * y - 1, x * x - 1)
    require(residual == 0, "nonintegral multiplier")
    a, b = (x - 1) // 2, (y - 1) // 2
    cells = gcd(a, b), gcd(a, b + 1), gcd(a + 1, b), gcd(a + 1, b + 1)
    require(cells == by_blocks(a, b), "allocation")
    u, v, w, z = cells
    p, q = b // (u * w), (b + 1) // (v * z)
    k, ell = q * z * z - p * u * u, p * w * w - q * v * v
    require(k > 0 and ell > 0 and k * ell == p * q - 1 == ratio - 1, "factors")
    require(2 * ell * u * z == y - x and 2 * k * v * w == y + x, "diagonals")
    require(Q(ratio * x - y, ratio - 1) == Q(2 * q * z * z, k) - 1, "plus")
    require(Q(ratio * x + y, ratio - 1) == Q(2 * p * w * w, ell) - 1, "minus")
    return cells, p, q, k, ell


################################################################
def main() -> None:
    """Replay the finite constants and every exact pair in the indicated box."""
    primes = check_primes()
    check_characters()
    for log in (log_a, log_b):
        check_endpoints(log, primes)
    print("4 character truncations, 98 even lengths, 13 primorials and margins OK")
    count = 0
    for x in range(5, 102, 2):
        for y in range(x + 2, 2002, 2):
            if (y * y - 1) % (x * x - 1) == 0:
                check_pair(x, y)
                count += 1
    print(f"Odd 5<=x<=101, x<y<=2001, integral multiplier: {count} pairs")
    print(f"Known cubic gap: {check_pair(5, 71)}")


################################################################
if __name__ == "__main__":
    main()
