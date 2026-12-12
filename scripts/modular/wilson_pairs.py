"""Verify reflected factorial pairs, prime windows and power expansions.

Run python3 -I scripts/modular/wilson_pairs.py from the repository root.
A mark means n! is a nonsquare modulo p. A witness means n!+1 is a nonsquare.
In a window the reported witnessed count requires both at the same prime.
"""

# --- Imports --- #
from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import comb, factorial, isqrt, prod
from typing import NamedTuple

# --- Configuration --- #
PRIME_BOUND = 3_000
MINIMUM_PRIME = 17
FIRST_PREFIX = 3
BOXES = (64, 128, 256, 512)
WINDOW_BOUND = 16
BLOCK_LENGTHS = range(1, 5)
BAND = (3, 5, 7, 11, 13, 17, 19)
RECURRENCE_SIZES = range(1, 97)
EXPANSION_RANGE = range(23, 98)
EXPANSION_POWERS = range(1, 5)
# Values at 1,3,5,7 modulo eight for the trivial character, chi_-8 and chi_8.
TWISTS = ((1, 1, 1, 1), (1, 1, -1, -1), (1, -1, -1, 1))

# -- Reported finite totals -- #
EXPECTED_PRIMES = 424
EXPECTED_PREFIXES = (147_384, 36_791, 210, 18_626)
EXPECTED_WINDOWS = (8_160, 4_803, 573, 26_249)
EXPECTED_POWERS = (299_440, 204)


# --- Types --- #


################################################################
class Row(NamedTuple):
    """Factorial residue and the two Legendre symbols for n! and n!+1."""

    residue: int
    mark: int
    sign: int


type PrimeRows = dict[int, list[Row]]


# --- Direct signs and twists --- #


################################################################
def require(condition: bool, label: str) -> None:
    """Keep checks active in optimized Python and report the failing case."""
    if not condition:
        raise ArithmeticError(f"Witness check failed at {label}")


################################################################
def trial_prime(number: int) -> bool:
    """Check all possible small divisors."""
    return number >= 2 and all(number % q for q in range(2, isqrt(number) + 1))


