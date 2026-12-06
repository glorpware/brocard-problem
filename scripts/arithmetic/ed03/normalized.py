"""Square-normalized factorials, checked using the earlier capped Pell table."""
import argparse
import csv
from math import factorial, isqrt
from pathlib import Path


def factor_integer(number):
    factors = []
    p = 2
    while p*p <= number:
        if number % p == 0:
            exponent = 0
            while number % p == 0:
                exponent += 1
                number //= p
            factors.append((p, exponent))
        p += 1
    if number > 1:
        factors.append((number, 1))
    return factors


def small_independent(n):
    """Generate every square divisor via factorial valuations, without Pell data."""
    exponents = {}
    for value in range(2, n+1):
        for p,e in factor_integer(value):
            exponents[p] = exponents.get(p, 0)+e
    candidates = [1]
    for p,e in exponents.items():
        candidates = [a*p**i for a in candidates for i in range(e//2+1)]
    f = factorial(n)
    return sorted((s,x) for s in candidates if (x:=isqrt(1+f//(s*s)))**2==1+f//(s*s))


def enumerate_solutions(source, out):
    found = []
    f = 6
    with source.open() as rows:
        for n, row in enumerate(csv.DictReader(rows), start=4):
            assert int(row['n']) == n
            f *= n
            values = []
            if row['x1_within_bound']:
                b,c = int(row['x1_within_bound']),int(row['y1_within_bound'])
                d,rest = divmod(b*b-1,c*c)
                y = isqrt(f//d)
                assert rest==0 and d*y*y==f
                x,z,k = b,c,1
                while z<=y:
                    if y%z==0:
                        s=y//z
                        assert f==s*s*(x*x-1) and f+s*s==(s*x)**2
                        values.append((s,x))
                        found.append((n,s,x,s*x,k))
                    x,z = b*x+d*c*z,c*x+b*z
                    k += 1
            if n<=35:
                assert sorted(values)==small_independent(n), n
    assert n==5000
    with out.open('w',newline='') as dest:
        w=csv.writer(dest)
        w.writerow(['n','square_cofactor_s','normalized_root_x','shifted_root_sx','Pell_index'])
        w.writerows(found)
    return found


if __name__=='__main__':
    base=Path(__file__).resolve().parent
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,default=base.parent/'previous/pell/pell_5000.csv')
    ap.add_argument('--out',type=Path,default=base/'normalized_solutions.csv')
    args=ap.parse_args()
    rows=enumerate_solutions(args.source,args.out)
    print(len(rows), 'solutions;',sum(k>1 for *_,k in rows), 'have index above one')
