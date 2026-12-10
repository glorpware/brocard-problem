from math import isqrt, comb
from fractions import Fraction

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def vp_factorial(n,p):
    v=0
    while n:
        n//=p;v+=n
    return v

def dot(u,v):return sum(x*y for x,y in zip(u,v))
def nearest(a,b):return (2*a+b)//(2*b)
def gauss(u,v):
    while True:
        if dot(v,v)<dot(u,u):u,v=v,u
        k=nearest(dot(u,v),dot(u,u))
        if not k:return u,v
        v=tuple(b-k*a for a,b in zip(u,v))

def logdigits(base,target,p,precision,mod):
    # order p**precision. Determine digits using modular powering to order p.
    M=p**precision; t=0; step=1
    for _ in range(precision):
        # use that target*base**(-t) has log multiple of step
        want=pow(target*pow(base,-t,mod)%mod,M//(step*p),mod)
        z=pow(base,M//p,mod)
        digit=next(d for d in range(p) if pow(z,d,mod)==want)
        t+=digit*step;step*=p
    assert pow(base,t,mod)==target%mod
    return t

def map_coeff(q,p,A):
    # map squared units via raising sufficiently far and using first-order product law
    depth=3 if p==2 else 1
    prec=A-depth if p==3 else A+1-depth
    M=p**prec; lift=prec
    div=p**(depth+lift); modulus=div*M
    v=pow(q,2*p**lift,modulus)
    assert (v-1)%div==0
    return (v-1)//div % M

def euclid_certificate(t,M,E):
    a=(0,M);b=(1,t)
    while b[1]:
        if E*(abs(a[0])+abs(a[1]))<M and E*(abs(b[0])+abs(b[1]))<M:
            assert abs(a[0]*b[1]-a[1]*b[0])==M
            return a,b
        q=a[1]//b[1]; a,b=b,(a[0]-q*b[0],a[1]-q*b[1])
    if E*(abs(a[0])+abs(a[1]))<M and E*(abs(b[0])+abs(b[1]))<M:
        assert abs(a[0]*b[1]-a[1]*b[0])==M
        return a,b
    return None

if __name__=='__main__':
    E=1<<31; n=101; ceiling=230
    for p,fixed in ((2,3),(3,2)):
        depth=vp_factorial(n,p)-(2 if p==2 else 0)
        prec=depth-2 if p==2 else depth-1
        mod=p**(depth+(p==2));M=p**prec
        stats=[]
        for q in primes(ceiling)[2:]:
            t=logdigits(fixed*fixed,q*q,p,prec,mod)
            u,v=gauss((M,0),(-t,1))
            assert abs(u[0]*v[1]-u[1]*v[0])==M
            assert dot(u,u)<=dot(v,v) and 2*abs(dot(u,v))<=dot(u,u)
            assert dot(u,u)>2*E*E
            t2=map_coeff(q,p,depth)*pow(map_coeff(fixed,p,depth),-1,M)%M
            c=euclid_certificate(t2,M,E)
            assert c is not None, (p,q,t2)
            stats.append((dot(u,u),q,max(sum(map(abs,row)) for row in c)))
        mn=min(stats)
        print(p,depth,prec,len(stats),mn, 'max margin denominator',max(x[2] for x in stats), 'M',M)
