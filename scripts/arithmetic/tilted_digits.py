"""Cross-check a digit-sum exponent, carry matrices and factorial valuations.

Run python3 -I scripts/arithmetic/tilted_digits.py from the repository root.
Both bounds on the variational minimum use rational arithmetic. A finite count
tests the exact arithmetic identities, without estimating an asymptotic rate.
"""

# --- Imports --- #
from collections import Counter
from fractions import Fraction
from typing import NamedTuple

# --- Configuration --- #
LOG_TERMS = 60
MERCATOR_TERMS = 180
DIGITS = 18
POWER_FLOOR = 981_512_763_473_977_611
ROOT_SCALE = 10**23
ROOT_FLOOR = 82_180_307_640_036_660_066_926
CARRY_BITS = 10
FIRST_BOX = 4
BOX_COUNTS = (
    3,
    6,
    12,
    32,
    41,
    82,
    170,
    297,
    540,
    1187,
    2149,
    3852,
    8540,
    15388,
    31200,
    62816,
    117975,
)


# --- Types and controls --- #


################################################################
class Bounds(NamedTuple):
    """Enclose one real by two rational numbers."""

    lower: Fraction
    upper: Fraction


################################################################
def require(valid: bool, label: str) -> None:
    """Check a control even under optimized Python."""
    if not valid:
        raise ArithmeticError(f"Failed control at {label}")


# --- First bound using the stationary equation --- #


################################################################
def log_ratio(x: Fraction) -> Bounds:
    """Bound log x for x>=1 by integrating the geometric series in v²."""
    if x < 1:
        raise ValueError("the logarithm argument must be at least one")
    v = (x - 1) / (x + 1)
    partial = Fraction()
    term = v
    for j in range(LOG_TERMS):
        partial += 2 * term / (2 * j + 1)
        term *= v * v
    return Bounds(partial, partial + 2 * term / ((2 * LOG_TERMS + 1) * (1 - v * v)))


################################################################
def stationary_bound() -> Bounds:
    """Bracket exp(-t) by derivative signs, then enclose each log separately."""
    lo = Fraction(ROOT_FLOOR, ROOT_SCALE)
    hi = Fraction(ROOT_FLOOR + 1, ROOT_SCALE)
    a, b = log_ratio(Fraction(2))
    c, d = log_ratio(Fraction(3))
    require(
        (1 + lo + lo * lo) * c > (1 + lo) * (lo + 2 * lo * lo) * b,
        "left derivative sign in z",
    )
    require(
        (1 + hi + hi * hi) * d < (1 + hi) * (hi + 2 * hi * hi) * a,
        "right derivative sign in z",
    )
    return Bounds(
        log_ratio(1 + 1 / hi).lower / b + log_ratio(1 + lo + lo * lo).lower / d - 1,
        log_ratio(1 + 1 / lo).upper / a + log_ratio(1 + hi + hi * hi).upper / c - 1,
    )


# --- Second bound using a tangent and no root bracket --- #


################################################################
def log_series(x: Fraction) -> Bounds:
    """Bound log x using the positive Mercator series at 1-1/x."""
    if x < 1:
        raise ValueError("Mercator series requires x>=1")
    t = 1 - 1 / x
    # Horner evaluation and a geometric majorant of the tail.
    value = Fraction()
    for j in range(MERCATOR_TERMS, 0, -1):
        value = (value + Fraction(1, j)) * t
    exponent = MERCATOR_TERMS + 1
    tail = t**exponent / (exponent * (1 - t))
    return Bounds(value, value + tail)


