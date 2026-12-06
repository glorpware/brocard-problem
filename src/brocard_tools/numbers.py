"""Exact integer helpers shared by the experiment scripts."""

# --- Imports --- #
import math

# --- Primes --- #


################################################################
def primes_up_to(limit: int) -> list[int]:
    """Return the primes not above `limit`, by the sieve of Eratosthenes."""
    if limit < 2:
        return []
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            is_prime[p * p :: p] = bytes(len(range(p * p, limit + 1, p)))
    return [p for p in range(2, limit + 1) if is_prime[p]]


################################################################
def factorial_valuation(n: int, p: int) -> int:
    """Return the exponent of the prime `p` in n! (Legendre's formula)."""
    exponent = 0
    while n:
        n //= p
        exponent += n
    return exponent
