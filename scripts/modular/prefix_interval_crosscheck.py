"""Exclude the whole prefix-certificate interval using independent Euler witnesses."""

from math import isqrt


def is_prime(n: int) -> bool:
    """Trial division sufficient for the small witness primes."""
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def main() -> None:
    """Reduce factorials modulo primes above the entire interval."""
    first, last = 100001, 110000
    unseen = set(range(first, last + 1))
    used: list[int] = []
    p = last
    while unseen:
        p += 1
        if not is_prime(p):
            continue
        value = 1
        new: list[int] = []
        for n in range(1, last + 1):
            value = (value * n) % p
            if n in unseen and pow(value + 1, (p - 1) // 2, p) == p - 1:
                new.append(n)
        if new:
            used.append(p)
            unseen.difference_update(new)
    print(f"No squares across [{first}, {last}]; {len(used)} primes: {used}")


if __name__ == "__main__":
    main()
