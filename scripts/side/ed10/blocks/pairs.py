"""Two exact enumerations of adjacent factorial powers with a power ratio."""
from argparse import ArgumentParser
from collections import Counter
import csv
from math import factorial, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEIGHT = 10**12
HEADER = ('n', 'k', 'multiplier_root', 'shift', 'first_root', 'second_root')


def iroot(z, k):
    """Floor of the real odd or positive root, zero allowed."""
    if z < 0:
        assert k % 2
        return -1 - iroot(-1-z, k)
    if k == 2:
        return isqrt(z)
    lo, hi = 0, 1 << ((z.bit_length() + k - 1) // k)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**k <= z:
            lo = mid
        else:
            hi = mid-1
    return lo


def eligible():
    n = 3
    while factorial(n-1) < HEIGHT**2:
        for k in range(2, (n+1).bit_length()):
            a = iroot(n+1, k)
            if a**k == n+1:
                yield n, k, a
        n += 1
    assert n == 26


def divisors(z, limit):
    ds = [1]
    for prime in range(2, limit+1):
        if z % prime:
            continue
        power, new = 1, []
        while z % prime == 0:
            z //= prime
            power *= prime
            new.extend(power*d for d in ds)
        ds.extend(new)
    assert z == 1
    return ds


def factor_pairs(n, k, a):
    """List all deviations before the shift-size filter, by divisors of n*n!."""
    f, diff = factorial(n), n*factorial(n)
    for u in divisors(diff, n):
        if k == 2:
            v = diff//u
            if v < u or (v-u) % 2:
                continue
            roots = [(v-u)//2]
        else:
            left = -(u//2) if k % 2 else 0
            right = diff
            while left < right:
                mid = (left+right)//2
                if (mid+u)**k-mid**k < diff:
                    left = mid+1
                else:
                    right = mid
            if (left+u)**k-left**k != diff:
                continue
            roots = {left, -u-left} if k % 2 else {left}
        for x in roots:
            yield (n, k, a, x**k-f, x, x+u)


def root_scan(n, k, a):
    """Independently bound the first root by the shift and test the second."""
    f = factorial(n)
    low = max(0, f-HEIGHT) if k % 2 == 0 else f-HEIGHT
    if low == 0:
        first = 0
    else:
        first = iroot(low-1, k)+1
    last = iroot(f+HEIGHT, k)
    for x in range(first, last+1):
        p = x**k-f
        if p == 0:
            continue
        power = (n+1)*f+p
        y = iroot(power, k)
        if y**k == power:
            yield (n, k, a, p, x, y)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    options = list(eligible())
    assert options == [(3,2,2),(7,3,2),(8,2,3),(15,2,4),(15,4,2),(24,2,5)]
    records = []
    for n,k,a in options:
        full = list(factor_pairs(n,k,a))
        limited = sorted(r for r in full if 0 < abs(r[3]) <= HEIGHT)
        assert limited == sorted(root_scan(n,k,a))
        if full:
            smallest = min(full, key=lambda r:abs(r[3]))
            print('n, k:',n,k,'all signed shifts (unbounded):',len(full),
                  'within height:',len(limited),'nearest signed shift:',smallest[3])
        else:
            print('n, k:',n,k,'no shifts at any height')
        records.extend(limited)
    rows = [list(HEADER)] + [[str(x) for x in row] for row in records]
    path = HERE/'shared_shifts.csv'
    if args.write:
        with path.open('w', newline='') as out:
            csv.writer(out,lineterminator='\n').writerows(rows)
    with path.open(newline='') as src:
        assert list(csv.reader(src)) == rows
    print('Number of rows:',len(records),'distinct shifts:',len({r[3] for r in records}))
    print('Index and exponent counts:',dict(Counter(r[:2] for r in records)))
    print('Smallest positive:',min((r for r in records if r[3]>0),key=lambda r:r[3]))
    print('Smallest absolute:',min(records,key=lambda r:abs(r[3])))


if __name__ == '__main__':
    main()
