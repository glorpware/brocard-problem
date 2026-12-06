"""Independent valuation and finite-field reconstruction of the signed prime-power-shift atlas."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
from math import isqrt
import csv

BASES=(2,3,5,7,11,13)
A=256


def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))


@lru_cache(maxsize=None)
def modes(v):
    return tuple([4]*(v%4==0)+[d for d in range(3,v+1,2) if v%d==0 and prime(d)])


@lru_cache(maxsize=None)
def witnesses(d):
    j=(3500//d)+1; result=[]
    while len(result)<8:
        p=j*d+1
        if prime(p):result.append(p)
        j+=1
    return result


@lru_cache(maxsize=None)
def residues(q,a,p):return pow(q,a,p)


def root(x,d):
    lo=1;hi=1<<((x.bit_length()+d-1)//d)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**d<=x:lo=m
        else:hi=m-1
    return lo


def main():
    hits=[]; count=0
    all_degrees=[d for d in range(3,1025) if d==4 or prime(d)]
    for q in BASES:
        powers=[q**j for j in range(A+1)]
        f=1
        for n in range(13*(A+1)+1):
            if n>1:f*=n
            z=n;v=0
            while z:z//=q;v+=z
            if v>A:break
            @lru_cache(maxsize=None)
            def factorial_residue(p):return f%p
            for a in range(max(1,v),A+1):
                for sign in (-1,1):
                    y=f+sign*powers[a]; magnitude=abs(y); count+=1
                    if magnitude<8:continue
                    w=v
                    if v==a:
                        t=magnitude//powers[a]
                        while t%q==0:t//=q; w+=1
                    if not w:
                        assert magnitude.bit_length()<=1025
                        ds=(d for d in all_degrees if d<magnitude.bit_length())
                    else:ds=modes(w)
                    possible=False
                    for d in ds:
                        if y<0 and d%2==0:continue
                        for r in witnesses(d):
                            u=(factorial_residue(r)+sign*residues(q,a,r))%r
                            if u and pow(u,(r-1)//d,r)!=1:break
                        else:
                            b=root(magnitude,d)
                            if b**d==magnitude:possible=True;break
                    if not possible:continue
                    for k in range(3,min(w+1,magnitude.bit_length()) if w else magnitude.bit_length()):
                        if (w and w%k) or (y<0 and k%2==0):continue
                        b=root(magnitude,k)
                        if b**k==magnitude:
                            hits.append((q,a,sign,n,b if y>0 else -b,k))
                            if k%2==0:hits.append((q,a,sign,n,-b,k))
            factorial_residue.cache_clear()
    with Path(__file__).with_name('solutions.csv').open(newline='') as fp:
        original=[tuple(map(int,row.values())) for row in csv.DictReader(fp)]
    assert sorted(hits)==sorted(original)
    assert count==2344334 and len(hits)==19
    print('Independent modular atlas:',count,'targets,',len(hits),'signed hits;',dict(Counter(r[0] for r in hits)))


if __name__=='__main__':main()
