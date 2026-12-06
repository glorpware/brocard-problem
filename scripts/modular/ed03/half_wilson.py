"""Half-Wilson certificates and independent finite-field checks. Python 3.8+."""
import argparse
import csv
import json
from collections import Counter
from math import isqrt, prod
from pathlib import Path


def sieve(bound):
    flags = bytearray(b'\x01') * (bound + 1)
    flags[:2] = b'\x00\x00'
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((bound-p*p)//p+1)
    return flags


def character(x, p):
    value = pow(x % p, (p-1)//2, p)
    return -1 if value == p-1 else value


def witnesses(n, prime):
    candidates = []
    p = 2*n+3
    if prime[p] and p % 12 == 7:
        candidates.append(('left1', p))
    p = 2*n+5
    if p > 5 and prime[p] and p % 12 == 5:
        candidates.append(('left2', p))
    p = 2*n-3
    if p > 5 and prime[p] and p % 8 == 5:
        candidates.append(('right2', p))
    p = 2*n+7
    if p > 17 and prime[p] and p % 4 == 1 and character(15, p) == -1:
        candidates.append(('left3', p))
    return candidates


def direct_checks(prime, cap):
    counts = Counter()
    for p in range(7, cap+1, 2):
        if not prime[p]:
            continue
        h = (p-1)//2
        residues = {x*x % p for x in range(p//2+1)}
        f = 1
        for n in range(1, h+4):
            f = f*n % p
            if any(q == p for _, q in witnesses(n, prime)):
                assert (f+1) % p not in residues, (n, p)
                counts['direct_witnesses'] += 1
            if n == h:
                H = f
                assert H*H % p == (1 if h % 2 else p-1)
                counts['half_wilson'] += 1
            if n == h+3 and p % 4 == 1:
                root = (5+3*H)*pow(4, -1, p) % p
                assert root*root % p == (f+1) % p
                assert root != 0
                counts['right3_square_units'] += 1
    return dict(sorted(counts.items()))


def generic_counts(prime, cap, output):
    shifts = list(range(13))
    blocks = [prod(range(1, 2*s, 2)) for s in shifts]
    counts = [Counter() for _ in shifts]
    total_primes = sum(prime[:cap+1])
    for p in range(5, cap+1, 4):
        if not prime[p]:
            continue
        z = 2
        while character(z, p) != -1:
            z += 1
        i = pow(z, (p-1)//4, p)
        assert i*i % p == p-1
        for s, d in zip(shifts, blocks):
            if p <= 2*s+1 or d % p == 0:
                continue
            u = pow(-2, s, p)*pow(d, -1, p)*i % p
            left, right = character(1+u, p), character(1-u, p)
            if left == 0 or right == 0:
                label = 'ramified_or_zero'
            elif left == right == -1:
                label = 'both_nonsquare'
            elif left == right == 1:
                label = 'both_square'
            else:
                label = 'opposite'
            counts[s][label] += 1
    with output.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['s', 'prime_bound', 'all_primes', 'both_nonsquare', 'both_square',
                         'opposite', 'ramified_or_zero'])
        for s, row in zip(shifts, counts):
            writer.writerow([s, cap, total_primes, *(row[key] for key in
                               ('both_nonsquare', 'both_square', 'opposite', 'ramified_or_zero'))])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound', type=int, default=100000)
    parser.add_argument('--direct', type=int, default=10000)
    parser.add_argument('--output', type=Path, default=Path('.'))
    args = parser.parse_args()
    if args.bound < 4 or args.direct < 7:
        parser.error('bound must be at least 4 and direct must be at least 7')
    args.output.mkdir(parents=True, exist_ok=True)
    prime = sieve(max(2*args.bound+7, args.direct+15, 20000))
    counts = Counter()
    indices = 0
    with (args.output/'certificates.csv').open('w', newline='') as output:
        writer = csv.writer(output)
        writer.writerow(['n', 'shift', 'p'])
        for n in range(4, args.bound+1):
            hits = witnesses(n, prime)
            indices += bool(hits)
            for tag, p in hits:
                counts[tag] += 1
                writer.writerow([n, tag, p])
    checks = direct_checks(prime, args.direct)
    generic_counts(prime, 2*args.bound, args.output/'generic_density.csv')
    with (args.output/'norm_witnesses.csv').open('w', newline='') as output:
        writer = csv.writer(output)
        writer.writerow(['s', 'odd_double_factorial', 'norm', 'is_square', 'first_inert_prime_above_2s'])
        for s in range(25):
            d = prod(range(1, 2*s, 2))
            norm = d*d+4**s
            square = isqrt(norm)**2 == norm
            assert square == (s in (2,3))
            inert = next((p for p in range(2*s+1, 20001) if prime[p] and p % 4 == 1 and
                          character(norm, p) == -1), None) if not square else None
            assert square or inert is not None
            writer.writerow([s, d, norm, int(square), inert])
    result = dict(n_min=4, n_max=args.bound, direct_prime_max=args.direct, distinct_indices=indices,
                  occurrences=dict(sorted(counts.items())), checks=checks)
    (args.output/'summary.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
