"""Exact uniform sampling experiments and rational checks for two sampling laws."""
import csv
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path


def roots_before(y):
    """Test every integer root for small y."""
    values = {factorial(n) for n in range(1, y.bit_length() * 2 + 3)}
    return [m for m in range(1, y + 1) if m*m-1 in values]


def index_hits(nmax):
    result = []
    for n in range(1, nmax + 1):
        root = isqrt(factorial(n) + 1)
        if root*root == factorial(n) + 1:
            result.append((n, root))
    return result


def weight(k):
    return Fraction(1, k * (k + 1))


def examples():
    for n, y in [(7,100), (10,2000), (14,10**6), (19,10**9),
                 (30,isqrt(factorial(31))), (50,isqrt(factorial(51)))]:
        assert factorial(n) + 1 <= y*y < factorial(n + 1) + 1
        hits = index_hits(n)
        if y <= 10**6:
            assert roots_before(y) == [m for _, m in hits]
        yield n, y, len(hits), Fraction(len(hits), n), Fraction(len(hits), y)


def main():
    assert sum(map(weight, [4,5,7])) == Fraction(17,168)
    assert sum(map(weight, [5,11,71])) == Fraction(11557,281160)
    for k in range(1,120):
        assert sum(map(weight,range(1,k+1))) == 1-Fraction(1,k+1)
        partial = sum(Fraction(1, factorial(j)) for j in range(k+1,k+30))
        assert partial < Fraction(k+2,(k+1)*factorial(k+1))
    rows = list(examples())
    with Path(__file__).with_name('matched_windows.csv').open('w', newline='') as out:
        w = csv.writer(out)
        w.writerow(['index_cutoff','root_cutoff','hits','uniform_index_probability','uniform_root_probability'])
        w.writerows(rows)
    print('Matched cutoff checks passed, including direct root enumeration through 1,000,000.')


if __name__ == '__main__':
    main()
