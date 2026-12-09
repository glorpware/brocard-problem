"""Check polynomial Jacobi probes by reciprocity and independent prime arithmetic.

Standard library only. Claim B3.14 is the run without arguments:

    python3 scripts/modular/quadratic_probe_check.py
"""

# --- Imports --- #
from math import factorial, isqrt
from typing import NamedTuple

# --- Configuration --- #
# The range and shifts of claim B3.14, and the width of the Wilson window.
LOW = 41
HIGH = 2000
SHIFTS = (1, 2, 3, 5, 16, 81)
WINDOW = 8


# --- Types --- #


################################################################
class ProbeCounts(NamedTuple):
    """Counts over a range of indices.

    per_shift maps a shift c to [indices with a prime factor of n²+c above n, zero
    symbols, negative symbols]. quadratic counts the indices with some negative probe,
    window those with a witness prime in (n, n+8], additional those in the first set
    but not the second.
    """

    per_shift: dict[int, list[int]]
    quadratic: int
    window: int
    additional: int
    zero_witnesses: list[tuple[int, int, int]]


# --- Arithmetic --- #


################################################################
def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


################################################################
def odd_part(value: int) -> int:
    """Remove all factors of 2 from a positive integer."""
    return value // (value & -value)


################################################################
def jacobi(value: int, denominator: int) -> int:
    """Binary Jacobi symbol for a positive odd denominator."""
    value %= denominator
    sign = 1
    while value:
        while value % 2 == 0:
            value //= 2
            if denominator % 8 in (3, 5):
                sign = -sign
        if value % 4 == denominator % 4 == 3:
            sign = -sign
        value, denominator = denominator % value, value
    return sign if denominator == 1 else 0


################################################################
def primes_through(limit: int) -> list[int]:
    """Primes by an elementary Eratosthenes sieve."""
    sieve = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            for k in range(p * p, limit + 1, p):
                sieve[k] = False
    return [p for p in range(2, limit + 1) if sieve[p]]


################################################################
def rough_part(value: int, index: int, primes: list[int]) -> int:
    """Remove factors through the index by exact trial division."""
    for prime in primes:
        if prime > index or prime * prime > value:
            break
        while value % prime == 0:
            value //= prime
    return value if value > index else 1


################################################################
def prime_witness(index: int, prime: int) -> int:
    """Independently multiply the factorial mod prime and apply Euler's criterion."""
    residue = 1
    for k in range(2, index + 1):
        residue = residue * k % prime
    character = pow(residue + 1, (prime - 1) // 2, prime)
    return -1 if character == prime - 1 else character


# --- Probes --- #


################################################################
def probe_counts(low: int, high: int) -> ProbeCounts:
    """Evaluate the six probes and the width-eight Wilson window on low..high.

    Each probe symbol is computed twice: as a Jacobi symbol of the exact n!+1 over the
    odd part of n²+c, and from the one prime factor of n²+c above n by a direct
    factorial product and Euler's criterion. A disagreement raises ValueError.
    """
    # n² + c < (n+1)² for every shift needs max(SHIFTS) <= 2n.
    if 2 * low < max(SHIFTS) or high < low:
        raise ValueError(f"need {(max(SHIFTS) + 1) // 2} <= low <= high")
    primes = primes_through(high + WINDOW)
    window_primes = set(primes)
    results = {c: [0, 0, 0] for c in SHIFTS}
    zero_witnesses: list[tuple[int, int, int]] = []
    combined, window, extra = 0, 0, 0
    f = factorial(low - 1)
    for n in range(low, high + 1):
        f *= n
        hit = False
        for c in SHIFTS:
            modulus = n * n + c
            require(modulus < (n + 1) ** 2, "check failed: modulus < (n + 1) ** 2")
            rough = rough_part(modulus, n, primes)
            expected = 1 if rough == 1 else prime_witness(n, rough)
            observed = jacobi(f + 1, odd_part(modulus))
            if observed != expected:
                raise ValueError(
                    f"the two methods differ at n={n}, c={c}: prime {rough} gives "
                    f"{expected}, the Jacobi symbol gives {observed}"
                )
            # The polynomial F**2 + n**2 + c - 1 specializes to n**2 + c at F = -1.
            require(
                jacobi(f + 1, odd_part(f * f + modulus - 1)) == expected,
                "check failed: the polynomial representative gives another symbol",
            )
            if rough > 1:
                results[c][0] += 1
            if expected == 0:
                results[c][1] += 1
                prime_square = rough * rough
                product = 1
                for k in range(2, n + 1):
                    product = product * k % prime_square
                require(
                    (product + 1) % prime_square == (f + 1) % prime_square != 0,
                    "check failed: a zero symbol is not a simple prime factor",
                )
                zero_witnesses.append((n, c, rough))
            if expected == -1:
                results[c][2] += 1
                hit = True
        nearby = False
        for p in range(n + 1, n + WINDOW + 1):
            if p in window_primes and prime_witness(n, p) == -1:
                nearby = True
                break
        window += nearby
        combined += hit
        extra += hit and not nearby
    return ProbeCounts(results, combined, window, extra, zero_witnesses)


# --- Entry point --- #


################################################################
def main() -> None:
    """Verify all six probes and their eight-offset window comparison (claim B3.14)."""
    counts = probe_counts(LOW, HIGH)
    for c in SHIFTS:
        print(c, *counts.per_shift[c])
    print(
        f"quadratic union {counts.quadratic}, window {counts.window}, "
        f"additional {counts.additional}"
    )
    print(f"simple-prime zeros {counts.zero_witnesses}")


if __name__ == "__main__":
    main()
