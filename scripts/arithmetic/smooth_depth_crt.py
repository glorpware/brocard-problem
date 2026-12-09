"""Certify a bounded-height exclusion for smooth neighbours with 2,3 depths."""

import argparse
from math import gcd, isqrt, prod


def require(condition: bool, message: str) -> None:
    """Stop with an error when a verification fails, also under python -O."""
    if not condition:
        raise ValueError(message)


def primes_up_to(n: int) -> list[int]:
    """Generate primes for the smoothness certificates."""
    flags = bytearray(b"\x01") * (n + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p :: p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if flags[p]]


def product_tree(values: list[int]) -> int:
    """Multiply a long prime list in a balanced tree."""
    if len(values) <= 64:
        return prod(values)
    middle = len(values) // 2
    return product_tree(values[:middle]) * product_tree(values[middle:])


def peel(value: int, radical: int) -> bool:
    """Remove smooth factors using gcd and repeated squaring of their support."""
    g = gcd(value, radical)
    while g > 1:
        value //= g
        g = gcd(value, g * g)
    return value == 1


def power_test(value: int, radical: int) -> bool:
    """Test divisibility into a high power of the allowable prime support."""
    if value == 1:
        return True
    support = gcd(radical, value)
    return support > 1 and pow(support, value.bit_length(), value) == 0


def scan(n: int, blocks: int, primorial: int) -> int:
    """Check every compatible positive lower member below blocks * 2^A * 3^B."""
    a = n - n.bit_count() - 2
    temp = n
    b = 0
    while temp:
        temp //= 3
        b += temp
    u, v = 1 << a, 3**b
    q = u * v
    r = u * (-pow(u, -1, v) % v)
    residues = (0, q - 1, r, q - 1 - r)
    # Independent CRT in the other direction, and a residue-pair coverage check.
    other = v * (-pow(v, -1, u) % u)
    require(
        set(residues) == {0, q - 1, other, q - 1 - other},
        "check failed: the two CRT constructions give different classes",
    )
    require(
        {(j % u, j % v) for j in residues}
        == {
            (0, 0),
            (0, v - 1),
            (u - 1, 0),
            (u - 1, v - 1),
        },
        "check failed: the four classes do not cover the four residue pairs",
    )
    for residue in residues:
        left = (u if residue % u == 0 else 1) * (v if residue % v == 0 else 1)
        right = q // left
        for k in range(blocks):
            lower = k * q + residue
            if lower == 0:
                continue
            x, y = lower // left, (lower + 1) // right
            require(x * left == lower, "check failed: x * left == lower")
            require(y * right == lower + 1, "check failed: y * right == lower + 1")
            if peel(x, primorial) and peel(y, primorial):
                raise ValueError(f"smooth pair in first calculation at n={n}, k={k}")
            if power_test(y, primorial) and power_test(x, primorial):
                raise ValueError(f"smooth pair in second calculation at n={n}, k={k}")
    return 4 * blocks - 1


def main() -> None:
    """Verify the 900 separate boxes or the large common box at the local frontier."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--large", action="store_true", help="also check the box for 110001..120000"
    )
    args = parser.parse_args()
    primes = primes_up_to(10000)
    radical = 1
    i = 0
    count = 0
    for n in range(101, 1001):
        while i < len(primes) and primes[i] <= 10 * n:
            radical *= primes[i]
            i += 1
        count += scan(n, 128, radical)
    print(f"101..1000: {count} residue candidates all have an outside prime >10n")
    if args.large:
        count = scan(110001, 8, product_tree(primes_up_to(1200000)))
        print(f"110001..120000: {count} common-base candidates have a prime >1200000")


if __name__ == "__main__":
    main()
