"""Exact rational certificates for the explicit odd-exponent exclusion."""

from fractions import Fraction
from math import isqrt

SMALL_PRIMES = (5, 7, 11, 13)
CUTOFF = 1024


def sieve(limit: int) -> list[int]:
    """Independent Eratosthenes prime list."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def trial_primes(limit: int) -> list[int]:
    """Enumerate primes by trial division rather than a sieve."""
    return [
        p
        for p in range(2, limit + 1)
        if all(p % d != 0 for d in range(2, isqrt(p) + 1))
    ]


def series_bounds(z: Fraction, terms: int = 12) -> tuple[Fraction, Fraction]:
    """Bound log((1+z)/(1-z)) via a positive geometric-tail estimate."""
    if not 0 <= z < 1:
        raise ValueError("requires 0 <= z < 1")
    low = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Fraction())
    high = low + 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return low, high


def log_bounds(p: int) -> tuple[Fraction, Fraction]:
    """Rational bounds on log p by range reduction to [1,2)."""
    if p < 1:
        raise ValueError("requires a positive integer")
    k = p.bit_length() - 1
    power = 2**k
    l2, h2 = series_bounds(Fraction(1, 3))
    low, high = series_bounds(Fraction(p - power, p + power))
    return k * l2 + low, k * h2 + high


def small_prime_sums() -> list[tuple[int, int, Fraction, Fraction]]:
    """Bound the same sum by binary length and by independent rational series."""
    primes_a = sieve(CUTOFF)
    primes_b = trial_primes(CUTOFF)
    if primes_a != primes_b:
        raise RuntimeError("prime enumerations disagree")
    l2, h2 = series_bounds(Fraction(1, 3))
    if not Fraction(2, 3) < l2 or not 19 * l2 > 13 or not h2 < Fraction(7, 10):
        raise RuntimeError("log 2 certificate failed")
    result = []
    for q in SMALL_PRIMES:
        selected_a = [p for p in primes_a if p == q or (p - 1) % q == 0]
        # Enumerate the progression itself plus q for the second method.
        selected_b = sorted(
            {q, *(p for p in range(q + 1, CUTOFF + 1, q) if p in primes_b)}
        )
        if selected_a != selected_b:
            raise RuntimeError("progression enumerations disagree")
        a = sum(
            (Fraction(7 * p.bit_length(), 10 * (p - 1)) for p in selected_a), Fraction()
        )
        b = sum((log_bounds(p)[1] / (p - 1) for p in selected_b), Fraction())
        if not (a < Fraction(9, 5) and b < Fraction(9, 5)):
            raise RuntimeError(f"small-prime bound fails at q={q}")
        result.append((q, len(selected_a), a, b))
    return result


def margins() -> tuple[Fraction, Fraction]:
    """Check every numerical constant used in the written tail estimates."""
    k = Fraction(1024, 1023)
    if not k * Fraction(201, 800) <= Fraction(13, 50):
        raise RuntimeError("small-prime tail slope")
    if not k * 2 * Fraction(259, 125) / 32 <= Fraction(7, 50):
        raise RuntimeError("small-prime tail intercept")
    if not Fraction(4 * 17 * 17, 17 * 17 - 1) <= Fraction(41, 10):
        raise RuntimeError("large-prime tail slope")
    small = (
        Fraction(2, 5) * (13 - 2)
        - Fraction(1, 100)
        - (Fraction(13, 50) * 13 + Fraction(16, 25))
    )
    large = (
        Fraction(17 - 2, 2) * (13 - 2)
        - Fraction(3, 2)
        - (2 * 17 + Fraction(41, 10) * (13 - 3))
    )
    if not (small > 0 and large > 0):
        raise RuntimeError("nonpositive exclusion margin")
    # The small-q margin is affine in ell-13, with slope 7/50.
    # The large-q margin expands as 6 + 7a/2 + 17b/5 + ab/2,
    # where a=q-17, b=ell-13. Check the identity on rational samples.
    for a in range(20):
        for b in (Fraction(0), Fraction(1, 3), Fraction(1), Fraction(7, 2)):
            q, ell = 17 + a, 13 + b
            direct = (
                Fraction(q - 2, 2) * (ell - 2)
                - Fraction(3, 2)
                - (2 * q + Fraction(41, 10) * (ell - 3))
            )
            expanded = 6 + Fraction(7, 2) * a + Fraction(17, 5) * b + Fraction(a, 2) * b
            if direct != expanded:
                raise RuntimeError("large-prime margin expansion")
    return small, large


def check_partial_summation() -> int:
    """Exact direct versus discrete partial summation for finite test weights."""
    checks = 0
    for seed in range(12):
        weights = [
            Fraction((i * i + 17 * seed * i + seed) % 31, i + 1) for i in range(41)
        ]
        theta = []
        total = Fraction()
        for w in weights:
            total += w
            theta.append(total)
        for m in (1, 2, 7, 13):
            for n in range(m, len(weights)):
                direct = sum((weights[p] / p for p in range(m + 1, n + 1)), Fraction())
                indirect = (
                    theta[n] / n
                    - theta[m] / m
                    + sum((theta[k] / (k * (k + 1)) for k in range(m, n)), Fraction())
                )
                if direct != indirect:
                    raise RuntimeError("discrete partial summation identity")
                checks += 1
    return checks


def main() -> None:
    """Report exact certificates (display decimals are not used in checks)."""
    print("q primes binary-upper series-upper (display only)")
    for q, count, a, b in small_prime_sums():
        print(q, count, f"{float(a):.9f}", f"{float(b):.9f}")
    small, large = margins()
    print("minimum small-q margin", small)
    print("minimum scaled large-q margin", large)
    print("partial-summation identity checks", check_partial_summation())
    print("PASS")


if __name__ == "__main__":
    main()