################################################################
def tangent_bound() -> Bounds:
    """Use one rational trial base and convexity on 0<=t<=1/4."""
    # The upper endpoint follows from log(5/4)<1/4.
    z = Fraction(821_803_076_400_366_600_669, 10**21)
    a, b = log_series(Fraction(2))
    c, d = log_series(Fraction(3))
    require(d < 2 * a, "negative derivative at zero")
    require(Fraction(4, 5) < z < 1, "trial parameter")
    require(305 * c > 468 * b, "positive derivative at log(5/4)")
    m = 1 / (1 + z)
    n = (z + 2 * z * z) / (1 + z + z * z)
    slope = max(abs(m / b - n / c), abs(m / a - n / d))
    x, y = log_series(1 + 1 / z)
    u, v = log_series(1 + z + z * z)
    return Bounds(x / b + u / d - 1 - slope / 4, y / a + v / c - 1)


################################################################
def check_power() -> None:
    """Require each enclosure separately to certify all reported digits."""
    left = Fraction(POWER_FLOOR, 10**DIGITS)
    right = Fraction(POWER_FLOOR + 1, 10**DIGITS)
    first, second = stationary_bound(), tangent_bound()
    for label, (lo, hi) in (("bracket", first), ("tangent", second)):
        require(left < lo <= hi < right, label)
    require(max(first.lower, second.lower) <= min(first.upper, second.upper), "overlap")


# --- Last carry is discarded --- #


################################################################
def carry_law(bits: int, shift: int) -> Counter[int]:
    """Propagate the two carry states as polynomials with integer coefficients."""
    if bits < 1 or not 0 <= shift < 1 << bits:
        raise ValueError("shift outside the bit range")
    zero, one = Counter({0: 1}), Counter[int]()
    for i in range(bits):
        if (shift >> i) & 1:
            split = zero
            zero, one = Counter(), Counter({k: 2 * v for k, v in one.items()})
        else:
            split = one
            zero, one = Counter({k: 2 * v for k, v in zero.items()}), Counter()
        for delta, count in split.items():
            zero[delta + 1] += count
            one[delta - 1] += count
    return zero + one


################################################################
def check_carries() -> tuple[int, int]:
    """Compare every coefficient with direct popcounts after modular addition."""
    laws = pairs = 0
    for bits in range(1, CARRY_BITS + 1):
        size = 1 << bits
        for shift in range(size):
            direct = Counter(
                ((v + shift) % size).bit_count() - v.bit_count() for v in range(size)
            )
            require(carry_law(bits, shift) == direct, f"carry {bits} {shift}")
            laws += 1
            pairs += size
    return laws, pairs


# --- Two descriptions of the exceptional set --- #


################################################################
def ternary(n: int) -> int:
    """Sum the base-three digits directly."""
    if n < 0:
        raise ValueError("digit sum requires a nonnegative argument")
    total = 0
    while n:
        n, digit = divmod(n, 3)
        total += digit
    return total


################################################################
def check_boxes() -> tuple[int, ...]:
    """Compare every digit difference with incremental factorial valuations."""
    v2, v3 = -2, 0
    totals = [0] * len(BOX_COUNTS)
    for n in range(1, 1 << (FIRST_BOX + len(BOX_COUNTS))):
        x = n
        while x % 2 == 0:
            x //= 2
            v2 += 1
        while x % 3 == 0:
            x //= 3
            v3 += 1
        if n < 1 << FIRST_BOX:
            continue
        delta = ternary(n) - n.bit_count()
        if delta != 2 + v2 - 2 * v3:
            raise ArithmeticError(f"valuation identity at {n}")
        totals[n.bit_length() - 1 - FIRST_BOX] += int(delta == 2)
    require(tuple(totals) == BOX_COUNTS, "dyadic counts")
    return tuple(totals)


# --- Entry point --- #


################################################################
def main() -> None:
    """Replay the finite controls in the digit-sum argument."""
    check_power()
    print(f"0.{POWER_FLOOR} < sigma < 0.{POWER_FLOOR + 1}")
    laws, pairs = check_carries()
    print(f"carry_laws={laws} shift_input_pairs={pairs}")
    counts = check_boxes()
    print(f"dyadic_exponents={FIRST_BOX}..{FIRST_BOX + len(counts) - 1}")
    print(f"h=2 counts={counts} total={sum(counts)}")


if __name__ == "__main__":
    main()
