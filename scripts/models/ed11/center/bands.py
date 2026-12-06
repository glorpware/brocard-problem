"""Count ordered coprime factorial splits in exact rational-ratio bands."""
from bisect import bisect_left, bisect_right
import csv
from io import StringIO
from math import factorial, gcd, isqrt, log1p, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
INDICES = (20, 35, 50, 75, 100, 125, 150)


def prime_blocks(n):
    H = factorial(n) // 4
    blocks = []
    remaining = H
    for p in range(2, n + 1):
        if remaining % p == 0:
            block = 1
            while remaining % p == 0:
                remaining //= p
                block *= p
            blocks.append(block)
    assert remaining == 1 and prod(blocks) == H
    return blocks


def products(items):
    out = [1]
    for item in items:
        out.extend([v * item for v in out])
    return sorted(out)


def interval_pairs(left, right, low, high):
    return sum(bisect_right(right, high // a) - bisect_left(right, (low + a - 1) // a) for a in left)


def calculate():
    dest = StringIO(newline='')
    writer = csv.writer(dest, lineterminator='\n')
    writer.writerow(['n','M','ordered_splits','band_count','same_side_2_and_3','opposite_sides_2_and_3','density_estimate','same_side_fraction_in_band'])
    for n in INDICES:
        H = factorial(n) // 4
        two, three, *others = prime_blocks(n)
        mid = len(others) // 2
        left, right = products(others[:mid]), products(others[mid:])
        cardinality = 1 << (len(others) + 2)
        for M in (1, n, n*n):
            low = isqrt((H*M-1)//(M+1)) + 1
            high = isqrt(H*(M+1)//M)
            counts = []
            for forced in (1, two, three, two*three):
                counts.append(interval_pairs(left, right, (low + forced - 1)//forced, high//forced))
            assert counts[0] == counts[3] and counts[1] == counts[2]
            if n <= 50:
                unitary = products([two, three, *others])
                direct = [u for u in unitary if max(u,H//u)*M <= min(u,H//u)*(M+1)]
                assert len(direct) == sum(counts) and all(gcd(u,H//u)==1 for u in direct)
                assert sum((u%two==0) == (u%three==0) for u in direct)==counts[0]+counts[3]
            count = sum(counts)
            same = counts[0]+counts[3]
            density = count / cardinality * n / (2*log1p(1/M))
            writer.writerow([n,M,cardinality,count,same,count-same,f'{density:.8f}',f'{same/count:.8f}' if count else ''])
    return dest.getvalue()


if __name__ == '__main__':
    output = calculate()
    path = HERE/'bands.csv'
    if '--write' in sys.argv:
        path.write_text(output)
    else:
        assert output == path.read_text()
        print('Exact rational-band totals and conditioned sign counts verified at seven indices, through 150.')
