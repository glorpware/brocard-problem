"""B8: compare the kernel-independent signed modulus F0 with V exactly.

Run: python scripts/modular/modulus_dominance.py --through 10000
Two methods agree on integer products, not just a floating-point ratio.
"""

import argparse
from math import isqrt, prod


def sieve(limit: int) -> list[int]:
    """Return the primes through the inclusive limit."""
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p :: p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def direct(n: int, primes: list[int]) -> tuple[int, int]:
    """Rebuild F0 and V by Legendre's formula at each n."""
    lower, residual = [], []
    for p in primes:
        if p > n:
            break
        k, e = n, 0
        while k:
            k //= p
            e += k
        if p == 2:
            e -= 2
        if p % 4 == 3 and e % 2:
            lower.append(p**e)
        if e % 4 == 0:
            residual.append(p ** (e // 2))
    return prod(lower), prod(residual)


def factors(n: int) -> list[tuple[int, int]]:
    """Trial division, independent of the sieve and Legendre's formula."""
    result = []
    d = 2
    while d * d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d, e))
        d += 1
    if n > 1:
        result.append((n, 1))
    return result


def block(p: int, e: int) -> tuple[int, int]:
    """The contribution of one prime to F0 and V."""
    return (p**e if p % 4 == 3 and e % 2 else 1, p ** (e // 2) if e % 4 == 0 else 1)


def scan(through: int) -> None:
    """Compare exact product pairs and count failures of modulus dominance."""
    primes = sieve(through)
    # Start at 4: N=6=2*3. Thereafter N multiplies by n at each step.
    exponents = {2: 1, 3: 1}
    F, V = 3, 1
    failures, strong_failures, equalities = [], [], []
    for n in range(4, through + 1):
        if n > 4:
            for p, increment in factors(n):
                e = exponents.get(p, 0)
                old_f, old_v = block(p, e)
                new_f, new_v = block(p, e + increment)
                assert F % old_f == 0
                assert V % old_v == 0
                F = F // old_f * new_f
                V = V // old_v * new_v
                exponents[p] = e + increment
        # Compare full integer products, including boundary e_2=v_2(n!)-2.
        assert direct(n, primes) == (F, V), n
        if F < V:
            failures.append(n)
        if F == V:
            equalities.append(n)
        if F * F < V * V * V:
            strong_failures.append(n)
    print("range:", 4, through, "inclusive; exact products agree per index")
    print("F0<V:", len(failures), "last:", max(failures, default=None))
    print("F0=V:", equalities)
    print(
        "F0^2<V^3:", len(strong_failures), "last:", max(strong_failures, default=None)
    )
    print("tail F0>=V verified from:", max(failures, default=3) + 1)
    print("tail F0^2>=V^3 verified from:", max(strong_failures, default=3) + 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=10000)
    args = parser.parse_args()
    if args.through < 4:
        parser.error("--through must be >=4")
    scan(args.through)
