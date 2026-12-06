"""Necessary largest-prime bounds for the odd-exponent kernels in a doubled solution."""
import argparse
import csv
from math import isqrt, prod
from pathlib import Path


def primes_through(limit):
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if is_prime[p]:
            is_prime[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p, flag in enumerate(is_prime) if flag]


def valuation(n, p):
    count = 0
    while n:
        n //= p
        count += n
    return count


def threshold(blocks, budget, scale=1):
    """Largest cutoff prime where keeping all blocks from it upwards exceeds budget."""
    mass = scale
    for p, block in reversed(blocks):
        mass *= block
        if mass > budget:
            return p
    return 1


def bound_row(n, fact, primes):
    N = fact // 4
    floor_fourth_root = isqrt(isqrt(N))
    # A solution has (t-1)^4 < N = t^4-t^2 < t^4.
    t = floor_fourth_root + 1
    odd_blocks = []
    two_mod_four = []
    even_blocks = []
    for p in primes:
        if p > n:
            break
        e = valuation(n, p) - (2 if p == 2 else 0)
        block = p**e
        if e % 2 == 0:
            even_blocks.append(block)
            if p > 2 and e % 4 == 2:
                two_mod_four.append((p, block))
        elif p > 2:
            odd_blocks.append((p, block))
    E = prod(even_blocks)
    both_neighbors = threshold(odd_blocks, t + 1)
    middle = threshold(two_mod_four, E, t*t) if E >= t*t else 0
    return (n, int(E < t*t), both_neighbors, middle, int(t**4-t*t == N))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('limit', type=int)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    primes = primes_through(args.limit)
    fact = 1
    with args.output.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['n', 'even_mass_excludes', 'neighbor_prime_floor',
                         'middle_prime_floor', 'actual_quartic'])
        for n in range(1, args.limit + 1):
            fact *= n
            if n >= 4:
                writer.writerow(bound_row(n, fact, primes))


if __name__ == '__main__':
    main()
