"""Bound a factorial/primorial ratio by exact sieving of counts and logarithm intervals.

The working precision is fixed-point 10^-32 for every outward-rounded bound.
Only scalar integer logarithms call Decimal.ln, which is correctly rounded.

Without options the script uses the standard library only; this is the one method
that stands for the constants of claim E1.30 at the frontier 10^9.

THE OPTION --gmp-check NEEDS A PACKAGE OUTSIDE THE STANDARD LIBRARY: gmpy2 (GMP and
MPFR). It is not a dependency of this project and is not an approved tool in the
workspace; installing it needs the owner's approval. With the option and without the
package the script stops at once with a message. A second method in the standard
library is an open task.
"""

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from importlib import import_module
from math import isqrt, prod
from types import ModuleType
from typing import NamedTuple

SCALE = 10**32
MISSING_GMPY2 = (
    "height_threshold.py --gmp-check needs the gmpy2 package, which is not installed. "
    "It is not an approved tool in this workspace. Run the script without --gmp-check "
    "for the standard-library computation."
)


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


class Interval(NamedTuple):
    """Outward-rounded fixed-point endpoints."""

    lo: int
    hi: int


def integer_log(n: int) -> Interval:
    """Bound log(n) with a correctly rounded Decimal logarithm and guard digits."""
    if n == 1:
        return Interval(0, 0)
    with localcontext() as ctx:
        ctx.prec = 42 + len(str(n.bit_length()))
        q = int(Decimal(n).ln().scaleb(32))
    return Interval(q - 1, q + 2)


def lower_correction(n: int) -> int:
    """Lower Robbins bound on the fixed-point Stirling remainder."""
    return SCALE // (12 * n + 1)


def upper_correction(n: int) -> int:
    """Upper Robbins bound on the fixed-point Stirling remainder."""
    return SCALE // (12 * n) + 1


def primes_and_log_factorial(n: int) -> tuple[int, Interval, Interval]:
    """Compute pi(n), enclose theta(n) and log(n!), without enumerating up to n."""
    if n < 2:
        raise ValueError("the frontier must be at least two")
    root = isqrt(n)
    # All floor quotients n//k and all small integers. For v≥p² the sieve
    # will need floor(v/p), which is another member of this list.
    values = [n // k for k in range(1, n // (root + 1) + 1)]
    values.extend(range(root, 0, -1))
    lower: dict[int, int] = {1: 0}
    upper: dict[int, int] = {1: 0}
    for k in range(2, root + 1):
        term = integer_log(k)
        lower[k] = lower[k - 1] + term.lo
        upper[k] = upper[k - 1] + term.hi

    # log(sqrt(2*pi)) cancels on taking a difference from root!.
    at_root = integer_log(root)
    base_lo = (
        lower[root]
        - ((2 * root + 1) * at_root.hi // 2 + 1)
        + root * SCALE
        - upper_correction(root)
    )
    base_hi = (
        upper[root]
        - (2 * root + 1) * at_root.lo // 2
        + root * SCALE
        - lower_correction(root)
    )
    for v in values:
        if v <= root:
            break
        term = integer_log(v)
        lower[v] = (
            base_lo + (2 * v + 1) * term.lo // 2 - v * SCALE + lower_correction(v)
        )
        upper[v] = (
            base_hi + (2 * v + 1) * term.hi // 2 + 1 - v * SCALE + upper_correction(v)
        )
    logfact = Interval(lower[n], upper[n])
    counts = {v: v - 1 for v in values}
    for p in range(2, root + 1):
        if counts[p] == counts[p - 1]:
            continue
        prime_log = integer_log(p)
        base_count = counts[p - 1]
        base_lo, base_hi = lower[p - 1], upper[p - 1]
        square = p * p
        for v in values:
            if v < square:
                break
            u = v // p
            removed = counts[u] - base_count
            counts[v] -= removed
            lower[v] -= upper[u] - base_lo + removed * prime_log.hi
            upper[v] -= lower[u] - base_hi + removed * prime_log.lo
    return counts[n], Interval(lower[n], upper[n]), logfact


def window_minimum(frontier: int, power: int) -> int:
    """Compare all 210 values of n!/P(n)^power by exact rational arithmetic."""
    ratio = Fraction(1)
    ratios = []
    for n in range(frontier + 1, frontier + 211):
        prime = n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))
        ratio *= Fraction(n, n**power if prime else 1)
        ratios.append(ratio)
    if frontier == 10**9 and power == 4:
        # Earlier positions also exceed the first at every smaller slope.
        require(
            all(r > ratios[0] for r in ratios[1:8]),
            "check failed: all(r > ratios[0] for r in ratios[1:8])",
        )
    minimum = min(ratios)
    if ratios.count(minimum) != 1:
        raise ValueError("the minimum is attained more than once")
    return frontier + 1 + ratios.index(minimum)


