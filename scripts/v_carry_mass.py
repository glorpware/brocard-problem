"""V1.6. Independently certify W(n)^2 > 4 n! with integer log enclosures."""

import argparse
from collections.abc import Iterator
from itertools import accumulate
from math import factorial, gcd, isqrt


def direct(n: int) -> bool:
    """Saturate the prime support of the binomial coefficient inside n!."""
    f = factorial(n)
    b = f // factorial(n // 2) ** 2
    w = gcd(f, pow(b, n, f))
    return w * w > 4 * f


def stream(limit: int) -> Iterator[bool]:
    """Factor successive integers and maintain the factorial and quotient valuations."""
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for j in range(p * p, limit + 1, p):
                if spf[j] == j:
                    spf[j] = p
    e = [0] * (limit + 1)
    c = [0] * (limit + 1)
    score = 0
    for n in range(1, limit + 1):
        j = n
        while j > 1:
            p = spf[j]
            v = 0
            while j % p == 0:
                v += 1
                j //= p
            lo = (p**16).bit_length() - 1
            score -= e[p] * (lo if c[p] else -lo - 1)
            e[p] += v
            # B(n)/B(n-1) equals n for odd n and 4/n otherwise.
            c[p] += v if n % 2 else (2 if p == 2 else 0) - v
            score += e[p] * (lo if c[p] else -lo - 1)
        yield score > 32 or direct(n)


def bands(limit: int) -> Iterator[bool]:
    """Sweep multiples prime by prime, evaluating Legendre's odd quotient count."""
    seen = bytearray(limit + 1)
    changes = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if seen[p]:
            continue
        old = 0
        # Use different precision and exact upper rounding, including p = 2.
        power = p**9
        lower, upper = power.bit_length() - 1, (power - 1).bit_length()
        for j in range(p, limit + 1, p):
            seen[j] = 1
            e = 0
            odd = False
            q = j // p
            while q:
                e += q
                odd |= bool(q & 1)
                q //= p
            new = e * (lower if odd else -upper)
            changes[j] += new - old
            old = new
    for n, value in enumerate(accumulate(changes)):
        if n:
            yield value > 18 or exact_product(n)


def exact_product(n: int) -> bool:
    """Resolve uncertain log comparisons by direct prime powers from Legendre."""
    w = 1
    for p in range(2, n + 1):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        e = c = 0
        power = p
        while power <= n:
            e += n // power
            c += (n // power) % 2
            power *= p
        if c:
            w *= p**e
    return w**2 > 4 * factorial(n)


def failures(limit: int) -> list[int]:
    """Compare both methods for each n, and return every failed strict inequality."""
    bad = []
    for n, (left, right) in enumerate(zip(stream(limit), bands(limit), strict=True), 1):
        if left != right:
            raise ArithmeticError(f"disagreement at n={n}")
        if not left:
            bad.append(n)
    return bad


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    print(f"1..{args.limit}: W^2 <= 4*n! at {failures(args.limit)}")
