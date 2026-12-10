"""Rigorous intervals for fixed-discriminant signed factorial mass constants."""
import argparse
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path

S=10**18
J=24


def prime_factors(x):
    out=[]
    for p in range(2,isqrt(x)+1):
        k=0
        while x%p==0:x//=p;k+=1
        if k:out.append((p,k))
        if p*p>x:break
    if x>1:out.append((x,1))
    return out


def core(x):
    ans=1
    for p,k in prime_factors(x):
        if k%2:ans*=p
    return ans


def jacobi(a,n):
    a%=n; s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):s=-s
        a,n=n,a
        if a%4==n%4==3:s=-s
        a%=n
    return s if n==1 else 0


def period(d,Q,method):
    if method=='series':
        return [0 if a%2==0 else jacobi(Q,a) for a in range(Q)]
    # Independent character via the factorization of d, reciprocity,
    # and direct square residues at the odd prime divisors.
    primes=[p for p,k in prime_factors(d)]
    sets={p:{j*j%p for j in range(1,p)} for p in primes if p>2}
    result=[]
    for a in range(Q):
        if a%2==0:result.append(0);continue
        sign=1
        for p in primes:
            if p==2:
                if a%8 in (3,5):sign=-sign
            elif a%p==0:
                sign=0;break
            else:
                if a%p not in sets[p]:sign=-sign
                if p%4==a%4==3:sign=-sign
        result.append(sign)
    return result


def atanh_log(num,den):
    # log((1+z)/(1-z)), z=num/den in [0,1/3].
    z=S*num//den
    z2=z*z//S
    t=z; total=0
    for j in range(J):
        total+=2*t//(2*j+1)
        t=t*z2//S
    # Each scaled power is underestimated by <2 units, each
    # term by <5 units. Tail is <1 scaled unit for J=24.
    return total,total+256


LOG2=atanh_log(1,3)


@lru_cache(maxsize=None)
def log_series(x):
    e=x.bit_length()-1
    base=1<<e
    l,h=atanh_log(x-base,x+base)
    return e*LOG2[0]+l,e*LOG2[1]+h


@lru_cache(maxsize=None)
def log_decimal(x):
    # Decimal.ln is correctly rounded to nearest, precision 40;
    # for x <= 10^9, its absolute error and the scaling rounding
    # error are much less than 1/S. Floor and pad by two units.
    assert 1<=x<=10**9
    with localcontext() as ctx:
        ctx.prec=40
        t=int(Decimal(x).ln()*S)
    return max(0,t-2),t+2


def primes(P):
    a=bytearray(b'\x01')*(P+1);a[:2]=b'\x00\x00'
    for p in range(2,isqrt(P)+1):
        if a[p]:a[p*p::p]=b'\x00'*((P-p*p)//p+1)
    return [p for p in range(2,P+1) if a[p]]


def interval(d,K,P,method):
    Q=d if d%4==1 else 4*d
    assert Q%2==0 and d>1
    chi=period(d,Q,method)
    assert sum(chi)==0 and sum(a*v for a,v in enumerate(chi))==0
    log=log_series if method=='series' else log_decimal
    # Sum K full periods. All partial sums are enclosed using integers.
    M=K*Q
    llo=lhi=dlo=dhi=0
    for k in range(1,M+1,2):
        c=chi[k%Q]
        if not c:continue
        a=S//k; b=a+1
        x,y=log(k); x//=k;y=(y+k-1)//k
        if c==1:
            llo+=a;lhi+=b;dlo-=y;dhi-=x
        else:
            llo-=b;lhi-=a;dlo+=x;dhi+=y
    # Two vanished moments give O(K^-2) explicit tails.
    t=Fraction(1,2*(K-1)**2)
    td=t*((2*Q*K).bit_length()+3)
    L=(Fraction(llo,S)-t,Fraction(lhi,S)+t)
    Lp=(Fraction(dlo,S)-td,Fraction(dhi,S)+td)
    assert L[0]>0
    ratios=[a/b for a in Lp for b in L]
    lo=min(ratios);hi=max(ratios)
    for p in primes(P):
        if chi[p%Q]==-1:
            x,y=log(p);lo+=Fraction(2*x,S*(p*p-1));hi+=Fraction(2*y,S*(p*p-1))
    for p,k in prime_factors(Q):
        x,y=log(p);lo+=Fraction(x,S*(p-1));hi+=Fraction(y,S*(p-1))
    hi+=Fraction(4*(P.bit_length()+1),P)
    return lo,hi


def run(U,K,P):
    groups={}
    for u in range(1,U+1):
        for e in (-1,1):
            if u*u+e>=2:groups.setdefault(core(u*u+2*e),[]).append([u,e])
    # A negative control beyond the positive range, selected from an
    # exploratory (noncertified) prime-sum scan.
    groups.setdefault(core(51*51-2),[]).append([51,-1])
    rows=[]
    for d,params in sorted(groups.items()):
        a=interval(d,K,P,'series');b=interval(d,K,P,'decimal')
        assert max(a[0],b[0])<=min(a[1],b[1])
        lo=min(a[0],b[0])*1000;hi=max(a[1],b[1])*1000
        low=lo.numerator//lo.denominator
        high=-((-hi.numerator)//hi.denominator)
        assert low>0 or high<0,(d,low,high)
        if [51,-1] not in params:assert low>0
        rows.append({'squarefree_d':d,'params':params,'lower_milli':low,'upper_milli':high})
    positive=[r for r in rows if r['lower_milli']>0]
    return {'u_through':U,'periods':K,'prime_cutoff':P,'scale':S,
            'positive_classes':len(positive),'negative_classes':len(rows)-len(positive),
            'positive_minimum_milli':min(r['lower_milli'] for r in positive),
            'rows':rows,'disagreements':0}


def main():
    p=argparse.ArgumentParser();p.add_argument('--u-through',type=int,default=32)
    p.add_argument('--periods',type=int,default=32);p.add_argument('--prime-cutoff',type=int,default=4096)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    r=run(a.u_through,a.periods,a.prime_cutoff)
    a.output.write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
    print({k:v for k,v in r.items() if k!='rows'})
    print('minimum',min((x for x in r['rows'] if x['lower_milli']>0),key=lambda x:x['lower_milli']))
    print('negative',[x for x in r['rows'] if x['upper_milli']<0])


if __name__=='__main__':main()
