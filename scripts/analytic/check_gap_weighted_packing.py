#!/usr/bin/env python3
"""Finite diagnostics for the Brown counting continuation; standard library only.

Exact integer/rational checks except the explicitly numerical sine diagnostics.
These are author-run checks, not independent mathematical review or a Brown search.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, cos, factorial, gcd, isclose, isqrt, pi, sin
from random import Random
import json


def rank_check(points, weights):
    k = len(weights)
    prefix = [sum(weights[:r]) for r in range(1, k)]
    cuts = [a * (1-a) for a in prefix]
    assert sum(weights) == 1 and all(a >= 0 for a in weights)
    direct_total = Q(0)
    for i in range(len(points)-k+1):
        direct = sum(weights[a]*weights[b]*(points[i+b]-points[i+a])
                     for a,b in combinations(range(k),2))
        gap = sum(cuts[r-1]*(points[i+r]-points[i+r-1])
                  for r in range(1,k))
        assert direct == gap
        direct_total += direct
    if points:
        assert direct_total <= sum(cuts)*(points[-1]-points[0])


def check_rank():
    exhaustive = 0
    for k in range(2,5):
        for w in product(range(1,4), repeat=k):
            weights = [Q(a,sum(w)) for a in w]
            for m in range(1,k+3):
                for gaps in product((1,3), repeat=m-1):
                    pts = [0]
                    for g in gaps:
                        pts.append(pts[-1]+g)
                    rank_check(pts,weights)
                    exhaustive += 1
    rng = Random(20261211)
    layered = 0
    for _ in range(1000):
        m,k = rng.randint(2,20),rng.randint(2,20)
        pts = [0]
        for _ in range(m-1):
            pts.append(pts[-1]+rng.randint(1,5))
        w = [rng.randint(1,20) for _ in range(k)]
        weights = [Q(a,sum(w)) for a in w]
        rank_check(pts,weights)
        # Synthetic rows with a shared coordinate, signed residual coordinates,
        # and zero padding. Determine a valid pair-distance envelope directly.
        rows = [(5,)+tuple(rng.choice((-1,0,1))*rng.randint(1,3)
                           for _ in range(4)) for _ in pts]
        def ip(a,b):
            return sum(x*y for x,y in zip(a,b))
        W = 25
        M = max(ip(row,row) for row in rows)
        L = max([Q(1)]+[Q(ip(rows[i],rows[j]),pts[j]-pts[i])
                        for i,j in combinations(range(m),2)])
        D = W-M*sum(a*a for a in weights)
        if D>0:
            S = sum((a:=sum(weights[:r]))*(1-a) for r in range(1,k))
            assert m <= k-1+2*L*S*(pts[-1]-pts[0])/D
            layered += 1
    for k in range(2,513):
        w = [(cos((r-1)*pi/k)-cos(r*pi/k))/2 for r in range(1,k+1)]
        S = sum(sin(r*pi/k)**2/4 for r in range(1,k))
        assert isclose(sum(w),1,rel_tol=1e-12)
        assert isclose(S,k/8,rel_tol=1e-12)
        assert isclose(sum(x*x for x in w),k/2*sin(pi/(2*k))**2,rel_tol=1e-12)
    return {"exhaustive_exact_rank_cases":exhaustive,"random_exact_rank_cases":1000,
            "positive_denominator_layered_cases":layered,
            "numerical_sine_identity_k_range":[2,512]}


def vp(a,p):
    assert a != 0
    a,e=abs(a),0
    while a%p==0:
        a//=p
        e+=1
    return e


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def pell_min(D):
    a0=isqrt(D)
    assert a0*a0!=D
    m,d,a=0,1,a0
    h,hprev,k,kprev=a,1,1,0
    steps=1
    while h*h-D*k*k!=1:
        m=d*a-m
        d=(D-m*m)//d
        a=(a0+m)//d
        h,hprev=a*h+hprev,h
        k,kprev=a*k+kprev,k
        steps+=1
        assert steps<100000
    return h,k


def pell_check():
    cases=0
    for n in range(4,13):
        T=factorial(n)
        t=T//2
        for q in (13,17,19,23,29,31,53,97,127,251):
            F=t*t*q*q+2*t
            A=t*q*q+1
            assert A*A-F*q*q==1 and gcd(F,q)==1
            assert F==T*(1+T*q*q//4) and gcd(T,F//T)==1
            for p in primes(n):
                assert vp(F,p)==vp(T,p)
            # Direct integer bracket plus independently computed continued fraction.
            for y in range(1,q):
                z=t*q*y
                assert z*z<F*y*y+1<(z+1)**2
                r=isqrt(F*y*y+1)
                assert r*r!=F*y*y+1
            assert pell_min(F)==(A,q)
            cases+=1
    actual=[]
    for n in range(4,13):
        F=factorial(n)
        D,s=1,1
        for p in primes(n):
            e=vp(F,p)
            D*=p**(e%2)
            s*=p**(e//2)
        assert D*s*s==F
        A,B=pell_min(F)
        x,y=pell_min(D)
        u,v=x,y
        j=1
        while v%s:
            u,v=u*x+D*v*y,u*y+v*x
            j+=1
            assert j<10000
        assert (u,v//s)==(A,B)
        internal=gcd(B,F)==1
        assert not internal or B==1 or B>n
        for p in primes(31):
            # Scalar first-return test modulo p, not a class-number computation.
            a,b=A%p,B%p
            u,v=a,b
            r=1
            while v:
                u,v=(u*a+F*v*b)%p,(u*b+v*a)%p
                r+=1
                assert r<=p*p
            assert (r==1)==(B%p==0)
            if F%p==0:
                assert r==(1 if B%p==0 else p)
        actual.append({"n":n,"base_return":j,"coefficient_bits":B.bit_length(),
                       "coefficient":str(B) if B.bit_length()<50 else None,
                       "internal_compatible":internal,"brown":B==1,
                       "external_divisors_through_31":[p for p in primes(31) if p>n and B%p==0]})
    return {"engineered_exact_cases":cases,"actual_factorials_4_through_12":actual}


def polynomial_check():
    records=0
    for name,mult in (("X(X-1)(X-2)(X^2+1)",1),("X^2(X-1)(X^2+1)",2)):
        def f(x):
            return x**mult*(x-1)*(x*x+1)*(x-2 if mult==1 else 1)
        for p in (7,11,13,17,19,23,29,31):
            roots={r:mult if r==0 else 1 for r in range(p) if f(r)%p==0}
            dp=sum(roots.values())
            assert dp==(5 if p%4==1 else 3)
            for e in (1,2,3):
                mod=p**e
                residues=[r for r in range(mod) if f(r)%mod==0]
                xs=[residues[j%len(residues)]+mod*(j//len(residues)+1)
                    for j in range(12)]
                groups={r:sum(x%p==r for x in xs) for r in roots}
                actual=sum(vp(b-a,p) for a,b in combinations(xs,2))
                bound=Q(e,2)*sum(Q(k*(k-1),roots[r]) for r,k in groups.items())
                assert actual>=bound>=Q(e,2)*(Q(len(xs)**2,dp)-len(xs))
                records+=1
    return {"exact_local_vandermonde_cases":records,"polynomials":["split-linear plus quadratic","repeated-linear plus quadratic"]}


if __name__=='__main__':
    c=__import__('math').log(2)+__import__('math').log(3)/2
    print(json.dumps({"rank":check_rank(),"pell":pell_check(),"polynomial":polynomial_check(),
                      "numerical_leading_coefficient":pi*pi/(12*c*c),
                      "scope":"Finite author diagnostics; not a new Brown search or independent referee pass."},indent=2,sort_keys=True))
