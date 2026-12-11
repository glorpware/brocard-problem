"""Complete small rank-one census in two directions (10 <= n <= 99)."""
import json
from math import isqrt, factorial


def trial_primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def sieve_primes(n):
    candidates = set(range(2,n+1))
    for p in range(2,isqrt(n)+1):
        if p in candidates:
            candidates.difference_update(range(p*p,n+1,p))
    return sorted(candidates)


def forward():
    ps = trial_primes(99)
    rows = []
    powers = residues = 0
    for n in range(10,100):
        F = factorial(n)
        for p in ps:
            if p==2:
                continue
            if 3*p>n:
                break
            M = 1
            while F%(M*p)==0:
                M *= p
            for q in ps:
                if q>n:
                    break
                if p==q:
                    continue
                for r in range(1,n):
                    powers += 1
                    z = pow(q,r,M)
                    for sign in (-1,1):
                        if sign==1 and 2*r>=n:
                            continue
                        if (z+sign)%M:
                            continue
                        residues += 1
                        x = q**r+sign
                        for ell in ps:
                            if ell>n:
                                break
                            while x%ell==0:
                                x//=ell
                        if x==1:
                            rows.append([n,p,q,r,sign])
    return {'powers':powers,'residues':residues,'rows':sorted(rows)}


def reverse():
    ps = sieve_primes(99)
    rows = []
    powers = smooth = 0
    for q in ps:
        for r in range(1,99):
            for sign in (-1,1):
                length = r if sign==-1 else 2*r
                if length>=99:
                    continue
                powers += 1
                x = q**r+sign
                fac = {}
                for ell in ps:
                    while x%ell==0:
                        x//=ell
                        fac[ell]=fac.get(ell,0)+1
                if x!=1:
                    continue
                smooth += 1
                for n in range(max(10,q,length+1,max(fac,default=1)),100):
                    for p,v in fac.items():
                        if p!=2 and 3*p<=n:
                            E,h=0,n
                            while h:
                                h//=p
                                E+=h
                            if v>=E:
                                rows.append([n,p,q,r,sign])
    return {'powers':powers,'smooth':smooth,'rows':sorted(rows)}


if __name__ == '__main__':
    a,b=forward(),reverse()
    if a['rows']!=b['rows']:
        raise ValueError('independent small enumerations disagree')
    print(json.dumps({'forward':a,'reverse':b},indent=2,sort_keys=True))
