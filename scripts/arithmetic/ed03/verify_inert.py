"""Independent check using binary quadratic reciprocity and trial-division primality."""
import csv
from itertools import groupby
from math import isqrt
from pathlib import Path
import sys


def jacobi(a, m):
    a %= m
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3,5):
                sign = -sign
        if a % 4 == 3 and m % 4 == 3:
            sign = -sign
        a,m = m % a,a
    return sign if m == 1 else 0


def verify(path):
    small_fields = {d for d in range(-600,601) if d not in (0,1)
                    and all(d % (k*k) for k in range(2,isqrt(abs(d))+1))}
    count = windows = checked_fields = 0
    a_expected = 1001
    with open(path, newline='') as f:
        for (a,b),group in groupby(csv.DictReader(f),lambda r:(int(r['n_min']),int(r['n_max']))):
            assert a == a_expected and a <= b
            a_expected = b+1
            uncovered = small_fields.copy()
            for row in group:
                p = int(row['prime'])
                assert 2 < p <= a and b < 2*p
                assert p%2 and all(p % i for i in range(3,isqrt(p)+1,2))
                hit = {d for d in uncovered if jacobi(d,p)==-1}
                assert len(hit) == int(row['newly_covered_fields']) and hit
                uncovered -= hit
                count += 1
            assert not uncovered
            windows += 1
            checked_fields += len(small_fields)
    assert a_expected == 16_000_000_001
    print(f'{len(small_fields)} fields, {windows} contiguous intervals, {count} prime rows, '
          f'{checked_fields} field-interval pairs verified.')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
