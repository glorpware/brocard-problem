"""Finite prime-value counts for fixed n,k, with transparent truncated Bateman-Horn weights."""
from csv import DictWriter
from math import factorial,gcd,isqrt,log,prod
from pathlib import Path
from prime_atlas import primes

def make_rows():
    limit=2000
    tests=primes(isqrt(limit**3))
    for n in [2,3,5,6,8,10]:
        f=factorial(n)
        for k in [2,3]:
            values=[m**k-f for m in range(1,limit+1) if m**k-f>=2]
            hits=0
            for val in values:
                for p in tests:
                    if p*p>val:
                        hits+=1
                        break
                    if val%p==0:
                        break
                else:
                    hits+=1
            factors=[]
            c={}
            for ell in tests:
                if ell>10000:
                    break
                g=gcd(k,ell-1)
                nu=1 if ell<=n else g if pow(f,(ell-1)//g,ell)==1 else 0
                factors.append((ell-nu)/(ell-1))
                if ell in [997,9973]:
                    c[ell]=prod(factors)
            base=sum(1/log(a) for a in values)
            yield dict(n=n,k=k,max_base=limit,positive_candidates=len(values),
                       prime_shifts=hits,constant_to_1000=f"{c[997]:.7f}",
                       constant_to_10000=f"{c[9973]:.7f}",
                       truncated_model_count=f"{base*c[9973]:.3f}")

if __name__=='__main__':
    rows=list(make_rows())
    with Path(__file__).with_name('prime_values.csv').open('w',newline='') as f:
        w=DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('Generated',len(rows),'fixed-polynomial comparison rows.')
