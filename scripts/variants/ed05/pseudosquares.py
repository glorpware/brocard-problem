"""Finite local square gaps for factorials, with two independent exhaustive tests."""
from csv import DictWriter
from functools import lru_cache
from math import factorial, gcd, isqrt, prod
from pathlib import Path

def prime_powers(n):
    for p in range(2,n+1):
        if all(p%j for j in range(2,isqrt(p)+1)):
            j=n
            e=0
            while j:
                j//=p
                e+=j
            yield p,e,p**e

def locally_square(d, factors):
    for p,e,q in factors:
        unit=d
        v=0
        while v < e and unit%p == 0:
            unit//=p
            v+=1
        if v==e:
            continue
        if v%2:
            return False
        if p==2:
            if (unit-1) % (2**min(3, e-v)):
                return False
        elif pow(unit,(p-1)//2,p)!=1:
            return False
    return True

@lru_cache(maxsize=None)
def square_residues(q):
    hits=bytearray(q)
    for i in range(q//2+1):
        hits[i*i%q]=1
    return hits

def first_offsets(n):
    factors=list(prime_powers(n))
    F=factorial(n)
    assert F==prod(power for p,e,power in factors)
    masks=[(q,square_residues(q)) for p,e,q in factors]
    found={}
    for a in range(1,10**7):
        coprime=gcd(F,a)==1
        if isqrt(a)**2!=a:
            passed=locally_square(a,factors)
            assert passed == all(mask[a%q] for q,mask in masks)
            if passed:
                found.setdefault('least_positive',a)
                found.setdefault('least_positive_unit' if coprime else 'least_positive_nonunit',a)
        passed=locally_square(-a,factors)
        assert passed == all(mask[(-a)%q] for q,mask in masks)
        if passed:
            found.setdefault('least_negative_magnitude',a)
            found.setdefault('least_negative_unit_magnitude' if coprime else 'least_negative_nonunit_magnitude',a)
        if len(found)==6:
            break
    else:
        raise RuntimeError(f'Increase search limit for n={n}')
    a=found['least_positive']
    b=found['least_negative_magnitude']
    # Use the negative representative if the absolute minima tie.
    d=a if a<b else -b
    # Combine explicit local square roots into an actual root modulo n!.
    u=0
    for _,_,q in factors:
        r=next(i for i in range(q//2+1) if (i*i-d)%q==0)
        k=F//q
        u+=r*k*pow(k,-1,q)
    u%=F
    assert (u*u-d)%F==0
    return dict(n=n,least_signed_magnitude=abs(d),signed_witness=d,**found,root_mod_factorial=u)

def main():
    rows=[first_offsets(n) for n in range(6,26)]
    with Path(__file__).with_name('pseudosquares.csv').open('w',newline='') as f:
        w=DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    print('Verified all six sign and coprimality minima by two methods; full CRT witnesses passed.')
    for v in rows:
        print(v['n'],v['signed_witness'],v['least_positive_unit'])

if __name__=='__main__':
    main()
