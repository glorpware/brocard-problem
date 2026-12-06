"""Verify the finite part of the higher-power exclusion window |A| <= n/2."""
from collections import defaultdict
from csv import writer
from math import factorial, isqrt
from pathlib import Path


def is_prime(r):
    return r>=2 and all(r%q for q in range(2,isqrt(r)+1))


def verify(upper=27182):
    # For n>=8 and A != 0, +-1, the writeup proves A must itself have
    # the relevant power. A base magnitude >=2 bounds the possible exponents.
    results=[]
    degrees=[4]+[d for d in range(3,(upper//2).bit_length(),2) if is_prime(d)]
    for d in sorted(degrees):
        pairs=[]
        for b in range(2,1+isqrt(upper//2)):
            shift=b**d
            if 2*shift>upper:
                break
            for magnitude in ([shift,-shift] if d%2 else [shift]):
                pairs.extend((n,magnitude) for n in range(2*shift,upper+1))
        remaining=pairs
        p=upper+1
        while remaining:
            while p%d!=1 or not is_prime(p):
                p+=1
            # All possible d-th powers, independent of a cyclic-group test.
            residues=bytearray(p)
            for x in range(p):
                residues[pow(x,d,p)]=1
            f=1
            fs=[1]
            for n in range(1,upper+1):
                f=f*n%p
                fs.append(f)
            keep=[(n,a) for n,a in remaining if residues[(fs[n]+a)%p]]
            results.append([d,p,len(remaining),len(keep)])
            remaining=keep
            p+=1
    # Small indices include n=0, 1, n! repeated and all exponent/sign choices.
    for n in range(8):
        f=factorial(n)
        for v in range(f-n//2,f+n//2+1):
            for k in range(3,max(2,abs(v)).bit_length()):
                m=2
                while m**k<=abs(v):
                    assert m**k!=v and ((-m)**k!=v),(n,v,m,k)
                    m+=1
    return results


if __name__=='__main__':
    results=verify()
    with Path(__file__).with_name('window_sieve.csv').open('w',newline='') as out:
        table=writer(out)
        table.writerow(['degree','prime','incoming','surviving'])
        table.writerows(results)
    first={}
    for d,p,count,left in results:
        first.setdefault(d,count)
    print('Initial pairs by degree:',first)
    print('All finite cases eliminated using',len(results),'prime/degree tests.')
