"""Independent pass over candidate power exponents. All comparisons use integers."""
from csv import DictReader
from itertools import accumulate
from math import factorial, isqrt, prod
from pathlib import Path


def valuation(x,q):
    result=0
    while x%q==0:
        x//=q
        result+=1
    return result


def divisors(v):
    ds=set()
    for j in range(1,isqrt(v)+1):
        if v%j==0:
            ds.update((j,v//j))
    return ds


def main():
    B=97
    coarse=4*97*101
    sieve=bytearray([1])*(B+1)
    for i in range(2,isqrt(B)+1):
        if sieve[i]:
            sieve[i*i::i]=bytes(len(sieve[i*i::i]))
    qs=[q for q in range(2,B+1) if sieve[q]]
    stop=674
    F=factorial(stop)
    # Strip allowed primes from F using ordinary division; independently check chosen endpoint.
    for q in qs:
        while F%q==0: F//=q
    assert F>(coarse+B)**B
    facts=[factorial(n) for n in range(stop+B)]
    actual=[]
    considered=0
    for n in range(1,stop):
        f=facts[n]
        rough=f
        for q in qs:
            while rough%q==0:
                rough//=q
        if rough>=(n+B)**B:
            continue
        for m in range(n+1,n+B):
            delta=facts[m]-f
            if delta<=rough*f:
                continue
            # Every b-prime divides delta. Derive possible exponents from all local multiplicities.
            es=[(q,valuation(delta,q)) for q in qs if delta%q==0]
            if prod(q**v for q,v in es)<=f:
                continue
            for i in set().union(*(divisors(v) for _,v in es)):
                eligible=[q**(v//i) for q,v in es if v%i==0]
                # Enumerate all unitary choices for the base itself, pruning impossible sizes.
                suffix=list(reversed(list(accumulate(reversed(eligible),lambda x,y:x*y,initial=1))))
                choices=[1]
                for j,part in enumerate(eligible):
                    rest=suffix[j+1]
                    choices=[y for x in choices for y in (x,x*part) if (y*rest)**i>f]
                    if not choices: break
                for b in choices:
                    X=b**i
                    if X<=f: continue
                    considered+=1
                    z=delta+X
                    jj=0
                    while z%b==0:
                        z//=b
                        jj+=1
                    if z==1:
                        actual.append((b,X-f,n,m,i,jj))
    with Path(__file__).with_name('smooth_collisions.csv').open(newline='') as fp:
        expected=[tuple(map(int,r.values())) for r in DictReader(fp)]
    assert sorted(actual)==sorted(expected),(actual,expected)
    print(considered,'admissible (n,m,b,i) candidates independently checked;',len(actual),'pairs.')


if __name__=='__main__':
    main()
