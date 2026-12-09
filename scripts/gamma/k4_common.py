"""Exact problem definition and reporting constants for the K4 reconstruction.

The two numerical methods deliberately do not share logarithm, interval, or
event-decision code. They share only this rational specification and exact oracle.
"""

from functools import lru_cache
from math import factorial

BASES = (2, 3)
TOLERANCES = (
    (1, 10_000),
    (1, 1_000),
    (1, 100),
    (1, 20),
    (1, 10),
    (1, 4),
    (1, 2),
    (3, 4),
)
CUTOFFS = (1_000, 10_000, 100_000, 1_000_000)


@lru_cache(maxsize=32)
def exact_factorial(n: int) -> int:
    """Return the exact factorial used only for endpoint fallbacks and tests."""
    if n < 1:
        raise ValueError("The K4 sampling convention is n >= 1.")
    return factorial(n)


def adjacent_powers(value: int, base: int) -> tuple[int, int]:
    """Find b^j <= value < b^(j+1) by an entirely integer binary search."""
    if value < 1 or base < 2:
        raise ValueError("Require a positive value and an integer base >= 2.")
    lo, hi = 0, value.bit_length()
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if base**mid <= value:
            lo = mid
        else:
            hi = mid
    lower = base**lo
    return lower, base * lower


def exact_event(n: int, base: int, numerator: int, denominator: int) -> bool:
    """Decide |b^j - n!| <= (numerator/denominator) n! for some j >= 0.

    This is the closed event. No logarithms or floating-point values enter the test.
    Checking the two neighboring powers is sufficient by monotonicity.
    """
    if not 0 <= numerator < denominator:
        raise ValueError("Require a rational tolerance in [0, 1).")
    value = exact_factorial(n)
    return any(
        denominator * abs(power - value) <= numerator * value
        for power in adjacent_powers(value, base)
    )


def exact_mask(n: int) -> int:
    """Encode all exact indicators, base first then tolerance in listed order."""
    result = 0
    for base_index, base in enumerate(BASES):
        for index, (numerator, denominator) in enumerate(TOLERANCES):
            if exact_event(n, base, numerator, denominator):
                result |= 1 << (base_index * len(TOLERANCES) + index)
    return result
