"""Exact central complementary factors of n!/4, with and without coprimality."""
from bisect import bisect_right
import csv
from math import factorial, gcd, isqrt, prod
from pathlib import Path


def factors(n):
    remaining = factorial(n)//4
    exponents = []
    for p in range(2, n+1):
        e = 0
        while remaining%p == 0:
            remaining //= p
            e += 1
        if e:
            exponents.append((p,e))
    assert remaining == 1
    return exponents


def best(n, primitive):
    h = factorial(n)//4
    limit = isqrt(h)
    groups = [([1,p**e] if primitive else [p**j for j in range(e+1)])
              for p,e in factors(n)]
    # Balance the number of choices in the two enumeration lists.
    blocks = [[], []]
    sizes = [1, 1]
    for group in sorted(groups,key=len,reverse=True):
        i = int(sizes[1] < sizes[0])
        blocks[i].append(group)
        sizes[i] *= len(group)
    def divisors(side):
        result = [1]
        for group in side:
            result = [x*y for x in result for y in group if x*y<=limit]
        return result
    left, right = divisors(blocks[0]), sorted(divisors(blocks[1]))
    u = max(x*right[bisect_right(right,limit//x)-1] for x in left)
    v = h//u
    assert u*v == h and u<v and (not primitive or gcd(u,v)==1)
    assert (u+v)**2 == factorial(n)+(v-u)**2
    if n<=24:
        divs = [1]
        for group in groups:
            divs = [x*y for x in divs for y in group]
        assert max(d for d in divs if d<=limit)==u
    return u,v,prod(map(len,groups))//2


def main():
    here=Path(__file__).resolve().parent
    with (here/'central_factors.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['n','model','lower_factor','upper_factor','least_shift_root','factor_pairs'])
        for n in range(4,151):
            for primitive in ([False,True] if n<=60 else [True]):
                u,v,k=best(n,primitive)
                out.writerow([n,'coprime' if primitive else 'all',u,v,v-u,k])

if __name__=='__main__':
    main()
