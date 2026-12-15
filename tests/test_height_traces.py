"""Exact algebra and boundary checks for H, without sampling p-adic jets."""

# --- Imports --- #
from fractions import Fraction
from math import factorial, prod

from brocard_tools.numbers import factorial_valuation, primes_up_to

# --- Configuration --- #
LOWER = 2**36
MARK = 3**5
QUARTER_MIN = 2**68
SIEVE_LIMIT = 100_000
EVEN_ALLOWANCE = 85
ODD_ALLOWANCE = 92
type Element = tuple[int, int]


# --- Quadratic algebra and local orders --- #
################################################################
def multiply(k: int, x: Element, y: Element) -> Element:
    """Multiply in Z[z] with z² = kz - 1, in the basis 1, z."""
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c + k * b * d


################################################################
def order(d: int, p: int) -> int:
    """Count the factors of a given prime in a positive integer."""
    e = 0
    while d % p == 0:
        d //= p
        e += 1
    return e


################################################################
def trace_at_orders(m: int, sign: int, sign3: int) -> int:
    """Use CRT to prescribe exact orders m at two and five at three."""
    power = 1 << (m + 1)
    offset = 2 * sign + (1 << m)
    residue3 = 2 * sign3 + MARK
    quotient: int = ((residue3 - offset) * pow(power, -1, 3 * MARK)) % (3 * MARK)
    return offset + (quotient + 3 * MARK * LOWER) * power


################################################################
def gain(p: int, e: int) -> Fraction:
    """Compute H using the support cost formula."""
    if e == 0:
        return Fraction(0)
    weight = 11 if e == 1 else 7
    return Fraction(7 * e - 2 * weight - 21 * (p == 3), 30)


################################################################
def test_endpoints() -> None:
    """The cutoff has no assignment. The other boundaries have exact scores."""
    assert ((LOWER - 2) % MARK, (LOWER + 2) % MARK) == (134, 138)
    assert gain(3, 5) == gain(7, 2) == gain(2, 0) == 0
    assert gain(2, 1) == gain(5, 1) == Fraction(-1, 2)
    assert gain(3, 6) == gain(2, 3) == Fraction(7, 30)
    assert 4 * 53 * 694 < 90_000 + 35 * 1090 + 28 * 690
    assert 129 * 694 < 90_000


################################################################
def test_both_roots_and_signs() -> None:
    """Check the identities at conjugate roots including high contact at two."""
    traces = [LOWER, LOWER + 1, 2**53, 2**100]
    for m in (3, 4, 5, 6, 15, 100, 101):
        for sign in (-1, 1):
            for sign3 in (-1, 1):
                k = trace_at_orders(m, sign, sign3)
                assert order(k - 2 * sign, 2) == m
                assert order(k + 2 * sign, 2) == 2
                assert order(k - 2 * sign3, 3) == 5
                traces.append(k)
    for k in traces:
        roots = ((0, 1), (k, -1))
        assert multiply(k, *roots) == (1, 0)
        for a, b in roots:
            derivative = (2 * a - k, 2 * b)
            assert multiply(k, derivative, derivative) == (k * k - 4, 0)
            for sign in (-1, 1):
                c = k - 2 * sign
                shift = (a - sign, b)
                assert multiply(k, shift, shift) == (c * a, c * b)
                assert (2 * shift[0] - c, 2 * shift[1]) == derivative


# --- Independent local test of the exponent table --- #
################################################################
def implied_choices(p: int, a: int, b: int) -> set[int]:
    """Evaluate (14) at both signs and propagate strict losses via translation."""
    depths = (a, b)
    # All valuations are doubled. If p divides m, only a lower bound is known.
    lower = [2 * m - 2 * (m % p != 0) - a - b for m in depths]
    sharp = [m % p != 0 for m in depths]
    negative = [d for d, exact in zip(lower, sharp, strict=True) if exact and d < 0]
    good = set()
    possible = set()
    if max(lower) >= 0:
        good.add(0)
    if not negative:
        possible.add(0)
    for e in range(1, max(depths) + 2):
        for i, m in enumerate(depths):
            if e > m:
                continue
            # A bound at the other sign transfers only up to integrality.
            if max(lower[i], min(0, lower[1 - i])) >= e - 2:
                good.add(e)
            if sharp[i] and lower[i] < e - 2:
                continue
            if negative and min(negative) < e - 2:
                continue
            possible.add(e)
    assert good == possible
    return good


################################################################
def check_table(p: int, a: int, b: int, top: int) -> None:
    """Test both placements and every allowed exponent against the arithmetic rule."""
    expected = {1} if top == 1 else set(range(top + 1))
    assert implied_choices(p, a, b) == expected
    assert implied_choices(p, b, a) == expected
    for e in expected:
        if p != 3 or e >= 5:
            assert gain(p, e) <= gain(p, top)


################################################################
def test_table() -> None:
    """Stress the parity switch, the wrong sign, inactive tests and simple primes."""
    assert not implied_choices(2, 1, 1)
    assert implied_choices(2, 2, 3) == {1}
    check_table(2, 0, 0, 0)
    for m in range(3, 130):
        check_table(2, m, 2, m - 2 * (m % 2))
    for p in (3, 5, 7, 11, 13, 17, 127):
        for m in range(130):
            check_table(p, 0, m, m)


