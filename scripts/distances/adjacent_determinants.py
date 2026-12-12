"""Verify the finite inequalities in PRO-11, 2026-12-12-adjacent-determinants.md.

Run python3 -I scripts/distances/adjacent_determinants.py from the repository.
The two calculations use exact rational bounds throughout. The manuscript
supplies the monotonicity arguments that extend endpoint checks to all n.
"""

# --- Imports --- #
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial, gcd, isqrt, prod

# --- Types --- #
type Interval = tuple[Q, Q]
type Enclosure = Callable[[Q], Interval]


################################################################
@dataclass(frozen=True)
class Row:
    """One line of the parameter table in §2 and the two bounds from §5."""

    c: Q
    m: int
    u: Q
    groups: tuple[int, int, int, int]
    left: Q
    right: Q


################################################################
@dataclass(frozen=True)
class Case:
    """A splitting case with the data of §6, using modulus 1 for Ramaré."""

    row: int
    modulus: int
    kappa: int
    unramified: int
    classes: int


# --- Configuration --- #

# -- Endpoints and rounding allowances from sections 1 through 5 -- #
START = 10**9
LAST_PRIME = 59
CLOSE = Q(".99999")
LOCAL = Q(".9999")
ROUNDING = Q("1.000001")
MOMENT = Q("1.035")
BINOMIAL = Q(".52")
FACTORIAL_COST = Q(".00001")
UNIT_SOLUTIONS = ((2, 3, 2), (3, 2, 1), (5, 9, 4), (6, 5, 2), (7, 8, 3))

# -- Parameters in the order of §2 -- #
ROWS = (
    Row(Q(".501"), 36, Q("1.4"), (2, 2, 4, 6), Q(".908"), Q(".879")),
    Row(Q(".435"), 36, Q("1.4"), (2, 2, 4, 8), Q(".879"), Q(".839")),
    Row(Q(".390"), 40, Q("1.6"), (2, 2, 6, 8), Q(".827"), Q(".805")),
    Row(Q(".300"), 44, Q("1.6"), (2, 4, 4, 8), Q(".800"), Q(".768")),
    Row(Q(".252"), 50, Q("1.8"), (2, 4, 6, 8), Q(".773"), Q(".734")),
    Row(Q(".210"), 52, Q("1.4"), (6, 2, 6, 8), Q(".845"), Q(".772")),
    Row(Q(".130"), 60, Q("1.6"), (6, 4, 6, 8), Q(".754"), Q(".664")),
    Row(Q(".284"), 48, Q("1.5"), (4, 2, 6, 8), Q(".824"), Q(".804")),
    Row(Q(".180"), 56, Q("1.7"), (4, 4, 6, 8), Q(".743"), Q(".704")),
)

# -- The four elementary estimates and the eight filtered ones -- #
CASES = {
    "++++": Case(1, 1, 1, 0, 1),
    "+++-": Case(2, 7, 1, 1, 1),
    "++-": Case(3, 5, 1, 1, 1),
    "+-+": Case(4, 3, 1, 1, 1),
    "+--": Case(5, 15, 1, 2, 1),
    "+ small": Case(5, 1, 1, 0, 2),
    "-+": Case(6, 2, 1, 1, 1),
    "--": Case(7, 6, 1, 2, 1),
    "- small": Case(7, 2, 1, 1, 2),
    "0+": Case(8, 1, 4, 0, 2),
    "0-": Case(9, 6, 4, 1, 2),
    "00": Case(9, 1, 4, 0, 4),
}


# --- Independent rational enclosures --- #


################################################################
def require(valid: bool, message: str) -> None:
    """Reject an invalid certificate even if assertions are disabled."""
    if not valid:
        raise ArithmeticError(message)


