"""Certify the finite part of the sharp primorial threshold after P4.

Run from a checkout with python3 -I scripts/geometry/abc_primorial_threshold.py.
The 30- and 210-step inequalities transfer each minimum to its whole tail.
"""

import sys
from fractions import Fraction
from math import factorial, isqrt, prod
from pathlib import Path

FIRST = 100_001


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def prime_by_trial(n: int) -> bool:
    """Decide primality independently of the project sieve."""
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def square_decade(numerator: int, denominator: int) -> int:
    """Find k with 10^(2k) <= numerator/denominator < 10^(2k+2)."""
    quotient = numerator // denominator
    require(quotient >= 1, "check failed: quotient >= 1")
    low = 0
    high = quotient.bit_length() // 6 + 1  # 10^2 > 2^6.
    while high > low + 1:
        mid = (low + high) // 2
        if 10 ** (2 * mid) <= quotient:
            low = mid
        else:
            high = mid
    return low


def verify_window(power: int, length: int, expected_decade: int) -> None:
    """Compare a factorial/sieve computation with a prime-valuation computation."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
    from brocard_tools.numbers import factorial_valuation, primes_up_to

    window = range(FIRST, FIRST + length)
    primes = set(primes_up_to(window[-1]))
    relative = {FIRST: Fraction(1)}
    for n in window[1:]:
        factor = Fraction(1, n ** (power - 1)) if n in primes else Fraction(n)
        relative[n] = relative[n - 1] * factor

    # Evaluate each prefix independently using trial-divided primes.
    trial_primes = [p for p in range(2, window[-1] + 1) if prime_by_trial(p)]
    new_primes = [p for p in trial_primes if p > FIRST]
    direct = {
        n: Fraction(
            prod(range(FIRST + 1, n + 1)),
            prod(p for p in new_primes if p <= n) ** power,
        )
        for n in window
    }
    require(direct == relative, "check failed: direct == relative")
    minimum = min(direct.values())
    minimizers = [n for n in window if direct[n] == minimum]
    require(minimizers == [100_003], "check failed: minimizers == [100_003]")
    n = minimizers[0]

    # Compare n!/(4 * primorial(n)^power) as an unreduced ratio in both methods.
    numerator = factorial(n)
    denominator = 4 * prod(p for p in primes if p <= n) ** power
    positive = 1
    negative = 4
    for p in trial_primes:
        if p > n:
            break
        exponent = factorial_valuation(n, p) - power
        if exponent >= 0:
            positive *= p**exponent
        else:
            negative *= p ** (-exponent)
    require(
        numerator * negative == positive * denominator,
        "check failed: numerator * negative == positive * denominator",
    )
    k = square_decade(numerator, denominator)
    require(k == expected_decade, "check failed: k == expected_decade")
    require(
        negative * 10 ** (2 * k) < positive < negative * 10 ** (2 * k + 2),
        "check failed: the ratio is outside the decade found by bisection",
    )
    print(f"Both methods agree on all {len(window)} ratios. Unique minimum at n={n}.")
    print(f"10^(2*{k}) < n!/(4*primorial(n)^{power}) < 10^(2*{k + 1}).")


if __name__ == "__main__":
    verify_window(power=3, length=30, expected_decade=163_347)
    verify_window(power=4, length=210, expected_decade=141_698)
