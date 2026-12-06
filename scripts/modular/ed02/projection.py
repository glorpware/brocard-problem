"""Quadratic kernel dimension after projection to odd-exponent blocks. Python 3.10+."""
import argparse
import csv
import math

from character_lifts import primes_up_to


def row_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            pivot = row.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def scan(through):
    primes = primes_up_to(through)
    index = {p: j for j, p in enumerate(primes)}
    spf = list(range(through+1))
    for p in primes:
        if p*p > through:
            break
        for k in range(p*p, through+1, p):
            if spf[k] == k:
                spf[k] = p
    # All rows fit into one Python integer; the active mask changes with n.
    two4 = sum(1 << j for j, q in enumerate(primes) if q % 4 == 3)
    two8 = sum(1 << j for j, q in enumerate(primes) if q % 8 in (3, 5))
    odd = []
    for j, p in enumerate(primes[1:], 1):
        bits = sum(1 << k for k, q in enumerate(primes)
                   if q != p and pow(q % p, (p-1)//2, p) == p-1)
        odd.append((1 << j, bits, int(p % 4 == 3)))
    parity = 0
    count = 2
    for n in range(1, through+1):
        v = n
        while v > 1:
            p = spf[v]
            parity ^= 1 << index[p]
            v //= p
        if n < 4:
            continue
        count = index[n] + 1 if n in index else count
        e2 = n - n.bit_count() - 2
        # A row on an even-exponent odd p has a unique nuisance coordinate.
        # If the coefficient is 1, solve for it. If 0, retain the active constraint.
        ramified_rows = []
        split_rows = []
        zero_even = 0
        for bit, char, minus_one in odd[:count-1]:
            row = char & parity
            diag = (row.bit_count() & 1) ^ minus_one
            if parity & bit:
                ramified_rows.append(row | (bit if diag else 0))
            elif not diag:
                zero_even += 1
                split_rows.append(row)
        two_rows = [(mask & parity, c) for mask, c, required in ((two4, 1, 2), (two8, 0, 3))
                    if e2 >= required]
        pivot = None
        for row, c in two_rows:
            diag = (row.bit_count() & 1) ^ c
            if parity & 1:
                ramified_rows.append(row | diag)
            elif not diag:
                ramified_rows.append(row)
            elif pivot is None:
                pivot = row
            else:
                ramified_rows.append(row ^ pivot)
        if e2 % 2 == 0 and pivot is None:
            zero_even += 1
        active = parity.bit_count()
        dimension = active - row_rank(ramified_rows + split_rows)
        yield (n, count, active, zero_even, dimension,
               active - row_rank(split_rows), active - row_rank(ramified_rows))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=4000)
    parser.add_argument('--output', default='projection.csv')
    args = parser.parse_args()
    if args.through < 4:
        parser.error('--through must be at least 4')
    with open(args.output, 'w', newline='') as out:
        w = csv.writer(out)
        w.writerow(['n', 'prime_blocks','odd_blocks','zero_even_columns','projected_dimension',
                    'split_only_dimension','ramified_and_two_only_dimension'])
        w.writerows(scan(args.through))