################################################################
@cache
def odd_log(x: Q) -> Interval:
    """Use 2 atanh(t), t=(x-1)/(x+1), on each reduced factor in [1,2]."""
    require(x >= 1, "odd series requires x >= 1")
    if x > 2:
        exponent = (x.numerator // x.denominator).bit_length() - 1
        low, high = odd_log(x / 2**exponent)
        low_two, high_two = odd_log(Q(2))
        return low + exponent * low_two, high + exponent * high_two
    t = (x - 1) / (x + 1)
    lower = sum((2 * t**j / j for j in range(1, 29, 2)), Q(0))
    return lower, lower + 2 * t**29 / (29 * (1 - t**2))


################################################################
@cache
def positive_log(x: Q) -> Interval:
    """Integrate the geometric series for -log(1-t), with 0 <= t <= 1/2."""
    require(x >= 1, "positive series requires x >= 1")
    if x > 2:
        low, high = positive_log(Q(2))
        total_low = total_high = Q(0)
        while x > 2:
            x /= 2
            total_low += low
            total_high += high
        low, high = positive_log(x)
        return total_low + low, total_high + high
    t = 1 - 1 / x
    lower = sum((t**j / j for j in range(1, 65)), Q(0))
    return lower, lower + t**65 / (65 * (1 - t))


################################################################
@cache
def scaled_root(x: Q) -> Interval:
    """Enclose sqrt(x) between consecutive multiples of 10^-18."""
    require(x >= 0, "negative radicand")
    scale = 10**18
    floor = isqrt(x.numerator * scale**2 // x.denominator)
    return Q(floor, scale), Q(floor + 1, scale)


################################################################
@cache
def bisect_root(x: Q) -> Interval:
    """Halve a rational bracket for sqrt(x) without taking integer roots."""
    require(x >= 0, "negative radicand")
    low, high = Q(0), max(Q(1), x)
    for _ in range(100):
        middle = (low + high) / 2
        if middle**2 <= x:
            low = middle
        else:
            high = middle
    return low, high


# --- Endpoint inequalities in sections 1 through 3 --- #


################################################################
def check_units(log: Enclosure, root: Enclosure) -> None:
    """Check the factorial losses, explicit units and the impossible unit case."""
    n = START
    lower, upper = log(Q(n))
    low_two, high_two = log(Q(2))
    require(lower > 20, "log endpoint too small for monotonicity")
    require(n * (lower - 1) > 2 * upper, "x > n")
    require(n * (lower - 1) / 2 - high_two > Q(".46") * n * upper, "lower t")
    require(log(Q(3))[1] + high_two / 2 < Q(".001") * n * lower, "upper t")
    require(Q(n - 1, 2) - 1 > upper / low_two, "2-adic sign precision")
    loss = (2 + 2 * upper / low_two) * (LAST_PRIME - 1)
    require(loss < (1 - CLOSE) * n, "factorial loss in (2)")
    # The more general multiplier problem, (12) and (16). At the
    # endpoint (p-1)/log p is largest for the largest assigned prime.
    band_low = n * (lower - 1) - 3 * upper
    band_high = n * upper + 13 * upper + high_two
    require(band_low > 22 * upper, "x > n^11")
    require(band_low / 2 - high_two > Q(".46") * n * upper, "general lower t")
    height = band_high / 2 + 10 * upper + 2 * high_two
    require(height < Q(".501") * n * lower, "general upper t")
    loss = (2 + 5 * upper / low_two) * (LAST_PRIME - 1)
    require(loss < (1 - CLOSE) * n, "factorial loss in (12)")
    loss = (2 + 15 * upper / log(Q(LAST_PRIME))[0]) * (LAST_PRIME - 1)
    require(loss < (1 - CLOSE) * n, "factorial loss in (16)")
    require(Q(1, 16) + 16 * root(Q(1, 500))[1] / 6 < Q(1, 4), "cost in (14)")
    require(ROUNDING * LOCAL <= CLOSE, "P/N too small in (8)")
    require(log(Q(5, 2))[0] > Q(".9"), "least unit by trace")
    require(Q(".501") * upper < Q(".9") * n, "a < n^2")
    for d, x, y in UNIT_SOLUTIONS:
        require(x**2 - d * y**2 == 1, f"norm at D={d}")
        require(log(x + y * root(Q(d))[1])[1] < 5, f"small unit at D={d}")
    require(Q(".13") * root(Q(n))[0] * lower > 5, "small D cutoff")
    upper_unit = 60 * Q(".501") * upper / root(Q(n))[0] + (high_two + 2 * upper) / n
    lower_unit = CLOSE * log(Q(LAST_PRIME))[0] / (LAST_PRIME - 1)
    require(upper_unit < Q(".07") < lower_unit, "unit contradiction")


################################################################
def check_geometry(log: Enclosure, root: Enclosure) -> None:
    """Check (5), (6) and the uniform endpoint bounds used to derive (9)."""
    n = START
    lower, upper = log(Q(n))
    low_half, high_half = root(Q(n))
    low_quarter, high_quarter = root(low_half)[0], root(high_half)[1]
    min_c, max_c = Q(".13"), Q(".501")
    min_u, max_u = Q("1.4"), Q("1.8")
    min_m, max_m = 36, 60
    for row in ROWS:
        require(min_c <= row.c <= max_c, "regulator range")
        require(min_u <= row.u <= max_u, "column range")
        require(min_m <= row.m <= max_m, "degree range")
    require(max_m < (ROUNDING - 1) * min_u * n, "rounding mM")
    low_x = root(min_u * n * min_c * low_half / 2)[0]
    low_y = root(min_u * low_half / (8 * max_c))[0]
    y_factor = root(ROUNDING * max_u / (8 * min_c))[1]
    high_y = y_factor * high_quarter
    require(low_x > 10**6 and (max_m + 1) / low_x < Q(".0001"), "X bounds")
    require(low_y >= 105 and y_factor <= Q("1.4"), "Y bounds")
    require(Q(".46") / max_c > Q(".9"), "t/s")
    require(Q(".9") * low_half > 2 * high_y + 2, "distinct second coordinates")
    for dimension in (1, 3):
        spread = Q("1.0001") ** dimension * Q(107, 105) ** (4 - dimension)
        require(spread < MOMENT**2, "second moment")
    factor = min_m * low_quarter / root(2 * max_c * max_u)[1]
    require(factor > 4000, "binomial scale")
    require((high_y + Q("1.5")) * max_m < Q(".001") * min_u * n, "offset")
    require(Q(".501") * Q("1.0001") + Q("1.001") / factor < BINOMIAL, "(6)")
    require(2 * upper / n < FACTORIAL_COST, "N! allowance")
    require(BINOMIAL * min_m > root(2 * max_c * max_u)[1], "log term decreases")
    require(lower > 8, "L^2 exp(-L/4) decreases")
    require(root(Q(n + 1, n))[1] < ROUNDING, "sqrt(R/n)")
    require(log(Q(n + 1))[1] < lower + Q(".000001"), "log R")


# --- Splitting and rank bounds in §§2 and 4 --- #


################################################################
def small_primes() -> tuple[int, ...]:
    """Compare trial division with Wilson's test over exactly the required range."""
    candidates = range(2, LAST_PRIME + 1)
    trial = []
    for n in candidates:
        if all(n % d for d in range(2, isqrt(n) + 1)):
            trial.append(n)
    primes = tuple(trial)
    wilson = tuple(n for n in candidates if (factorial(n - 1) + 1) % n == 0)
    require(primes == wilson and primes[:4] == (2, 3, 5, 7), "prime list")
    return primes


################################################################
def splitting_cases() -> Iterator[tuple[str, str]]:
    """Include all unrestricted signs in the small and ramified cases."""
    for signs in product("+-0", repeat=4):
        pattern = "".join(signs)
        if signs[0] != "0":
            yield pattern, signs[0] + " small"
            if "0" in signs:
                continue
        labels = [label for label in CASES if pattern.startswith(label)]
        require(len(labels) == 1, f"ambiguous or missing row for {pattern}")
        yield pattern, labels[0]


################################################################
def group_bound(p: int, sign: str) -> int:
    """Check the local exponents and recover G/delta from the cyclic group."""
    # The norm-one residues have order dividing p-chi; at a ramified
    # prime the residue must be a sign. After passing to signs, an even
    # order is halved, while an odd order stays unchanged.
    order = {"0": 2, "+": p - 1, "-": p + 1}[sign]
    delta = Q(1, 2) if sign == "0" else Q(1)
    h = next(i for i in range(1, order + 1) if 2 * i % order == 0)
    exponent = order
    valuation = Q(1, 2)
    for _ in range({2: 2, 3: 1}.get(p, 0)):
        exponent *= p
        valuation = min(valuation + 1, p * valuation)
    require(exponent <= 60 and valuation > Q(1, p - 1), f"lifting at {p}")
    return int(2 * h / delta)


################################################################
def check_residues(p: int) -> None:
    """Test the exponents on the actual residue groups independently of order."""
    split = 1 if p == 2 else (p - 1) // 2
    inert = 3 if p == 2 else (p + 1) // 2
    require(group_bound(p, "+") == 2 * split, "split count")
    require(group_bound(p, "-") == 2 * inert, "inert count")
    require(group_bound(p, "0") == 4, "ramified count")
    for x in range(1, p):
        require(pow(x, split, p) in (1, p - 1), f"split sign at {p}")
        if x**2 % p == 1:
            require(x in (1, p - 1), f"ramified sign at {p}")

    # In the inert field take t² = b*t + d, using t²+t+1 at two
    # and a nonsquare d at odd primes. Conjugation sends t to b-t.
    squares = {x**2 % p for x in range(p)}
    b = 1 if p == 2 else 0
    d = 1 if p == 2 else next(x for x in range(p) if x not in squares)
    count = 0
    for x, y in product(range(p), repeat=2):
        if (x**2 + b * x * y - d * y**2) % p != 1:
            continue
        count += 1
        real, coefficient = 1, 0
        for _ in range(inert):
            real, coefficient = (
                (real * x + d * coefficient * y) % p,
                (real * y + coefficient * (x + b * y)) % p,
            )
        require(coefficient == 0 and real in (1, p - 1), f"inert sign at {p}")
    require(count == p + 1, f"inert group at {p}")


################################################################
def check_signs(primes: tuple[int, ...]) -> None:
    """Verify group budgets, regulator hypotheses and both assignment signs."""
    for a, b in product((-1, 1), repeat=2):
        sign = 1 if a == b else -1
        require(a == sign * b and b == sign * a, "ratio and trace signs")
    for p in primes:
        check_residues(p)
        if p > 7:
            require(max(group_bound(p, s) for s in "+-0") <= p + 1, "tail group")
    seen = set()
    for pattern, label in splitting_cases():
        seen.add(label)
        case = CASES[label]
        row = ROWS[case.row - 1]
        factors = [p for p in primes if case.modulus % p == 0]
        require(prod(factors) == case.modulus and len(factors) <= 2, "modulus")
        signs = dict(zip(primes[:4], pattern, strict=True))
        for p, budget in zip(primes[:4], row.groups, strict=True):
            require(group_bound(p, signs[p]) <= budget, f"{label} group at {p}")
        require(all(signs[p] != "+" for p in factors), f"{label} split filter")
        count = sum(signs[p] != "0" for p in factors)
        require(count == case.unramified and len(factors) - count <= 1, "filter count")
        for p in factors:
            require((signs[p] == "0") == (case.kappa % p == 0), "ramified filter")
        require(case.kappa == (4 if signs[2] == "0" else 1), "conductor")
        # D <= 7 has its own unit proof. For D > 7 there is a further
        # ramified prime when both 2 and 3 ramify.
        classes = 2 if label.endswith("small") else 1
        if signs[2] == "0":
            classes = 4 if signs[3] == "0" else 2
        require(case.classes == classes, "narrow class bound")
    require(seen == set(CASES), "unreachable splitting row")


################################################################
def local_minimum(m: int, g: int, a: Q) -> Q:
    """Evaluate the two branches of (8), including the cutoff at zero."""
    require(m > 0 and g > 0 and a >= 0, "invalid rank parameters")
    if a >= Q(1, g):
        return max(Q(0), (Q(1, g) - Q(1, m)) / 2)
    return max(Q(0), a - (a + Q(1, m)) ** 2 / (Q(2, g) + Q(2, m)))


################################################################
def by_error_rows(m: int, g: int, a: Q) -> Q:
    """Minimize instead in the fraction of error rows h = 1-z.

    Twice the cost times gm is (m+g)h² + 2m(ga-1)h + m-g.
    Project its stationary point onto the closed interval, then evaluate
    the original cost at that point.
    """
    require(m > 0 and g > 0 and a >= 0, "invalid rank parameters")
    h = min(Q(1), max(Q(0), m * (1 - g * a) / (m + g)))
    z = 1 - h
    return max(Q(0), h * a + z**2 / (2 * g) + (h**2 - 1) / (2 * m))


# --- Product formula, §5 --- #


################################################################
def left_bounds(row: Row, primes: tuple[int, ...]) -> tuple[Q, Q]:
    """Bound the prime sum directly, then by parts using logs of primorials."""
    direct = by_parts = Q(0)
    weights = []
    for i, p in enumerate(primes):
        g = row.groups[i] if i < 4 else p + 1
        a = LOCAL / (row.u * (p - 1))
        weight = local_minimum(row.m, g, a)
        other = by_error_rows(row.m, g, Q(9999, 10000 * (p - 1)) / row.u)
        require(weight == other, f"local minimum at {p}")
        direct += weight * odd_log(Q(p))[0]
        weights.append(other)
    weights.append(Q(0))
    primorial = 1
    for i, p in enumerate(primes):
        primorial *= p
        change = weights[i] - weights[i + 1]
        low, high = positive_log(Q(primorial))
        by_parts += change * (low if change >= 0 else high)
    return direct, by_parts


################################################################
def right_bound(row: Row, w: Q) -> Q:
    """Upper bound in (9) by direct substitution with outward rounding."""
    c, m, u = row.c, row.m, row.u
    length = odd_log(Q(START))[1]
    quarter = scaled_root(scaled_root(Q(START))[0])[0]
    argument = BINOMIAL * m / (w * scaled_root(2 * c * u)[0])
    cost = FACTORIAL_COST + (odd_log(argument)[1] + Q("1.5")) / m
    cost += length * (1 + Q(1, m)) / (4 * m)
    cost += MOMENT * m * scaled_root(2 * c / u)[1] * length * (1 + w) / (12 * quarter)
    return cost


################################################################
def below_by_fourth_power(row: Row, w: Q) -> bool:
    """Recheck (9) by squaring the log argument and clearing the fourth root."""
    length = positive_log(Q(START))[1]
    m = row.m
    square = (Q(13, 25) * m / w) ** 2 / (2 * row.c * row.u)
    remainder = row.right - Q(1, 100000) - (positive_log(square)[1] + 3) / (2 * m)
    remainder -= length * (m + 1) / (4 * m**2)
    coefficient = Q(207, 200) * m * length * (1 + w) / 12
    return (
        remainder > 0
        and START * remainder**4 > coefficient**4 * (2 * row.c / row.u) ** 2
    )


################################################################
def check_product(row: Row, primes: tuple[int, ...]) -> None:
    """Require the printed separation and strict bounds at both w endpoints."""
    label = f"(9) for c={row.c}, m0={row.m}"
    require(min(left_bounds(row, primes)) > row.left, f"left side of {label}")
    require(row.left > row.right, f"no contradiction in {label}")
    for w in (Q(1, 2), Q(1)):
        require(right_bound(row, w) < row.right, f"right side of {label} at w={w}")
        require(below_by_fourth_power(row, w), f"fourth power in {label} at w={w}")


# --- Regulator bounds, §6 --- #


################################################################
def direct_regulator(case: Case, primes: tuple[int, ...]) -> Q:
    """Upper bound for H/(sqrt(n) log n) from Ramaré or the products in (10)."""
    length, high = odd_log(Q(START))
    if case.modulus == 1:
        log_r = high + Q(".000001")
        if case.kappa == 1:
            return ROUNDING * log_r / (2 * case.classes * length)
        value = log_r / 4 + odd_log(Q(2))[1]
        return 2 * ROUNDING * value / (case.classes * length)

    factors = [p for p in primes if case.modulus % p == 0]
    f = prod((1 - Q(1, p) for p in factors), start=Q(1))
    # Every selected unramified prime is inert. The only selected
    # ramified prime is 2 in the even-conductor case.
    euler = prod((1 + Q(1, p) for p in factors if case.kappa % p), start=Q(1))
    conductor = case.kappa * (START + 1)
    error = 2 ** (len(factors) - case.unramified) / scaled_root(Q(conductor))[0]
    require(error < Q(".0001"), "smoothing error")
    value = odd_log(Q(conductor))[1] / 2 + Q("1.0001")
    value += odd_log(2**case.unramified / (2 * f))[1]
    value += sum(odd_log(Q(p))[1] / (p - 1) for p in factors)
    return (
        scaled_root(Q(conductor, START))[1]
        * f
        * value
        / (case.classes * length * euler)
    )


################################################################
def by_divisors(case: Case, primes: tuple[int, ...]) -> Q:
    """Reconstruct the bound for L(1,chi) before collecting the logs in (10)."""
    conductor = case.kappa * (START + 1)
    if case.modulus == 1:
        value = positive_log(Q(conductor))[1]
        if case.kappa == 1:
            return value / 2
        return value / 4 + positive_log(Q(2))[1] / 2

    modulus = case.modulus
    divisors = [d for d in range(1, modulus + 1) if modulus % d == 0]
    f = Q(sum(gcd(j, modulus) == 1 for j in range(1, modulus + 1)), modulus)
    active = [d for d in divisors if gcd(d, case.kappa) == 1]
    # mu(d) chi(d) = 1 for every active divisor, and 0 otherwise.
    euler = sum((Q(1, d) for d in active), Q(0))
    low, high = bisect_root(Q(conductor))
    low_z, high_z = len(active) * low / (2 * f), len(active) * high / (2 * f)
    require(len(divisors) / (2 * low_z) < f / 10000, "divisor error")
    value = Q(10001, 10000) * f
    for d in divisors:
        # Only the single-prime divisors have negative Möbius sign.
        if d in primes:
            value -= positive_log(low_z / d)[0] / d
        else:
            value += positive_log(high_z / d)[1] / d
    return value / euler


################################################################
def check_regulator(case: Case, primes: tuple[int, ...]) -> None:
    """Check each coefficient twice, eliminating sqrt(Delta/n) on the second pass."""
    c = ROWS[case.row - 1].c
    require(direct_regulator(case, primes) < c, f"regulator row {case.row}")
    conductor = case.kappa * (START + 1)
    bound = by_divisors(case, primes)
    budget = case.classes * c * positive_log(Q(START))[0]
    require(0 < conductor * bound**2 < START * budget**2, f"divisor row {case.row}")


# --- Entry point --- #


################################################################
def main() -> None:
    """Run both checks of every printed numerical bound."""
    primes = small_primes()
    check_signs(primes)
    for log, root in ((odd_log, scaled_root), (positive_log, bisect_root)):
        check_units(log, root)
        check_geometry(log, root)
    for row in ROWS:
        check_product(row, primes)
    for case in CASES.values():
        check_regulator(case, primes)
    print(
        f"{len(primes)} primes, {len(ROWS)} determinant rows, "
        f"{len(CASES)} regulator cases OK"
    )


################################################################
if __name__ == "__main__":
    main()
