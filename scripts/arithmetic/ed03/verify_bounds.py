"""Independently validate every row by factoring successive integers and testing cutoff crossings."""
import csv
import sys
from math import isqrt, prod


def factor_integer(m):
    p = 2
    while p*p <= m:
        while m % p == 0:
            yield p
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        yield m


def check_crossing(blocks, q, budget, scale=1):
    if q == 1:
        assert scale * prod(blocks.values()) <= budget
    else:
        assert q in blocks
        larger = prod(block for p, block in blocks.items() if p > q)
        assert scale * larger <= budget < scale * larger * blocks[q]


def main(path):
    exps = {2: -2}
    F = 1
    with open(path, newline='') as handle:
        rows = iter(csv.DictReader(handle))
        count = 0
        for n in range(1, 4):
            F *= n
            for p in factor_integer(n):
                exps[p] = exps.get(p, 0) + 1
        for n, row in enumerate(rows, 4):
            assert int(row['n']) == n
            F *= n
            for p in factor_integer(n):
                exps[p] = exps.get(p, 0) + 1
            N = F // 4
            T = isqrt(isqrt(N)) + 1
            assert (T-1)**4 <= N < T**4
            even = prod(p**e for p, e in exps.items() if e % 2 == 0)
            odds = {p: p**e for p, e in exps.items() if p != 2 and e % 2}
            bands = {p: p**e for p, e in exps.items() if p != 2 and e % 4 == 2}
            assert bool(int(row['even_mass_excludes'])) == (even < T*T)
            check_crossing(odds, int(row['neighbor_prime_floor']), T+1)
            middle_floor = int(row['middle_prime_floor'])
            if even >= T*T:
                check_crossing(bands, middle_floor, even, T*T)
            else:
                assert middle_floor == 0
            root = isqrt(F+1)
            upper = (root+1)//2
            actual = root*root == F+1 and isqrt(upper)**2 == upper
            assert actual == bool(int(row['actual_quartic']))
            count += 1
    print(f'Validated every column and both threshold crossings for {count} rows.')


if __name__ == '__main__':
    main(sys.argv[1])
