"""Compare the two cubic Wilson tests at the indices p-2 and p-3."""

from collections import Counter
from math import isqrt


def primes_through(limit: int) -> list[int]:
    """Return odd primes above 3 through the inclusive limit."""
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            for k in range(p * p, limit + 1, p):
                sieve[k] = 0
    return [p for p in range(5, limit + 1, 2) if sieve[p]]


def pair_power(x: int, y: int, exponent: int, p: int) -> tuple[int, int]:
    """Exponentiate x+y*s in F_p[s]/(s^2-2)."""
    a, b = 1, 0
    while exponent:
        if exponent % 2:
            a, b = (a * x + 2 * b * y) % p, (a * y + b * x) % p
        x, y = (x * x + 2 * y * y) % p, (2 * x * y) % p
        exponent //= 2
    return a, b


def has_one_component(a: int, b: int, p: int) -> bool:
    """In the split quadratic algebra, test if a conjugate equals one."""
    return ((a - 1) ** 2 - 2 * b**2) % p == 0


def soluble_pair(p: int) -> tuple[bool, bool]:
    """Test local solubility, in order of offsets 2 and 3."""
    if pow(2, (p - 1) // 2, p) != 1:
        return False, False
    if p % 3 == 2:
        return True, True
    inv2 = (p + 1) // 2
    exponent = (p - 1) // 3
    a, b = pair_power(inv2, inv2, exponent, p)
    c, d = pair_power(inv2, inv2 * inv2 % p, exponent, p)
    offset_three = has_one_component(c, d, p)
    # The second offset passes iff the two first-offset characters agree.
    assert offset_three == (b == 0)
    return has_one_component(a, b, p), offset_three


def trim(poly: list[int]) -> None:
    """Drop trailing zero coefficients in ascending-degree representation."""
    while poly and poly[-1] == 0:
        poly.pop()


def sextic_has_root(p: int, value: int) -> bool:
    """Test for an F_p root of 4X^6-4X^3-value by polynomial gcd."""
    constant = (value * pow(4, -1, p)) % p
    sextic = [(-constant) % p, 0, 0, p - 1, 0, 0, 1]

    # Reduce X^p modulo the monic sextic. For Y = X^3 the relation is
    # Y^2 = Y + constant. Write X^p = X^r Y^q and compute Y^q = a + bY.
    q, r = divmod(p, 3)
    a, b = 1, 0
    for bit in bin(q)[2:]:
        a, b = (a * a + constant * b * b) % p, (2 * a * b + b * b) % p
        if bit == "1":
            a, b = (constant * b) % p, (a + b) % p
    divisor = [0] * (r + 4)
    divisor[r], divisor[r + 3] = a, b
    divisor[1] = (divisor[1] - 1) % p
    trim(divisor)

    # X^p-X is the product of the distinct linear factors over F_p.
    # The sextic has a root exactly when its gcd with this residue has
    # positive degree. Use ordinary polynomial long division over F_p.
    dividend = sextic
    while divisor:
        if len(divisor) == 1:
            return False
        inverse = pow(divisor[-1], -1, p)
        while len(dividend) >= len(divisor):
            shift = len(dividend) - len(divisor)
            scale = (dividend[-1] * inverse) % p
            for i, coefficient in enumerate(divisor):
                dividend[shift + i] = (dividend[shift + i] - scale * coefficient) % p
            trim(dividend)
        dividend, divisor = divisor, dividend
    return len(dividend) > 1


def direct_pair(p: int) -> tuple[bool, bool]:
    """Use actual factorial residues and enumerate every signed base modulo p."""
    factorial = 1
    for k in range(2, p - 2):
        factorial = factorial * k % p
    offset_three = factorial
    offset_two = factorial * (p - 2) % p
    values = set()
    for t in range(p):
        cube = t**3 % p
        values.add(4 * cube * (cube - 1) % p)
    return offset_two in values, offset_three in values


if __name__ == "__main__":
    counts: Counter[tuple[bool, bool]] = Counter()
    compared = 0
    for prime in primes_through(1_000_000):
        pair = soluble_pair(prime)
        gcd_pair = sextic_has_root(prime, 1), sextic_has_root(prime, (prime - 1) // 2)
        assert pair == gcd_pair, (prime, pair, gcd_pair)
        if prime <= 5000:
            assert pair == direct_pair(prime), (prime, pair)
            compared += 1
        counts[pair] += 1
    print(f"Polynomial gcd and character tests agree at {sum(counts.values())} primes.")
    print(f"Direct factorial and residue enumerations agree at {compared} primes.")
    for pair in ((False, False), (False, True), (True, False), (True, True)):
        print(f"soluble at p-2, p-3: {pair}, count: {counts[pair]}")
    print(f"Total primes with 3 < p <= 1000000: {sum(counts.values())}")
