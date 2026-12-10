"""Exact higher-order centered Laurent certificates (no LLL at replay).

Input: JSON list of {k,A,q}; q is an integer polynomial, ascending order.
Methods A and B independently reconstruct the square-root approximations,
certify the tail interval, and use disjoint modular tables and separate engines.
All interval endpoints and polynomial arithmetic are exact.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def require(condition: bool, message: str) -> None:
    """Never disable a certificate check with python -O."""
    if not condition:
        raise ValueError(message)


def trim(p: list[Q]) -> list[Q]:
    p = list(p)
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def mul(p: list[Q], q: list[Q]) -> list[Q]:
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return trim(r)


def add(p: list[Q], q: list[Q], s: int = 1) -> list[Q]:
    r = p + [Q(0)] * max(0, len(q)-len(p))
    for i, b in enumerate(q):
        r[i] += s*b
    return trim(r)


def scale(p: list[Q], c: Q) -> list[Q]:
    return [c*x for x in p]


def integer_poly(p: list[Q]) -> list[int]:
    require(all(x.denominator == 1 for x in p), "nonintegral polynomial")
    return [int(x) for x in p]


def shift(p: list[Q], u: Q, v: Q = Q(1)) -> list[Q]:
    """p(u+v*x), via binomial expansion, not series division."""
    return trim([sum((p[j]*comb(j,i)*u**(j-i)*v**i
                     for j in range(i,len(p))),Q(0)) for i in range(len(p))])


def sqrt_part(p: list[Q], lead: Q) -> list[Q]:
    """Polynomial part at infinity of sqrt(p), for specified positive lead."""
    n = (len(p)-1)//2
    require(len(p) == 2*n+1 and lead > 0 and p[-1] == lead**2,
            "wrong square-root degree or leading coefficient")
    rev = [lead]
    for i in range(1,n+1):
        rev.append((p[-1-i]-sum((rev[j]*rev[i-j] for j in range(1,i)),Q(0)))/(2*lead))
    return rev[::-1]


def product_poly(k: int, reverse: bool = False) -> list[Q]:
    f = [Q(1)]
    for i in (reversed(range(k)) if reverse else range(k)):
        f = mul(f,[Q(i),Q(1)])
    f[0] += 1
    return f


def compose_s(p: list[Q], k: int, parity: int) -> list[Q]:
    """p(T^2)/T^parity in the original coordinate a."""
    t = [Q(0)] * (2*(len(p)-1)-parity+1)
    for i, x in enumerate(p):
        if x:
            require(2*i>=parity,"negative T power")
            t[2*i-parity] = x
    return shift(t,Q(k-1),Q(2))


def centered(p: list[Q], k: int, parity: int) -> list[Q]:
    """T^parity p(a), as a polynomial in S=T^2."""
    t = [Q(0)]*parity + shift(p,Q(1-k,2),Q(1,2))
    require(not any(t[1::2]),"reflection parity failure")
    return trim(t[::2])


def v2(x: int) -> int:
    return (x & -x).bit_length()-1


def setup_a(k: int, d: int) -> tuple[int,list[int],list[Q],list[Q],list[Q]]:
    """Centered normalized series, with independently checked integrality."""
    m = k//2
    e = m%2
    n = (m+e)//2
    D = 1 if k%8 == 0 else 2**v2(factorial(k//4 if k%4 == 0 else k))
    p = [Q(1)]
    for i in range(1,m+1):
        p = mul(p,[Q(1),Q(-(2*i-1)**2)])
    p[m] += 4**m
    g = Q(D,2**m)
    s = [Q(1)]
    for i in range(1,n+d+1):
        s.append(((p[i] if i<len(p) else 0)-sum((s[j]*s[i-j] for j in range(1,i)),Q(0)))/2)
    W = [Q(0)]+scale(s[n-1::-1],g) if e else scale(s[n::-1],g)
    Y2 = [Q(0)]*e + scale(p[::-1],g*g)
    lam = [-g*s[n+j] if e or j else Q(0) for j in range(d+1)]
    z = integer_poly(compose_s(W,k,e))
    require(len(z)==m+1 and z[-1]==D,"invalid square-root polynomial")
    require(centered(scale(product_poly(k),Q(D*D)),k,2*e)==Y2,
            "centered product identity failure")
    return D,z,W,Y2,lam


def setup_b(k: int) -> tuple[int,list[int],list[Q],list[Q]]:
    """Original product polynomial and independent square-root recurrence."""
    f = product_poly(k,True)
    q = sqrt_part(f,Q(1))
    D = lcm(*(x.denominator for x in q))
    z = integer_poly(scale(q,Q(D)))
    e = (k//2)%2
    W = centered(list(map(Q,z)),k,e)
    Y2 = centered(scale(f,Q(D*D)),k,2*e)
    return D,z,W,Y2


def certify(k: int,A: int,qs: list[int],method: str) -> dict:
    """Return exact auxiliary polynomials and half-open integer tail interval."""
    require(k>=6 and k%2==0 and A>=1 and bool(qs) and qs[-1]>0,"invalid input")
    q = list(map(Q,qs))
    d = len(q)-1
    if method=="A":
        D,z,W,Y2,lam = setup_a(k,d)
        Hfull = [sum((q[i]*lam[i-j] for i in range(j,d+1)),Q(0)) for j in range(d+1)]
        raw_V = add(mul(q,W),Hfull,-1)
    else:
        D,z,W,Y2 = setup_b(k)
        raw_V = sqrt_part(mul(mul(q,q),Y2),q[-1]*W[-1])
        Hfull = add(mul(q,W),raw_V,-1)
        require(len(Hfull)<=d+1,"incorrect independent polynomial part")
    c = lcm(*(x.denominator for x in Hfull[1:]))
    M = scale(q,Q(c))
    Hfull = scale(Hfull,Q(c))
    C = Hfull[0]
    H = trim([Q(0)]+Hfull[1:])
    V = scale(raw_V,Q(c))
    require(V == add(add(mul(M,W),H,-1),[C],-1),"auxiliary identity")
    E = add(mul(V,V),mul(mul(M,M),Y2),-1)
    require(any(E) and len(E)<len(V),"zero residual or invalid degree")
    S0 = (2*A+k-1)**2
    if method=="A":
        def lower(p: list[Q]) -> Q:
            return p[-1]*S0**(len(p)-1)-sum(abs(x)*S0**i for i,x in enumerate(p[:-1]))
        den = lower(V)
        require(den>0 and lower(M)>0,"positivity bound failed")
        eps = sum(abs(x)*S0**i for i,x in enumerate(E))/den
        sign = 0
        if abs(E[-1])*S0**(len(E)-1)>sum(abs(x)*S0**i for i,x in enumerate(E[:-1])):
            sign = 1 if E[-1]>0 else -1
        low = C if sign==1 else C-eps
        high = C if sign==-1 else C+eps
        lo = low.numerator//low.denominator+1
        hi = -(-high.numerator//high.denominator)
    else:
        # Independent shifted-coefficient domination, with inclusive zero
        # endpoints unless a strict sign is certified at S0 and beyond.
        vp,mp,ep = (shift(p,Q(S0)) for p in (V,M,E))
        require(all(x>0 for x in vp) and all(x>0 for x in mp),"shifted positivity failed")
        ratios = [ep[i]/vp[i] if i<len(ep) else Q(0) for i in range(len(vp))]
        lowerr,higherr = min(ratios),max(ratios)
        low,high = C+lowerr,C+higherr
        lower_strict = lowerr<0 or (ep[0]>0 and all(x>=0 for x in ep))
        upper_strict = higherr>0 or (ep[0]<0 and all(x<=0 for x in ep))
        lo = low.numerator//low.denominator+1 if lower_strict else -(-low.numerator//low.denominator)
        hi = -(-high.numerator//high.denominator) if upper_strict else high.numerator//high.denominator+1
    # An empty interval is represented by count zero, even if hi<lo.
    count = max(0,hi-lo)
    Mi,Hi = integer_poly(M),integer_poly(H)
    canonical = [D,z,Mi,Hi,str(C),[str(x) for x in V],[str(x) for x in E]]
    digest = hashlib.sha256(json.dumps(canonical,separators=(',',':')).encode()).hexdigest()
    return dict(D=D,z=z,M=Mi,H=Hi,C=C,V=V,E=E,lo=lo,hi=hi,count=count,digest=digest)


def prime(p: int) -> bool:
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def horner(p: list[int], a: int, mod: int) -> int:
    v = 0
    for c in reversed(p):
        v = (v*a+c)%mod
    return v


def masks(k: int,data: dict,method: str,primes: list[int]) -> tuple[list[tuple[int,str]],list[tuple[int,str]]]:
    """Exact modular projections; both roots of every square are included."""
    D,z,M,H = (data[key] for key in ('D','z','M','H'))
    e = (k//2)%2
    f = integer_poly(product_poly(k,True)) if method=="B" else []
    starts,tails = [],[]
    for p in primes:
        zz,mm,hh,ff = ([v%p for v in poly] for poly in (z,M,H,f))
        if method=="A":
            roots = [[] for _ in range(p)]
            for y in range(p):
                roots[y*y%p].append(y)
        else:
            roots = [[] for _ in range(p)]
            sq = 0
            for y in range((p+1)//2):
                roots[sq] = [y,p-y] if y else [0]
                sq = (sq+2*y+1)%p
        sm,tm = bytearray(p),bytearray(p)
        for a in range(p):
            if method=="A":
                val = 1
                for i in range(k):
                    val = val*(a+i)%p
                    if val==0:
                        break
                val = (val+1)%p
            else:
                val = horner(ff,a,p)
            if not roots[val]:
                continue
            sm[(a-1)%p] = 1
            if data['count']:
                T = (2*a+k-1)%p
                S = T*T%p
                za = horner(zz,a,p)
                ma = horner(mm,S,p)*pow(T,e,p)%p
                ha = horner(hh,S,p)
                for y in roots[val]:
                    tm[(ma*(za-D*y)-ha-data['lo'])%p] = 1
        starts.append((p,''.join(map(str,sm))))
        if data['count']:
            tails.append((p,''.join(map(str,tm))))
    return starts,tails


def scan(first: int,count: int,tables: list[tuple[int,str]],engine: Path) -> tuple[list[int],str]:
    require(0<=count<2**63,"unsupported finite interval")
    digest = hashlib.sha256(''.join(f'{p} {s}\n' for p,s in sorted(tables)).encode()).hexdigest()
    if count==0:
        return [],digest
    require(bool(tables),"missing mask tables")
    ordered = sorted(tables,key=lambda r:(Q(r[1].count('1'),r[0]),r[0]))
    payload = f'{count} {len(ordered)}\n'+''.join(f'{p} {s}\n' for p,s in ordered)
    run = subprocess.run([str(engine.resolve())],input=payload,text=True,capture_output=True,check=True)
    offsets = [int(x) for x in run.stdout.splitlines()]
    require(offsets==sorted(set(offsets)) and all(0<=x<count for x in offsets),"bad offset list")
    require(run.stderr.strip()==f'covered {count} positions, {len(offsets)} survivors',"incomplete scan")
    require(all(s[x%p]=='1' for x in offsets for p,s in tables),"bad survivor")
    return [first+x for x in offsets],digest


def run_one(row: dict,method: str,engine: Path) -> dict:
    k,A,qs = int(row['k']),int(row['A']),list(map(int,row['q']))
    data = certify(k,A,qs,method)
    p = 2*k+1 if method=="A" else 1000+2*k+1
    primes = []
    while len(primes)<72:
        if prime(p):
            primes.append(p)
        p += 1
    tables = masks(k,data,method,primes)
    starts,sh = scan(1,A-1,tables[0],engine)
    tails,th = scan(data['lo'],data['count'],tables[1],engine)
    if tails:
        extra=[]
        # Disjoint from the other method's chosen prime interval.
        p = 5000+2*k if method=="A" else 8000+2*k
        while len(extra)<72:
            if prime(p):
                extra.append(p)
            p+=1
        more=masks(k,data,method,extra)[1]
        tails=[x for x in tails if all(s[(x-data['lo'])%p]=='1' for p,s in more)]
        th=hashlib.sha256(''.join(f'{p} {s}\n' for p,s in sorted(tables[1]+more)).encode()).hexdigest()
        primes_tail=primes+extra
    else:
        primes_tail=primes if data['count'] else []
    solutions=[]
    for a in starts:
        f=prod(range(a,a+k))+1
        y=isqrt(f)
        if y*y==f:
            solutions.append([a,y])
    return dict(k=k,A=A,degree=len(qs)-1,D=data['D'],tail_first=str(data['lo']),tail_count=data['count'],
                algebra_sha256=data['digest'],start_sha256=sh,tail_sha256=th,
                start_primes=primes,tail_primes=primes_tail,start_survivors=starts,
                tail_survivors=list(map(str,tails)),solutions=solutions,complete=not tails)


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('--method',choices=['A','B'],required=True)
    parser.add_argument('--engine',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    rows=json.loads(args.input.read_text())
    require(isinstance(rows,list) and not args.output.exists(),"input or output error")
    result=[]
    for row in rows:
        answer=run_one(row,args.method,args.engine)
        result.append(answer)
        print(args.method,answer['k'],answer['A'],answer['tail_count'],answer['complete'],answer['solutions'],flush=True)
    with args.output.open('x') as out:
        json.dump(result,out,indent=2)
        out.write('\n')
    if any(not x['complete'] for x in result):
        raise SystemExit(1)

if __name__=='__main__':
    main()
