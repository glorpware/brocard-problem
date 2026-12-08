"""Compare increasing prime cutoffs for roots of a(a+1) modulo parts of n!/4."""

import argparse
from collections import Counter
from math import factorial, isqrt, prod


def primes_through(limit: int) -> list[int]:
    """Return the primes at most limit by Eratosthenes."""
    flags = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for multiple in range(p * p, limit + 1, p):
                flags[multiple] = False
    return [p for p in range(2, limit + 1) if flags[p]]


def factorial_blocks(n: int, primes: list[int]) -> list[tuple[int, int]]:
    """Compute the nontrivial prime-power blocks of n!/4 by Legendre."""
    blocks = []
    for p in primes:
        if p > n:
            break
        exponent = -2 if p == 2 else 0
        quotient = n
        while quotient:
            quotient //= p
            exponent += quotient
        if exponent:
            blocks.append((p, p**exponent))
    return blocks


def least_lift(blocks: list[int]) -> int:
    """Lift residues 0 and -1 recursively along the pairwise coprime blocks."""
    roots = [0]
    modulus = 1
    for block in blocks:
        inverse = pow(modulus, -1, block)
        roots = [
            root + modulus * (((target - root) * inverse) % block)
            for root in roots
            for target in [0, -1]
        ]
        modulus *= block
    return min(root for root in roots if root > 0)


def least_split(blocks: list[int]) -> int:
    """Solve a=0 mod d, a=-1 mod M/d for every unitary divisor d."""
    modulus = prod(blocks)
    divisors = [1]
    for block in blocks:
        divisors += [d * block for d in divisors]
    return min(
        d * (-pow(d, -1, modulus // d) % (modulus // d))
        for d in divisors
        if d < modulus
    )


def cutoffs(n: int, primes: list[int]) -> tuple[int, int, int | None]:
    """Return the first height, chain-height, and exact exclusion cutoffs."""
    total = factorial(n) // 4
    height = (isqrt(4 * total + 1) - 1) // 2
    first_size = 0
    first_chain = 0
    blocks: list[int] = []
    modulus = 1
    for p, block in factorial_blocks(n, primes):
        blocks.append(block)
        modulus *= block
        if modulus - 1 <= height:
            continue
        if not first_size:
            first_size = p
        chain_bound = modulus // len(blocks)
        if chain_bound <= height:
            continue
        if not first_chain:
            first_chain = p
        least = least_lift(blocks)
        assert least * (least + 1) % modulus == 0
        assert least <= chain_bound
        if least > height:
            assert height * (height + 1) < total
            return first_size, first_chain, p
    assert height * (height + 1) == total
    return first_size, first_chain, None


def direct_cutoffs(n: int, primes: list[int]) -> tuple[int, int, int | None]:
    """Factor by division and check unitary splits, without the chain shortcut."""
    target = factorial(n) // 4
    remaining = target
    modulus = 1
    first_size = 0
    first_chain = 0
    blocks: list[int] = []
    for p in primes:
        if p > n:
            break
        power = 1
        while remaining % p == 0:
            remaining //= p
            power *= p
        if power == 1:
            continue
        modulus *= power
        blocks.append(power)
        if modulus * (modulus - 1) <= target:
            continue
        if not first_size:
            first_size = p
        chain = modulus // len(blocks)
        if not first_chain and chain * (chain + 1) > target:
            first_chain = p
        least = least_split(blocks)
        if least * (least + 1) > target:
            return first_size, first_chain, p
    return first_size, first_chain, None


def main() -> None:
    """Print the distribution of first excluding prime cutoffs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--cross-check", action="store_true")
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("--limit must be at least 4")
    primes = primes_through(args.limit)
    rank = {p: i for i, p in enumerate(primes)}
    size_lag: Counter[int] = Counter()
    chain_lag: Counter[int] = Counter()
    hits = []
    for n in range(4, args.limit + 1):
        first, chain, actual = cutoffs(n, primes)
        if args.cross_check:
            assert (first, chain, actual) == direct_cutoffs(n, primes)
        if args.rows:
            print(n, first, chain, actual)
        if actual is None:
            hits.append(n)
        else:
            size_lag[rank[actual] - rank[first]] += 1
            chain_lag[rank[actual] - rank[chain]] += 1
    print("n = 4 through", args.limit)
    print("indices without an excluding prefix:", hits)
    print("extra primes after the size threshold:", dict(sorted(size_lag.items())))
    print("extra primes after the chain threshold:", dict(sorted(chain_lag.items())))


if __name__ == "__main__":
    main()
