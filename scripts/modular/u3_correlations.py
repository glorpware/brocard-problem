"""Exact local CRT correlation for U2.11 lower witnesses, not a prime-pair theorem."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json, subprocess, sys
from sympy import factorint, isprime

def factors(x):
    n=abs(x)
    fs={int(q):int(e) for q,e in factorint(n).items()}
    alt=list(map(int,subprocess.check_output(['factor',str(n)],text=True).split(':')[1].split()))
    if sorted(q for q,e in fs.items() for _ in range(e))!=alt or prod(q**e for q,e in fs.items())!=n: raise ValueError('factor methods')
    if not all(q<2**64 and isprime(q) for q in fs): raise ValueError('outside deterministic prime range')
    return fs

def chi(x,q):
    x%=q
    if not x:return 0
    return 1 if pow(x,(q-1)//2,q)==1 else -1

def form(x):
    sf={q for q,e in factors(x).items() if e%2}
    return ((-1 if x<0 else 1)*(-1)**sum(q%4==3 for q in sf),sf)

def local(q,d,u,v):
    if d%q==0:return F(1 if u==v else 0)
    if not u and not v:return F(1)
    if u and v:return F(-1,q-2)
    return F(-chi(-d if u else d,q),q-2)

def check_local(q,d):
    if q>1000:return
    vals=[(chi(x,q),chi(x+d,q)) for x in range(q) if x%q and (x+d)%q]
    for u,v in product(range(2),repeat=2):
        direct=F(sum(a**u*b**v for a,b in vals),len(vals))
        if direct!=local(q,d,u,v):raise ValueError((q,d,u,v))

def pair(r,s,forms):
    if (r-s)%2:return None
    a,b,c,d=(*forms[r],*forms[s]);qs=set.union(*(f[1] for f in (a,b,c,d)));shift=2*(s-r)
    for q in qs:check_local(q,shift)
    ans=F(0)
    for bits in product(range(2),repeat=4):
        sign=(-1)**sum(bits)*prod(f[0]**e for f,e in zip((a,b,c,d),bits))
        term=F(sign)
        for q in qs:
            u=(bits[0]*(q in a[1])+bits[1]*(q in b[1]))%2
            v=(bits[2]*(q in c[1])+bits[3]*(q in d[1]))%2
            term*=local(q,shift,u,v)
        ans+=term
    ans/=16
    if not 0<=ans<=1:raise ValueError('not probability')
    # Direct CRT residue enumeration where the product is tractable.
    m=prod(qs)
    if m<=100000:
        count=total=0
        for x in range(m):
            if any(x%q==0 or (x+shift)%q==0 for q in qs):continue
            total+=1
            signs=[f[0]*prod(chi(x+(shift if k>=2 else 0),q) for q in f[1]) for k,f in enumerate((a,b,c,d))]
            count+=signs==[-1]*4
        if F(count,total)!=ans:raise ValueError('CRT disagreement')
    if r>=3 and s-r<=r and abs(ans-F(1,16))>F(15,16*(r-1)):raise ValueError('bound')
    return ans

def main(R):
    L=1;forms={};rows=[]
    for r in range(1,R+1):
        L*=2*r-1
        if r>=2:forms[r]=(form(L*(L-2**r)),form(L*(L+2**r)))
    for r in forms:
        for s in range(r+2,R+1,2):
            q=pair(r,s,forms)
            rows.append([r,s,str(q),float(q)])
    return {'radius_max':R,'pair_count':len(rows),'rows':rows}
if __name__=='__main__':print(json.dumps(main(int(sys.argv[1]) if len(sys.argv)>1 else 16),indent=2))
