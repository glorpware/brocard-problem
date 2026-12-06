"""All-index cap, exact use of partial factorizations, and certificates for the analytic constants."""
from fractions import Fraction as Q
from math import isqrt,prod


def log_unit(x):
    z=(x-1)/(x+1); t=z; lower=Q(0); r=z*z
    for j in range(16):
        lower+=2*t/(2*j+1); t*=r
    return lower,lower+2*t/(33*(1-r))


def log_bounds(x):
    x=Q(x); b=0
    while x>=2:x/=2;b+=1
    assert 1<=x<=2
    l,u=log_unit(x); lo,hi=log_unit(Q(2))
    return l+b*lo,u+b*hi


def isprime(q): return q>=2 and all(q%j for j in range(2,isqrt(q)+1))


def first(q,s):
    lo,hi=0,q*s
    while hi-lo>1:
        t=(hi+lo)//2; z=t; a=0
        while z:z//=q;a+=z
        if a>=s:hi=t
        else:lo=t
    return hi


def cap(H, known):
    """Inclusive bound with optionally incomplete prime support."""
    H=abs(H)
    if H<2:raise ValueError('Absolute shift must be at least two.')
    upper=(H-1).bit_length();left=H
    for q in known:
        if not isprime(q) or left%q:raise ValueError('Supply distinct primes dividing the shift.')
        a=0
        while left%q==0:left//=q;a+=1
        upper=max(upper,first(q,a+1))
    if left!=1:upper=max(upper,2*left)
    return upper-1


def constants():
    # Explicit positive terms removed from the residue-class Mangoldt sum.
    correction=Q(0)
    for p in range(3,60,4):
        if not isprime(p):continue
        x=p*p
        while x<=27183:
            correction+=2*log_bounds(p)[0]/x
            x*=p*p
    assert correction>Q(438,1000)
    assert sum(Q(1,i) for i in range(1,101))-log_bounds(101)[1]>Q(57,100)
    floor_recovery=Q(996,1000)*log_bounds(6)[0]-Q(1004,1000)*sum(Q(1,i) for i in range(2,7))
    assert floor_recovery>Q(32,100)
    assert log_bounds(6000000)[0]>15
    gain=Q(57,100)+Q(41609,100000)-1-Q(1,30)+Q(438,1000)+Q(32,100)
    assert gain-log_bounds(4)[1]/6000000>log_bounds(2)[1]
    assert log_bounds(2)[1]<Q(694,1000)
    assert cap(2**1000,[2])==1007
    print('Certified residue correction > 0.438 and floor recovery > 0.32.')
    print('Upper index at absolute shift 2^1000:',cap(2**1000,[2]))


if __name__=='__main__': constants()
