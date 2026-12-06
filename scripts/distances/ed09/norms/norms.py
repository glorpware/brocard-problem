"""All positive definite representations and all positive Pell orbits, |d| dividing 210."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
DIVISORS = [d for d in range(1,211) if 210 % d == 0]
SMALL = 1000

@lru_cache(maxsize=None)
def prime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    return all(x % r for r in range(3,isqrt(x)+1,2))


def inert(q,d):
    return q > 2 and prime(q) and pow(d % q,(q-1)//2,q)==q-1


def local_candidates(d):
    small_inert=[q for q in range(3,SMALL+1,2) if inert(q,d)]
    exact=[]
    for n in range(SMALL):
        allowed=True
        for q in small_inert:
            if q>n: break
            v=0; z=n
            while z: z//=q; v+=z
            if v%2:
                allowed=False
                break
        if allowed: exact.append(n)
    Q=4*abs(d)
    witness=small_inert[0]
    assert gcd(witness,Q)==1
    chain=[]
    n=SMALL
    while n<100*Q*Q:
        q=n if n%2 else n-1
        while not inert(q,d): q-=2
        assert n<2*q
        chain.append((d,n,q,2*q-1))
        n=2*q
    return exact,chain


@lru_cache(maxsize=None)
def roots(d,q,a):
    mod=1; rs=[0]
    for step in range(a):
        newmod=mod*q
        rs=[r+j*mod for r in rs for j in range(q) if ((r+j*mod)**2-d)%newmod==0]
        mod=newmod
        if not rs: break
    return rs


def residue_classes(d, remaining):
    mod=1; rs=[0]
    for q,a in remaining:
        if not a: continue
        rr=roots(d,q,a)
        if not rr: return ()
        block=q**a
        inv=pow(mod,-1,block)
        rs=[x+mod*(((r-x)*inv)%block) for x in rs for r in rr]
        mod*=block
    return rs


def pell_unit(d):
    # Here d lies in an explicitly bounded list. The first positive y gives the least unit >1.
    y=1
    while True:
        x=isqrt(1+d*y*y)
        if x*x==1+d*y*y: return x,y
        y+=1


def reduced_basis(z,M,dabs):
    u,v=(M,0),(z,1)
    def norm(w): return w[0]**2+dabs*w[1]**2
    while True:
        if norm(v)<norm(u): u,v=v,u
        uv=u[0]*v[0]+dabs*u[1]*v[1]; uu=norm(u)
        if 2*abs(uv)<=uu: return u,v,uu
        l=(2*uv+uu)//(2*uu)
        v=(v[0]-l*u[0],v[1]-l*u[1])


def solve_primitive(d,M,z,unit):
    u,v,A=reduced_basis(z,M,abs(d))
    nbound=(2*unit[0]**2 if d>0 else 1)*M
    bound=isqrt((nbound*A)//(abs(d)*M*M))
    # Enumerate a*u+b*v by determinant, then solve its norm equation for a exactly.
    c2=u[0]**2-d*u[1]**2
    assert c2
    cross=u[0]*v[0]-d*u[1]*v[1]
    vv=v[0]**2-d*v[1]**2
    for b in range(-bound,bound+1):
        c1=2*b*cross; c0=b*b*vv-M
        disc=c1*c1-4*c2*c0
        if disc<0: continue
        w=isqrt(disc)
        if w*w!=disc: continue
        for num in {-c1-w,-c1+w}:
            if num%(2*c2): continue
            a=num//(2*c2)
            x=a*u[0]+b*v[0]; y=a*u[1]+b*v[1]
            if x<=0 or y<0 or gcd(x,y)!=1: continue
            if d>0 and unit[0]*y>=unit[1]*x: continue
            if d<0 and not y: continue
            assert x*x-d*y*y==M
            yield x,y


def representations(n,d):
    f=factorial(n)
    fac=[]
    for q in range(2,n+1):
        if not prime(q): continue
        v=0; t=n
        while t: t//=q; v+=t
        fac.append((q,v))
    unit=pell_unit(d) if d>0 else (0,0)
    pairs=set()
    for exps in product(*(range(v//2+1) for q,v in fac)):
        g=1; reduced=[]
        for a,(q,v) in zip(exps,fac):
            g*=q**a
            if v>2*a: reduced.append((q,v-2*a))
        M=f//(g*g)
        for z in residue_classes(d,reduced):
            for x,y in solve_primitive(d,M,z,unit):
                if d>0 or g*x>=2:
                    pairs.add((g*x,g*y))
    return sorted(pairs)


def export(name, rows, write):
    file=HERE/name
    rows=[list(map(str,row)) for row in rows]
    if write:
        with file.open('w',newline='') as h: csv.writer(h).writerows(rows)
    with file.open(newline='') as h: assert list(csv.reader(h))==rows,name


def main(write):
    chains=[('d','coverage_start','inert_prime','coverage_end')]
    out=[('d','n','x','t','kind')]
    summary=[('d','unit_u','unit_v','local_max','realized_indices','representations_or_orbits')]
    for d in sorted([-x for x in DIVISORS]+[x for x in DIVISORS if x>1]):
        admiss,chain=local_candidates(d); chains.extend(chain)
        realized=[]; count=0
        for n in admiss:
            hits=representations(n,d)
            if hits: realized.append(n)
            count+=len(hits)
            for x,y in hits:
                out.append((d,n,x,y,'orbit seed' if d>0 else 'finite'))
        unit=pell_unit(d) if d>0 else ('','')
        summary.append((d,*unit,max(admiss),' '.join(map(str,realized)),count))
    export('coverage.csv',chains,write);export('square_classes.csv',summary,write)
    export('representations.csv',out,write)
    print('Finite pairs:',sum(r[-1]=='finite' for r in out),
          'Pell seeds:',sum(r[-1]=='orbit seed' for r in out),'Coverage intervals:',len(chains)-1)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__); parser.add_argument('--write',action='store_true')
    main(parser.parse_args().write)
