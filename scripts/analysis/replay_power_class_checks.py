from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
import json

def mul(a,b,k):
    out=[Q(0)]*(k+1)
    for i,x in enumerate(a[:k+1]):
        for j,y in enumerate(b[:k+1-i]):
            out[i+j]+=x*y
    return out

def expansion(A,e,r,k):
    out=[Q(1)]
    for a,h in zip(A,e):
        c=[Q(1)]
        for j in range(1,k+1): c.append(c[-1]*(Q(h,r)-j+1)/(a*j))
        out=mul(out,c,k)
    return out

def root(n,r):
    if n<2:return n
    if r==2:return isqrt(n)
    lo=0;hi=1<<((n.bit_length()+r-1)//r)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**r<=n:lo=m
        else:hi=m
    return hi if hi**r<=n else lo

def ispower(n,r):return root(n,r)**r==n

def odd_factors(n):
    p=2;out=set()
    while p*p<=n:
        while n%p==0:n//=p;out^={p}
        p+=1
    if n>1:out.add(n)
    return out

def rank(rows):
    piv={}
    for row in rows:
        row=set(row)
        while row:
            h=max(row)
            if h not in piv:piv[h]=row;break
            row^=piv[h]
    return len(piv)

counts={};maxbits=0
for r in (2,3,4):
    cnt=pc=0
    for L in (6,12,24,36):
        for t in (2,3,4):
            for A in combinations([a for a in range(1,L+1) if L%a==0],t):
                for e in product(range(1,r), repeat=t):
                    k=sum(e)
                    if k%r:continue
                    b=expansion(A,e,r,k)
                    assert all((z*(r*r*L)**j).denominator==1 and abs(z)<=comb(k+j-1,k-1) for j,z in enumerate(b))
                    assert any(b[k//r+1:])
                    cnt+=1
                    if not ispower(prod(a**h for a,h in zip(A,e)),r):continue
                    F=4*(4*r*r*L)**k+1
                    P=prod((1+F*a)**h for a,h in zip(A,e))
                    assert not ispower(P,r)
                    pc+=1;maxbits=max(maxbits,P.bit_length())
    counts[r]=[cnt,pc]
print('old coefficient counts:',counts,'max bits:',maxbits,flush=True)
for N,H in ((100,8),(1000,25),(10000,80),(100000,250)):
    rows=[odd_factors(v) for v in range(N+1,N+H+1)]
    L=prod(range(N+1,N+H+1));F=factorial(N)
    smooth=0
    for n in range(N+1,N+H+1):
        y=n
        for p in range(2,H+1):
            while y%p==0:y//=p
        smooth+=y==1
    print('old rank',N,H,rank(rows),'smooth',smooth,'bits',F.bit_length(),(4*(16*L)**(H+1)).bit_length(), 'cutoff passes', F>4*(16*L)**(H+1),flush=True)