################################################################
def legendre(number: int, p: int) -> int:
    """Evaluate the Legendre symbol by Euler's criterion, including zero."""
    result = pow(number, (p - 1) // 2, p)
    return -1 if result == p - 1 else result


################################################################
def direct_rows(p: int) -> list[Row]:
    """Use a forward product and an exhaustive set of nonzero squares."""
    squares = {j * j % p for j in range(1, p)}
    result: list[Row] = []
    residue = 1
    for n in range(p):
        if n:
            residue = residue * n % p
        mark = 1 if residue in squares else -1
        shifted = (residue + 1) % p
        sign = 1 if shifted in squares else -1
        result.append(Row(residue, mark, sign if shifted else 0))
    return result


################################################################
def twist(number: int, kind: int) -> int:
    """Evaluate an allowed character at an odd argument."""
    if number % 2 == 0:
        raise ValueError("Twists require odd arguments")
    return TWISTS[kind][(number % 8) // 2]


################################################################
def normalized_product(p: int, number: int, kind: int) -> int:
    """Evaluate the normalized sign on either member of a distance-two pair."""
    return twist(number, kind) * legendre(number, p)


################################################################
def check_examples() -> None:
    """Check zeros and the two possible orientations of a marked pair."""
    require(direct_rows(11)[5] == (10, -1, 0), "collapsed pair at 11")
    pair = direct_rows(13)
    require(pair[5][1:] == pair[7][1:] == (1, 1), "ordinary pair at 13")
    pair = direct_rows(29)
    require(pair[9] == (3, -1, 1) and pair[19] == (10, -1, -1), "orientation one")
    require(pair[11] == (11, -1, -1) and pair[17] == (8, -1, 1), "orientation two")
    for ell, pivot, kind in ((1, 5, 1), (3, 3, 2)):
        valid = []
        for a, b in product((1, -1), repeat=2):
            signs = (1, a, b, a * b)
            if all(signs[t // 2] == signs[((t + 2) % 8) // 2] for t in (ell, ell + 4)):
                valid.append(signs)
        require(valid == [TWISTS[0], TWISTS[kind]], f"allowed signs {ell}")
        require(twist(pivot, kind) == -1, f"normalization {ell}")


# --- Reflection and marked pairs --- #


################################################################
def reflected_rows(p: int, rows: list[Row]) -> Iterator[tuple[int, Row, Row]]:
    """Check both half-factorial formulas and all signs against the direct table."""
    h = (p - 1) // 2
    center = factorial(h) % p
    parity = (-1) ** (h + 1)
    require(center**2 % p == parity % p, f"center at {p}")
    odd_product = power_two = 1
    for s in range(p // 4 + 1):
        if s:
            odd_product = odd_product * (2 * s - 1) % p
            power_two = 2 * power_two % p
        right = center * odd_product * pow(power_two, -1, p) % p
        left = center * (-1) ** s * power_two * pow(odd_product, -1, p) % p
        upper, lower = rows[h + s], rows[h - s]
        case = f"p={p} s={s}"
        require(
            (right, left) == (upper.residue, lower.residue), f"double factorial {case}"
        )
        for value, mark, shifted in (upper, lower):
            require(legendre(value, p) == mark, f"mark {case}")
            require(legendre(value + 1, p) == shifted, f"shifted mark {case}")
        if upper.sign == 0:
            require((parity * odd_product**2 - power_two**2) % p == 0, f"zero {case}")
        yield s, upper, lower


################################################################
def check_reflection(p: int, rows: list[Row]) -> tuple[int, int, int, int]:
    """Count marked witnesses, singular upper shifts and normalized mismatches."""
    h = (p - 1) // 2
    ell, pivot, multiplier = (1, 5, 1) if p % 4 == 3 else (3, 3, 2)
    kind = multiplier if legendre(pivot, p) == -1 else 0
    require(normalized_product(p, pivot, kind) == 1, f"twist at {p}")
    prefixes = witnessed = predicted = mismatches = 0
    singular: list[int] = []
    gap_counts: Counter[int] = Counter()
    cube = 1
    for s, upper, lower in reflected_rows(p, rows):
        case = f"p={p} s={s}"
        if upper.sign == 0:
            if singular:
                gap = s - singular[-1]
                gap_counts[gap] += 1
                require(gap_counts[gap] <= gap, f"polynomial root count {case}")
            singular.append(s)
        # Separate short gaps, with at most j roots at gap j, from longer gaps.
        if (cube + 1) ** 3 <= s:
            cube += 1
        bound = 1 + cube * (cube + 1) // 2 + s // cube
        require(len(singular) <= bound, f"singular bound {case}")
        if (h + s) % 2:
            require(upper.residue * lower.residue % p == 1, f"mirror {case}")
            require(upper.mark == lower.mark, f"marks {case}")
            require(lower.sign == upper.mark * upper.sign, f"orientation {case}")
            if s:
                witnessed += int(upper.mark == upper.sign == -1)
                witnessed += int(lower.mark == lower.sign == -1)
                predicted += int(upper.mark == -1 and upper.residue != p - 1)
        if s % 4 == ell:
            start = (s - 1) // 2
            first = normalized_product(p, s, kind)
            second = normalized_product(p, s + 2, kind)
            ratio = rows[h + start].mark * rows[h + start + 2].mark
            require(first * second == ratio, f"normalized pair {case}")
            mismatches += int(first != second)
        if s >= FIRST_PREFIX:
            require(witnessed == predicted, f"prefix witness count {case}")
            require(mismatches <= 2 * (witnessed + len(singular) + 1), f"bound {case}")
            prefixes += 1
    return prefixes, witnessed, len(singular), mismatches


# --- Prime lists around 2n+1 --- #


################################################################
def gap_indices(primes: list[int], x: int, width: int) -> set[int]:
    """Count odd indices in [x,2x) whose closed prime window lies in an open gap."""
    gaps = set()
    for left, right in pairwise(primes):
        first = max(2 * x + 1, left + 2 * width + 1)
        stop = min(4 * x + 1, right - 2 * width)
        for center in range(first, stop):
            if center % 4 == 3:
                gaps.add((center - 1) // 2)
    return gaps


################################################################
def check_products(
    rows: PrimeRows, actual: tuple[int, ...], x: int, n: int, width: int
) -> int:
    """Compare mark ratios with products anchored at the first prime."""
    anchor = actual[0]
    checked = 0
    for length in BLOCK_LENGTHS:
        start = n - 2 * length
        if start < x or abs(anchor - (2 * start + 1)) > 2 * width:
            continue
        if abs(actual[-1] - (2 * start + 1)) > 2 * width:
            continue
        offset = start - (anchor - 1) // 2
        for p in actual:
            delta = (p - anchor) // 2
            # The even number of factors cancels the Legendre symbol of two.
            factors = (2 * (offset - delta + j) - 1 for j in range(1, n - start + 1))
            ratio = rows[p][n].mark * rows[p][start].mark
            require(legendre(prod(factors), p) == ratio, f"block {p} {n}")
            checked += 1
    return checked


################################################################
def check_windows(rows: PrimeRows) -> tuple[int, int, int, int]:
    """Compare true lists, gap counts and normalized factors at full prime tuples."""
    primes = sorted(rows)
    lists = witnessed = empty = products = 0
    for x, width in product(BOXES, range(WINDOW_BOUND + 1)):
        require(primes[0] < 2 * x + 1 - 2 * width, "left prime coverage")
        require(primes[-1] > 4 * x + 2 * width, "right prime coverage")
        missing: set[int] = set()
        last: dict[tuple[int, ...], int] = {}
        for n in range(x + 1, 2 * x, 2):
            actual = tuple(p for p in primes if abs(p - (2 * n + 1)) <= 2 * width)
            lists += 1
            if not actual:
                missing.add(n)
                empty += 1
                continue
            if actual in last:
                require(n == last[actual] + 2, f"noncontiguous list {x} {n} {width}")
            last[actual] = n
            witnessed += int(any(rows[p][n][1:] == (-1, -1) for p in actual))
            products += check_products(rows, actual, x, n, width)
        require(missing == gap_indices(primes, x, width), f"prime gaps {x} {width}")
    return lists, witnessed, empty, products


# --- Products with and without repetition --- #


################################################################
def check_recurrence() -> int:
    """Compare the recurrence with coefficients of (1-x)^negative (1+x)^positive."""
    cases = 0
    for size in RECURRENCE_SIZES:
        for negative in range(size + 1):
            total = size - 2 * negative
            previous, current = 1, total
            for j in range(2, size + 1):
                expected = sum(
                    (-1) ** i * comb(negative, i) * comb(size - negative, j - i)
                    for i in range(j + 1)
                )
                step = total * current - (size - j + 2) * previous
                require(step == j * expected, f"power recurrence {size} {negative} {j}")
                if 2 * total >= size and 18 * (j - 1) <= size:
                    require(3 * j * expected >= size * current > 0, "power lower bound")
                previous, current = current, expected
                cases += 1
    return cases


################################################################
def check_expansions() -> int:
    """Check both distinct and repeated products and their exact rational weights."""
    cases = 0
    primes = [p for p in EXPANSION_RANGE if trial_prime(p)]
    for k in EXPANSION_POWERS:
        repeated = Counter(prod(t) for t in product(BAND, repeat=k))
        distinct = {prod(t) for t in combinations(BAND, k)}
        require(max(repeated.values()) <= factorial(k), f"ordered product count {k}")
        require(len(distinct) == comb(len(BAND), k), f"squarefree products {k}")
        for p, kind in product(primes, range(len(TWISTS))):
            signs = [normalized_product(p, q, kind) for q in BAND]
            base = sum(Fraction(s, q) for s, q in zip(signs, BAND, strict=True))
            expanded = sum(
                Fraction(multiplicity * normalized_product(p, m, kind), m)
                for m, multiplicity in repeated.items()
            )
            require(base**k == expanded, f"weighted power {p} {k} {kind}")
            symmetric = sum(prod(t) for t in combinations(signs, k))
            reduced = sum(normalized_product(p, m, kind) for m in distinct)
            require(symmetric == reduced, f"symmetric power {p} {k} {kind}")
            cases += 1
    return cases


# --- Entry point --- #


################################################################
def main() -> None:
    """Replay the finite identities underpinning both reflection results."""
    check_examples()
    rows: PrimeRows = {}
    prefixes = witnesses = zeros = disagreements = 0
    for p in range(MINIMUM_PRIME, PRIME_BOUND + 1):
        if not trial_prime(p):
            continue
        rows[p] = direct_rows(p)
        count, marked, singular, mismatches = check_reflection(p, rows[p])
        prefixes += count
        witnesses += marked
        zeros += singular
        disagreements += mismatches
    require(len(rows) == EXPECTED_PRIMES, "prime count")
    totals = prefixes, witnesses, zeros, disagreements
    require(totals == EXPECTED_PREFIXES, "prefix counts")
    lists, witnessed, empty, products = check_windows(rows)
    require((lists, witnessed, empty, products) == EXPECTED_WINDOWS, "window counts")
    recurrence = check_recurrence()
    expansions = check_expansions()
    require((recurrence, expansions) == EXPECTED_POWERS, "power counts")
    print(f"primes={len(rows)} prefixes={prefixes} witnesses_at_maximum={witnesses}")
    print(f"singular_shifts={zeros} mismatches_at_maximum={disagreements}")
    print(f"lists={lists} witnessed={witnessed} empty={empty}")
    print(f"recurrence_steps={recurrence} expansions={expansions}")


if __name__ == "__main__":
    main()