def decimal_threshold(n: int, power: int, theta: Interval, logfact: Interval) -> int:
    """Enclose the limiting base-ten log, printing endpoints rounded outwards."""
    two = integer_log(2)
    ten = integer_log(10)
    lo = Fraction(logfact.lo - 2 * two.hi - power * theta.hi, 2 * ten.hi)
    hi = Fraction(logfact.hi - 2 * two.lo - power * theta.lo, 2 * ten.lo)
    decade = lo.__floor__()
    if lo < 0 or decade != hi.__floor__():
        raise ValueError("the interval does not determine one nonnegative decade")
    lo6 = (10**6 * lo).__floor__()
    hi6 = (10**6 * hi).__ceil__()
    print(
        f"2s={power}, n={n}, log10 bound in "
        f"[{lo6 // 10**6}.{lo6 % 10**6:06}, {hi6 // 10**6}.{hi6 % 10**6:06}]"
    )
    return decade


def load_gmpy2() -> ModuleType:
    """Return the gmpy2 module, or stop with a clear message when it is missing."""
    try:
        return import_module("gmpy2")
    except ImportError as error:
        raise SystemExit(MISSING_GMPY2) from error


def gmp_decade(n: int, power: int, primorial: int) -> tuple[int, int]:
    """Independently enclose the threshold using GMP and directed MPFR operations."""
    gmp = load_gmpy2()
    shift = max(0, primorial.bit_length() - 256)
    leading = primorial >> shift
    with gmp.context(precision=256, round=gmp.RoundDown):
        logf_lo = gmp.lngamma(n + 1)
        logp_lo = gmp.log(leading) + shift * gmp.log(2)
        logten_lo = gmp.log(10)
        logfour_lo = gmp.log(4)
    with gmp.context(precision=256, round=gmp.RoundUp):
        logf_hi = gmp.lngamma(n + 1)
        logp_hi = gmp.log(leading + 1) + shift * gmp.log(2)
        logten_hi = gmp.log(10)
        logfour_hi = gmp.log(4)
        deducted_hi = logfour_hi + power * logp_hi
    with gmp.context(precision=256, round=gmp.RoundDown):
        lo = (logf_lo - deducted_hi) / (2 * logten_hi)
        deducted_lo = logfour_lo + power * logp_lo
    with gmp.context(precision=256, round=gmp.RoundUp):
        hi = (logf_hi - deducted_lo) / (2 * logten_lo)
    return int(gmp.floor(lo)), int(gmp.floor(hi))


def main() -> None:
    """Run tail comparisons and optionally an independent exact-primorial check."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=int, default=10**9)
    parser.add_argument("--gmp-check", action="store_true")
    args = parser.parse_args()
    frontier = args.frontier
    if frontier < 100_000:
        parser.error("the 210-step transfer proof below uses frontier >= 100000")
    results = {}
    # Fail before any work when the optional package is missing.
    gmp = load_gmpy2() if args.gmp_check else None
    for power in (2, 3, 4):
        n = window_minimum(frontier, power)
        if n not in results:
            _, theta, logfact = primes_and_log_factorial(n)
            primorial = gmp.primorial(n) if gmp is not None else None
            results[n] = theta, logfact, primorial
        theta, logfact, primorial = results[n]
        exponent = decimal_threshold(n, power, theta, logfact)
        if gmp is not None:
            if primorial is None:
                raise ValueError("the GMP primorial was not computed")
            # Independent relative comparisons using products from the window origin.
            primes = [p for p in range(frontier + 1, frontier + 211) if gmp.is_prime(p)]
            ratios = [
                Fraction(
                    prod(range(frontier + 1, k + 1)),
                    prod(p for p in primes if p <= k) ** power,
                )
                for k in range(frontier + 1, frontier + 211)
            ]
            if [frontier + 1 + i for i, r in enumerate(ratios) if r == min(ratios)] != [
                n
            ]:
                raise ValueError("independent window comparison disagrees")
            if gmp_decade(n, power, primorial) != (exponent, exponent):
                raise ValueError("independent GMP/MPFR check disagrees")
    if gmp is not None:
        print("All window minima and decimal floors agree with GMP/MPFR.")


if __name__ == "__main__":
    main()
