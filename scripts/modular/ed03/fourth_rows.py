"""Ranks of Legendre-symbol constraints on the square root of the upper factor."""
import argparse
from bisect import bisect_right
import csv
from math import isqrt


def prime_sieve(limit):
    smallest = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if smallest[p] == p:
            for multiple in range(p*p, limit+1, p):
                if smallest[multiple] == multiple:
                    smallest[multiple] = p
    return smallest, [p for p in range(2, limit+1) if smallest[p] == p]


def kernel_basis(columns, rows):
    pivots = {}
    for row in rows:
        row &= columns
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    free = columns
    for pivot in pivots:
        free ^= 1 << pivot
    kernel = []
    while free:
        vector = free & -free
        free ^= vector
        for pivot, row in sorted(pivots.items()):
            if (vector & row).bit_count() % 2:
                vector |= 1 << pivot
        kernel.append(vector)
    return kernel


def measure(columns, rows, primes):
    basis = kernel_basis(columns, rows)
    support = 0
    for vector in basis:
        support |= vector
    largest = primes[support.bit_length()-1] if support else 1
    return len(basis), support.bit_count(), largest


def scan(limit):
    smallest, primes = prime_sieve(limit)
    indices = {p: j for j,p in enumerate(primes)}
    pool = [p for p in primes if p % 4 == 1]
    symbols = {}
    for p in pool:
        residues = {x*x % p for x in range(1, (p+1)//2)}
        symbols[p] = sum(1 << j for j,q in enumerate(primes)
                         if q != p and q % p not in residues)
    exponents = [0]*len(primes)
    exponents[0] = -2   # valuations of n!/4 once n >= 4
    odd = 0
    twice_odd = 1
    for n in range(1,limit+1):
        val = n
        while val > 1:
            q = smallest[val]
            j = indices[q]
            bit = 1 << j
            if exponents[j] % 4 == 2:
                twice_odd ^= bit
            exponents[j] += 1
            odd ^= bit
            if exponents[j] % 4 == 2:
                twice_odd ^= bit
            val //= q
        if n < 4:
            continue
        endpoint = bisect_right(pool,n)
        upper = pool[bisect_right(pool,n//2):endpoint]
        rest = [p for p in pool[:bisect_right(pool,n//2)] if odd >> indices[p] & 1]
        upper_rows = [symbols[p] for p in upper]
        extra_rows = [symbols[p] for p in rest]
        yield (n, twice_odd.bit_count(),len(upper),len(upper)+len(rest),
               *measure(twice_odd,upper_rows,primes),
               *measure(twice_odd,upper_rows+extra_rows,primes))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,default=10000)
    parser.add_argument('--output',default='fourth_rows.csv')
    args = parser.parse_args()
    if args.through < 4:
        parser.error('through must be at least four')
    with open(args.output,'w',newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('n','columns','upper_rows','all_rows','upper_nullity',
                         'upper_support','upper_max_q','all_nullity','all_support','all_max_q'))
        writer.writerows(scan(args.through))
