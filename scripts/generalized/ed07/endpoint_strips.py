"""Unbounded-in-p classification of offsets 2..11 above p and 3..12 below 2p."""
from csv import DictWriter
from math import factorial, isqrt
from pathlib import Path
from prime_atlas import primes, integer_root

def prime_factors(a):
    result=[]
    for d in range(2,isqrt(a)+1):
        if a%d==0:
            result.append(d)
            while a%d==0:
                a//=d
        if d*d>a:
            break
    if a>1:
        result.append(a)
    return result

def rows():
    tests=[]
    for r in range(2,12):
        for p in prime_factors(factorial(r)-1):
            if p>r: tests.append(('p+r',r,p,p+r))
    for j in range(3,13):
        for p in prime_factors(factorial(j-1)-(-1)**j):
            if p>=j: tests.append(('2p-j',j,p,2*p-j))
    for side,d,p,n in tests:
        # Compute v_p(n!+p) without forming the factorial.
        v=1
        while True:
            modulus=p**(v+1)
            product=1
            for i in range(1,n+1):
                product=(product*i)%modulus
            if (product+p)%modulus:
                break
            v+=1
        witnesses=[]
        for q in prime_factors(v):
            if q==2 and n>=4:
                witnesses.append('quadratic-reciprocity')
                continue
            if n<=6:
                t=factorial(n)+p
                root=integer_root(t,q)
                witnesses.append(f'hit {root}^{q}' if root**q==t else 'direct small check')
                continue
            for ell in primes(min(n,10000)):
                if p%ell and p%ell not in {pow(z,q,ell) for z in range(ell)}:
                    witnesses.append(f'q={q} excluded mod {ell}')
                    break
            else:
                raise RuntimeError((p,n,q))
        yield dict(line=side,distance=d,prime=p,index=n,valuation=v,tests='; '.join(witnesses))

if __name__=='__main__':
    out=list(rows())
    with Path(__file__).with_name('endpoint_strips.csv').open('w',newline='') as file:
        w=DictWriter(file,fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(len(out),'surviving prime/line combinations')
    print([r for r in out if 'hit' in r['tests']])
