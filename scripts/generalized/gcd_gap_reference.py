#!/usr/bin/env python3
"""Independent exact reference for the factorial gap--gcd construction.

This implementation factors each integer from 2 through n by trial division,
multiplies the factorial iteratively, extracts integer roots by bisection, and
computes gcds with the Euclidean algorithm. It imports no research implementation
and does not use a prime sieve, Legendre's formula, Newton iteration, or math.gcd.
"""

# --- Imports --- #
from __future__ import annotations

import argparse
import json
import sys
from functools import cache

# --- Helpers --- #


################################################################
def _euclidean_gcd(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


################################################################
@cache
def _factorial_profile(n: int) -> tuple[int, tuple[tuple[int, int], ...]]:
    factorial = 1
    valuations: dict[int, int] = {}
    for integer in range(2, n + 1):
        factorial *= integer
        remaining = integer
        divisor = 2
        while divisor * divisor <= remaining:
            while remaining % divisor == 0:
                valuations[divisor] = valuations.get(divisor, 0) + 1
                remaining //= divisor
            divisor += 1
        if remaining > 1:
            valuations[remaining] = valuations.get(remaining, 0) + 1
    return factorial, tuple(sorted(valuations.items()))


################################################################
def _integer_root(integer: int, degree: int) -> int:
    lower = 0
    upper = 1 << ((integer.bit_length() + degree - 1) // degree)
    while upper - lower > 1:
        midpoint = (upper + lower) // 2
        if midpoint**degree <= integer:
            lower = midpoint
        else:
            upper = midpoint
    return lower


################################################################
def construction(n: int, k: int, gamma_num: int, gamma_den: int) -> dict[str, int]:
    """Return both exact rounded constructions for 0 <= gamma_num/gamma_den <= 1.

    The returned rational parameter is in lowest terms. The factorial index and
    degree must both be at least two. Booleans are not accepted as integers.
    """
    if any(type(value) is not int for value in (n, k, gamma_num, gamma_den)):
        raise TypeError("n, k, gamma_num, and gamma_den must be integers")
    if n < 2 or k < 2:
        raise ValueError("n and k must both be at least two")
    if gamma_den <= 0 or not 0 <= gamma_num <= gamma_den:
        raise ValueError("gamma must have positive denominator and lie in [0, 1]")
    common = _euclidean_gcd(gamma_num, gamma_den)
    gamma_num //= common
    gamma_den //= common

    factorial, valuations = _factorial_profile(n)
    h = 1
    for prime, exponent in valuations:
        h *= prime ** ((gamma_num * exponent) // (gamma_den * k))
    scale = h**k
    quotient, remainder = divmod(factorial, scale)
    if remainder:
        raise AssertionError("the constructed scale does not divide the factorial")
    root = _integer_root(quotient, k)
    if not root**k < quotient < (root + 1) ** k:
        raise AssertionError("factorial quotient is unexpectedly a perfect power")

    lower_base = h * root
    upper_base = h * (root + 1)
    lower_power = lower_base**k
    upper_power = upper_base**k
    return {
        "n": n,
        "k": k,
        "gamma_num": gamma_num,
        "gamma_den": gamma_den,
        "factorial": factorial,
        "h": h,
        "quotient": quotient,
        "root": root,
        "lower_base": lower_base,
        "lower_gap": factorial - lower_power,
        "lower_gcd": _euclidean_gcd(factorial, lower_power),
        "upper_base": upper_base,
        "upper_gap": upper_power - factorial,
        "upper_gcd": _euclidean_gcd(factorial, upper_power),
    }


# --- Entry point --- #


################################################################
def main() -> None:
    """Print one construction as an exact integer JSON object."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("k", type=int)
    parser.add_argument("gamma_num", type=int)
    parser.add_argument("gamma_den", type=int)
    args = parser.parse_args()
    result = construction(args.n, args.k, args.gamma_num, args.gamma_den)
    # This is a local research CLI whose requested output consists of exact
    # integers, including factorials exceeding Python's default digit limit.
    sys.set_int_max_str_digits(0)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
