"""Check the integer half-width eight band about the center for every odd prime."""
import argparse
import csv
from math import factorial
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def prime_factors(v):
    if v < 1:
        raise ValueError("positive input required")
    result=[]
    q=2
    while q*q<=v:
        if v%q==0:
            result.append(q)
            while v%q==0:
                v//=q
        q+=1 if q==2 else 2
    if v>1:
        result.append(v)
    return result


def mod_u(n,q,M):
    a=1
    for j in range(1,n+1):
        if j!=q:
            a=a*j%M
    return a


def sign_roots(n,q):
    m2=q*q
    u=mod_u(n,q,m2)
    for sign in (-1,1):
        if (u+sign)%m2:
            continue
        exponent=3
        while (mod_u(n,q,q**exponent)+sign)%q**exponent==0:
            exponent+=1
        yield sign,exponent


def witness(n,q,s,d):
    for ell in range(2,202):
        if prime_factors(ell)!=[ell]:
            continue
        fmod=0 if ell<=n else factorial(n)%ell
        if (fmod+s*q)%ell not in {pow(i,d,ell) for i in range(ell)}:
            return ell
    if n<20:
        from math import isqrt
        z=factorial(n)+s*q
        for x in range(2,isqrt(z)+1):
            if x**d==z:
                return f'{x}^{d}'
    raise ArithmeticError((n,q,s,d))


def build():
    off=[]
    hits=[]
    numerator=1
    for t in range(1,9):
        numerator*=2*t-1
        for sig in (1,-1):
            value=abs(numerator*numerator-sig*4**t)
            for q in prime_factors(value):
                if q<=2*t or (1 if q%4==3 else -1)!=sig:
                    continue
                for offset in (-t,t):
                    n=(3*q-1)//2+offset
                    sign=1 if mod_u(n,q,q)==q-1 else -1
                    assert (mod_u(n,q,q)+sign)%q==0
                    lifts=list(sign_roots(n,q))
                    obs=[]
                    for s,v in lifts:
                        assert s==sign
                        for d in range(3,v+1):
                            if v%d==0:
                                cert=witness(n,q,s,d)
                                obs.append(str(cert))
                                if isinstance(cert,str):
                                    hits.append((n,s*q,cert))
                    off.append((t,offset,q,n,sign,','.join(str(v) for _,v in lifts),','.join(obs)))
    return off,hits


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    off,hits=build()
    records=[('distance','signed_offset','prime','index','shift_sign','valuation_if_ge3','witness_or_power'),*off]
    path=ROOT/'offsets.csv'
    if args.write:
        with path.open('w',newline='') as out:
            csv.writer(out,lineterminator='\n').writerows(records)
    with path.open(newline='') as out:
        assert list(csv.reader(out))==[[str(x) for x in row] for row in records]
    assert hits==[(5,5,'5^3')],hits
    print(len(off),'off-center candidate index/prime pairs;',len(hits),'actual hit:',hits)
    for q in (3,11,31,47):
        n=(3*q-1)//2
        hits=list(sign_roots(n,q))
        assert len(hits)==1 and hits[0][1]==3
        sign,_=hits[0]
        print('center',q,n,sign*q,witness(n,q,sign,3))


if __name__=='__main__':
    main()
