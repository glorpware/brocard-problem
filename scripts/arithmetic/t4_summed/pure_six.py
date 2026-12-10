"""Finite pure-member test, independent of the analytic height reduction."""
import argparse
import json
from math import gcd, isqrt, prod

def prime_list(n, audit):
    if audit:
        return [p for p in range(5,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
    sieve=bytearray(b'\x01')*(n+1); sieve[0:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if sieve[p]:sieve[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(5,n+1) if sieve[p]]

def valfact(n,p):
    s=0
    while n:
        n//=p;s+=n
    return s

def direct(y,ps):
    supp=[]
    for p in ps:
        if y%p==0:
            supp.append(p)
            if len(supp)>4:return None
            while y%p==0:y//=p
            if y==1:return supp
    return supp if y==1 else None

def radical(y,ps,P):
    g=gcd(y,P)
    supp=[p for p in ps if g%p==0]
    if len(supp)>4 or pow(g,y.bit_length(),y)!=0:return None
    return supp

def run(audit):
    ps=prime_list(439,audit);P=prod(ps)
    assert len(ps)==83 # primes <=439 excluding 2,3
    # Positive control at the genuine n=7 pair and an unsmooth negative control.
    rec=(lambda y:radical(y,ps,P)) if audit else (lambda y:direct(y,ps))
    assert rec(35)==[5,7] and rec(443) is None
    hits=[];total=smooth=0
    I=range(valfact(101,2)-2,800);J=range(valfact(101,3),500)
    iterator=((i,j) for j in J for i in I) if audit else ((i,j) for i in I for j in J)
    powers3=[3**j for j in range(500)]
    for i,j in iterator:
        x=powers3[j]<<i
        for y in (x-1,x+1):
            total+=1
            supp=rec(y)
            if supp is not None:
                smooth+=1
                n=max([101]+supp)
                if i>=valfact(n,2)-2 and j>=valfact(n,3):hits.append([n,i,j,y-x,supp])
    print(json.dumps({'method':'radical' if audit else 'division','prime_ceiling':439,'i_min':I.start,'i_max':799,'j_min':J.start,'j_max':499,'sign_cases':total,'smooth_at_most_four':smooth,'eligible':hits},sort_keys=True))
    if hits:raise SystemExit(1)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--audit',action='store_true');run(ap.parse_args().audit)
