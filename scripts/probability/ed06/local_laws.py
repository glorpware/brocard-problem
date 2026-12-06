"""Reproduce exact probabilities for two arithmetic sampling models. Python 3.10+."""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from math import factorial, isqrt, sqrt
from pathlib import Path


def primes_through(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def crt_roots(primes):
    """All roots of unity of order dividing two for Q = 8 times the odd primorial."""
    modulus = 8
    roots = [1, 3, 5, 7]
    for p in primes:
        if p == 2:
            continue
        inverse = pow(modulus, -1, p)
        roots = [a + modulus * (((sign - a)*inverse) % p)
                 for a in roots for sign in (1, -1)]
        modulus *= p
    assert len(set(roots)) == len(roots) == 2**(len(primes)+1)
    assert all((a*a-1) % modulus == 0 for a in roots)
    return modulus, roots


def progression_row(n):
    f = factorial(n)
    primes = primes_through(n)
    q, roots = crt_roots(primes)
    assert f % q == 0
    width = f // (n*q)
    low, high = f + 1 - q*width, f + 1 + q*width
    first, last = isqrt(low-1) + 1, isqrt(high)
    count = sum((last-a)//q - (first-1-a)//q for a in roots)
    samples = 2*width + 1
    if samples < 10**5:
        assert count == sum(isqrt(y)**2 == y for y in range(low, high+1, q))
    if last - first < 10**5:
        assert count == sum(x*x % q == 1 for x in range(first, last+1))
    h = 2**len(primes)/sqrt(f)
    return [n, q, len(roots), width, count, samples, f'{count/samples:.13g}',
            f'{h:.13g}', f'{(count/samples)/h:.10g}']


def square_kernel(value):
    """Represent a squareclass by the prime factors with odd valuation."""
    support = set()
    divisor = 2
    while divisor*divisor <= value:
        while value % divisor == 0:
            support.symmetric_difference_update({divisor})
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        support.add(value)
    return support


def squareclass_words(constants):
    """Coordinates of each kernel in an independent basis via symmetric difference."""
    pivots = {}
    coords = []
    for value in constants:
        support = square_kernel(value)
        mask = 0
        while support:
            largest = max(support)
            if largest not in pivots:
                bit = 1 << len(pivots)
                pivots[largest] = (support.copy(), bit)
                mask ^= bit
                break
            row, vector = pivots[largest]
            support ^= row
            mask ^= vector
        coords.append(mask)
    return coords, len(pivots)


def wilson_constants(length):
    return [factorial(j-1)*(factorial(j-1) + (-1)**j) for j in range(2, length+1)]


def prime_survivors(length, primes):
    cs = wilson_constants(length)
    coordinates, rank = squareclass_words(cs)
    patterns = set()
    law = Counter()
    for orientation in range(2**rank):
        signs = tuple((orientation & a).bit_count() % 2 == 0 for a in coordinates)
        patterns.add(signs)
        law[1 + sum(signs)] += 1
    observed = Counter()
    for p in primes:
        if p <= length or any(c % p == 0 for c in cs):
            continue
        signs = tuple(pow(c % p, (p-1)//2, p) == 1 for c in cs)
        assert signs in patterns
        survivors = 1 + sum(signs)
        if p <= 251:
            qr = {v*v % p for v in range(p)}
            assert (factorial(p-1)+1) % p == 0
            assert all((((factorial(p-j)+1) % p) in qr) == s
                       for j, s in zip(range(2, length+1), signs))
        observed[survivors] += 1
    total = sum(observed.values())
    for s in range(1, length+1):
        prob = Fraction(law[s], 2**rank)
        yield [length, rank, s, prob.numerator, prob.denominator, observed[s], total]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument('--prime-limit', type=int, default=10**6)
    args = ap.parse_args()
    if args.prime_limit < 17:
        ap.error('prime-limit must be at least 17')
    args.output.mkdir(exist_ok=True, parents=True)
    with (args.output/'progression.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['n','Q','root_classes','L','square_values','sample_count',
                    'exact_ratio_decimal','leading_score','ratio_to_leading'])
        for n in [4,5,6,7,8,9,10,12,15,20,24,30,40,50,60]:
            w.writerow(progression_row(n))
    primes = primes_through(args.prime_limit)
    with (args.output/'prime_survivors.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['maximum_offset','squareclass_rank','survivors','density_numerator',
                    'density_denominator','observed_count','sampled_primes','prime_limit'])
        for length in [5,8,12,16]:
            for row in prime_survivors(length, primes):
                w.writerow(row + [args.prime_limit])


if __name__ == '__main__':
    main()
