"""Exact local unit filter for cubic normalized factorial neighbors."""

import argparse
from math import factorial, isqrt


def primes(n: int) -> list[int]:
    """List primes by Eratosthenes."""
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def valuation(n: int, p: int) -> int:
    """Legendre exponent of p in n!/4 for n >= 4."""
    e = 0
    while n:
        n //= p
        e += n
    return e - (2 if p == 2 else 0)


def digit_unit(n: int, p: int) -> int:
    """p-free part of n!/4 modulo p (modulo 9 at p=3)."""
    modulus = 9 if p == 3 else p
    prefix = [1]
    for i in range(1, modulus):
        prefix.append(prefix[-1] * (i if i % p else 1) % modulus)
    unit = 1
    while n:
        blocks, r = divmod(n, modulus)
        unit = unit * pow(prefix[-1], blocks, modulus) * prefix[r] % modulus
        n //= p
    if p != 2:
        unit = unit * pow(4, -1, modulus) % modulus
    return unit


def digit_capacity(n: int) -> tuple[int, int, list[int]]:
    """Return original and refined cube capacities, and eligible primes."""
    raw = result = 1
    eligible: list[int] = []
    for p in primes(n):
        e = valuation(n, p)
        if not e or e % 3:
            continue
        block = p**e
        raw *= block
        unit = digit_unit(n, p)
        if p == 3 and unit not in (1, 8):
            continue
        if p % 3 == 1 and pow(unit, (p - 1) // 3, p) != 1:
            continue
        result *= block
        eligible.append(p)
    return raw, result, eligible


def strip(value: int, p: int) -> tuple[int, int]:
    """Return the valuation and exact prime-free part of a positive integer."""
    if value < 1:
        raise ValueError("value must be positive")
    e = 0
    while value % p == 0:
        value //= p
        e += 1
    return e, value


def direct_capacity(n: int) -> tuple[int, int, list[int]]:
    """Independent trial division, exact factorial and cube-residue enumeration."""
    target = factorial(n) // 4
    raw = result = 1
    eligible: list[int] = []
    for p in range(2, n + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        e, unit = strip(target, p)
        if not e or e % 3:
            continue
        block = p**e
        raw *= block
        m = 9 if p == 3 else p
        if any(z**3 % m == unit % m for z in range(m)):
            result *= block
            eligible.append(p)
    return raw, result, eligible


def scan(limit: int) -> tuple[list[int], list[int]]:
    """Compare independent exact capacities, returning both survivor lists."""
    old: list[int] = []
    new: list[int] = []
    for n in range(4, limit + 1):
        first = digit_capacity(n)
        if first != direct_capacity(n):
            raise RuntimeError(f"capacity mismatch at {n}")
        raw, refined, _ = first
        target = factorial(n) // 4
        if 2 * raw**2 >= target:
            old.append(n)
        if 2 * refined**2 >= target:
            new.append(n)
    return old, new


def main() -> None:
    """Compare the original and refined cubic capacity filters."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=500)
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("limit must be at least 4")
    old, new = scan(args.limit)
    print("range", 4, args.limit)
    print("original capacity survivors", len(old))
    print("refined capacity survivors", len(new), new)
    print("additional rejections", len(set(old) - set(new)))


if __name__ == "__main__":
    main()