################################################################
def test_canonical_division_and_correction() -> None:
    """Check both forms of (T) by factoring small traces with admissible 3-parts."""
    seen: set[int] = set()
    for k in range(3, 30_001):
        disc = k * k - 4
        if k % 4 == 0 or disc % MARK:
            continue
        m = max(order(k - 2, 2), order(k + 2, 2))
        divisor = 1
        if k % 2 == 0:
            divisor = 4 if m % 2 == 0 else 16
        seen.add(divisor)
        n, remainder = divmod(disc, divisor)
        assert remainder == 0
        residual = n
        factors = {}
        p = 2
        while p * p <= residual:
            e = order(residual, p)
            if e:
                factors[p] = e
                residual //= p**e
            p += 1
        if residual > 1:
            factors[residual] = 1
        assert factors[3] >= 5
        for p, e in factors.items():
            orders = order(k - 2, p), order(k + 2, p)
            assert e == max(implied_choices(p, *orders))
        radical = prod(factors)
        simple = prod(p for p, e in factors.items() if e == 1)
        left = prod(Fraction(p) ** int(30 * gain(p, e)) for p, e in factors.items())
        assert left == Fraction(n**7, 3**21 * radical**14 * simple**8)
    assert seen == {1, 4, 16}


# --- Quarter factorials and the second classification (E8.22-23) --- #
################################################################
def prime_products(value: int, primes: list[int]) -> tuple[int, int]:
    """Compute R and S, checking that the supplied primes account for all factors."""
    support = [p for p in primes if value % p == 0]
    assert prod(p ** order(value, p) for p in support) == value
    return prod(support), prod(p for p in support if value % (p * p) != 0)


################################################################
def test_doubling_the_root() -> None:
    """Compute A from the two neighbors, then compare the products separately."""
    max_root = 1001
    primes = primes_up_to(max_root + 1)
    seen = set()
    for m in range(3, max_root + 1, 2):
        k = 2 * m
        quarter = (m * m - 1) // 4
        disc = (k - 2) * (k + 2)
        high = max(order(k - 2, 2), order(k + 2, 2))
        exponent = order(quarter, 2)
        assert disc == 16 * quarter
        assert high == exponent + 2
        canonical = disc // (4 if high % 2 == 0 else 16)
        assert prime_products(canonical, primes) == prime_products(quarter, primes)
        power = ODD_ALLOWANCE if exponent % 2 else EVEN_ALLOWANCE
        assert canonical**7 * 2 ** (2 * power) == quarter**7 * 2**184
        seen.add((power, canonical // quarter))
    assert seen == {(85, 4), (92, 1)}


################################################################
def test_trace_cutoff_and_three_gate() -> None:
    """Straddle the size cutoff and force exponents just below, at and above five."""
    for sign in (-1, 1):
        root = LOWER // 2 + sign
        assert ((root**2 - 1) // 4 >= QUARTER_MIN) == (sign == 1)
        assert (2 * root >= LOWER) == (sign == 1)
        for two in (29, 30, 71, 72, 73):
            for three in (4, 5, 6):
                m = 2 ** (two + 1) * 3**three + sign
                k = 2 * m
                quarter = (m**2 - 1) // 4
                assert quarter >= QUARTER_MIN
                assert k >= LOWER
                assert k % 4 == 2
                assert order(quarter, 2) == two
                assert order(quarter, 3) == three
                assert ((k * k - 4) % MARK == 0) == (three >= 5)


################################################################
def test_trace_log_margin() -> None:
    """Keep every rounding in the upper estimate one-sided and rational."""
    log_two_low = Fraction(69, 100)
    log_three_high = Fraction(11, 10)
    # 16N + 4 ≤ (101/100)16N starts exactly at N = 25.
    assert Fraction(101, 100) * 16 * 25 == 16 * 25 + 4
    error = Fraction(5, 2) * Fraction(1, 100)
    remainder = 45 + Fraction(21, 2) * log_three_high + error - 82 * log_two_low
    assert remainder == -Fraction(1, 200)
    assert ODD_ALLOWANCE * Fraction(694, 1000) < 72


################################################################
def test_integer_bound_at_sieve_cutoff() -> None:
    """Compare actual integers on both sides of the join, without logarithms."""
    for n in (SIEVE_LIMIT - 1, SIEVE_LIMIT, SIEVE_LIMIT + 1):
        quarter, remainder = divmod(factorial(n), 4)
        assert remainder == 0
        exponent = factorial_valuation(n, 2) - 2
        assert exponent >= 72
        assert factorial_valuation(n, 3) >= 5
        primes = primes_up_to(n)
        radical = prod(primes)
        simple = prod(p for p in primes if factorial_valuation(n, p) == 1)
        assert simple == prod(p for p in primes if 2 * p > n)
        power = ODD_ALLOWANCE if exponent % 2 else EVEN_ALLOWANCE
        assert 2**power * radical**7 * simple**4 < quarter
