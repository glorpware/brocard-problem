"""Find all representations n!+p=m^k for primes p up to a bound, n>=0, m>=2, k>=2."""
from bisect import bisect_right
from csv import DictWriter
from functools import lru_cache
from math import factorial, isqrt, prod
from pathlib import Path
from sys import argv


def primes(limit):
    flags = bytearray([1])*(limit+1)
    flags[0:2] = bytes(2)
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if flags[p]]


def integer_root(a,k):
    if k == 2:
        return isqrt(a)
    x = 1 << ((a.bit_length()+k-1)//k)
    while True:
        y = ((k-1)*x + a//(x**(k-1)))//k
        if y>=x:
            return x
        x=y


@lru_cache(None)
def filters(q):
    result=[]
    j=1
    while len(result)<3:
        ell=j*q+1
        if all(ell%d for d in range(2,isqrt(ell)+1)):
            # Euler's criterion in a cyclic group: r=0 or r^{(ell-1)/q}=1.
            # Enumerate the exact accepted classes; using the full modular
            # qth power set is an independent check for small ell.
            if ell<=10000:
                good={pow(a,q,ell) for a in range(ell)}
                assert len(good)==j+1
            else:
                good={0}|{a for a in range(1,ell) if pow(a,j,ell)==1}
            result.append((ell,good))
        j+=1
    return result


def enumerate_atlas(bound):
    shifts=primes(bound)
    if not shifts:
        return []
    last=2*shifts[-1]-1
    # For n>=2, m>floor(n/2). Estimate a conservative global exponent
    # upper bound once: (floor(n/2)+1)^2 >= n, hence k <= 2n+O(log bound).
    exponents=primes(2*last+bound.bit_length()+4)
    hits=[]
    f=1
    for n in range(last+1):
        if n:
            f*=n
        base_min=max(2,n//2+1)
        candidates=[p for p in shifts[bisect_right(shifts,n//2):]
                    if p>n or (f//p+1)%p==0]
        if not candidates:
            continue
        high=f+bound
        kbound=(high.bit_length()-1)//(base_min.bit_length()-1)
        assert kbound < exponents[-1] or kbound<=2*last+bound.bit_length()+4
        found=set()
        for q in exponents[:bisect_right(exponents,kbound)]:
            if base_min**q>high:
                break
            possible=candidates
            for ell,good in filters(q):
                rem=f%ell if n<ell else 0
                possible=[p for p in possible if (rem+p)%ell in good]
                if not possible:
                    break
            if not possible:
                continue
            # Each survivor is tested exactly; the three modular tests
            # can only discard impossible prime-exponent representations.
            for p in possible:
                a=f+p
                m=integer_root(a,q)
                if m**q==a:
                    found.add(p)
        for p in sorted(found):
            a=f+p
            for k in range(2,kbound+1):
                if base_min**k>a:
                    break
                m=integer_root(a,k)
                if m**k==a:
                    hits.append((n,p,m,k))
    return hits


def main():
    bound=int(argv[1]) if len(argv)>1 else 1000
    path=Path(argv[2]) if len(argv)>2 else Path(__file__).with_name('prime_atlas.csv')
    rows=enumerate_atlas(bound)
    with path.open('w',newline='') as file:
        w=DictWriter(file,fieldnames=['n','p','positive_base','exponent'])
        w.writeheader()
        w.writerows(dict(zip(w.fieldnames,row)) for row in rows)
    print(f'p<={bound}: {len(rows)} positive-base representations; {len(set(r[:2] for r in rows))} distinct (n,p).')
    print('Largest n:',max(map(lambda r:r[0],rows),default=None))
    print('p<=n:',[r for r in rows if r[1]<=r[0]])
    print('n>=9:',[r for r in rows if r[0]>=9])


if __name__=='__main__':
    main()
