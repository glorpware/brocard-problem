"""Check polynomial Jacobi probes by reciprocity and independent prime arithmetic."""

from math import factorial, isqrt


def odd_part(value: int) -> int:
    """Remove all factors of 2 from a positive integer."""
    return value // (value & -value)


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


def primes_through(limit: int) -> list[int]:
    """Primes by an elementary Eratosthenes sieve."""
    sieve = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            for k in range(p * p, limit + 1, p):
                sieve[k] = False
    return [p for p in range(2, limit + 1) if sieve[p]]


def rough_part(value: int, index: int, primes: list[int]) -> int:
    """Remove factors through the index by exact trial division."""
    for prime in primes:
        if prime > index or prime * prime > value:
            break
        while value % prime == 0:
            value //= prime
    return value if value > index else 1


def prime_witness(index: int, prime: int) -> int:
    """Independently multiply the factorial mod prime and apply Euler's criterion."""
    residue = 1
    for k in range(2, index + 1):
        residue = residue * k % prime
    character = pow(residue + 1, (prime - 1) // 2, prime)
    return -1 if character == prime - 1 else character


def main() -> None:
    """Verify all six probes and their eight-offset window comparison."""
    low, high = 41, 2000
    shifts = (1, 2, 3, 5, 16, 81)
    primes = primes_through(high + 8)
    window_primes = set(primes)
    results = {c: [0, 0, 0] for c in shifts}
    zero_witnesses: list[tuple[int, int, int]] = []
    combined, window, extra = 0, 0, 0
    f = factorial(low - 1)
    for n in range(low, high + 1):
        f *= n
        hit = False
        for c in shifts:
            modulus = n * n + c
            assert modulus < (n + 1) ** 2
            rough = rough_part(modulus, n, primes)
            expected = 1 if rough == 1 else prime_witness(n, rough)
            observed = jacobi(f + 1, odd_part(modulus))
            assert observed == expected, (n, c, rough, expected, observed)
            # The polynomial F**2 + n**2 + c - 1 specializes to n**2 + c at F = -1.
            assert jacobi(f + 1, odd_part(f * f + modulus - 1)) == expected
            if rough > 1:
                results[c][0] += 1
            if expected == 0:
                results[c][1] += 1
                prime_square = rough * rough
                product = 1
                for k in range(2, n + 1):
                    product = product * k % prime_square
                assert (product + 1) % prime_square == (f + 1) % prime_square != 0
                zero_witnesses.append((n, c, rough))
            if expected == -1:
                results[c][2] += 1
                hit = True
        nearby = any(
            prime_witness(n, p) == -1 for p in range(n + 1, n + 9) if p in window_primes
        )
        window += nearby
        combined += hit
        extra += hit and not nearby
    for c in shifts:
        print(c, *results[c])
    print(f"quadratic union {combined}, window {window}, additional {extra}")
    print(f"simple-prime zeros {zero_witnesses}")


if __name__ == "__main__":
    main()
