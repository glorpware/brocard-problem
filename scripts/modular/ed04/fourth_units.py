"""Extra binary rows from fourth powers at the primes inside the upper factor."""
import argparse
import csv
from math import gcd, isqrt, prod
from pathlib import Path
from orientation import candidates,update_powers


def linear_filter(exp,N,cols,vecs):
    rows=[]
    for p,e in exp.items():
        if p==2 or e%2: continue
        bit=(1<<cols.index(p)) if e%4==2 else 0
        A=(-N//p**e)%p
        if p%4==3:
            if bit and pow(A,(p-1)//2,p)!=1: rows.append(bit)
            continue
        off=sum(1<<j for j,q in enumerate(cols) if p!=q and pow(q,(p-1)//2,p)==p-1)
        quarter=pow(A,(p-1)//4,p)
        if bit:
            if quarter not in (1,p-1): rows.extend((bit,off))
            else: rows.append(off ^ (bit if quarter==p-1 else 0))
        elif quarter!=p-1:
            rows.append(off)
    return [v for v in vecs if all((v&r).bit_count()%2==0 for r in rows)]


def orientations(N,exp,c,given_bits):
    """Direct orientation alternatives (also independent of the derived extra linear rows)."""
    for even in (False,True):
        inside,outside,optional={},{},{}
        for p,e in exp.items():
            chosen=p in given_bits
            can_in=not e%2 and bool((e//2)%2)==chosen
            can_out=not chosen
            coeff=c//p if chosen else c
            A=(-N//p**e)
            if p==2:
                can_in &= even and ((A-coeff*coeff)%2**min(4,e)==0)
                can_out &= not even and e>=3
            else:
                if can_in:
                    can_in=pow(A*pow(coeff,-2,p)%p,(p-1)//gcd(p-1,4),p)==1
                if can_out and p%4==1: can_out=pow(c,(p-1)//2,p)==1
            if not can_in and not can_out: break
            if can_in and can_out: optional[p]=e
            elif can_in: inside[p]=e
            else: outside[p]=e
        else:
            yield inside,outside,optional


def coarse_crt(N,c,inside,outside,optional):
    lo=max(2,1<<((N.bit_length()-1)//4))
    hi=2*(1<<((N.bit_length()-1)//4))
    H=prod(p**(e//2) for p,e in inside.items())
    cap=H*prod(p**(e//2) for p,e in optional.items())
    if cap<lo or H>hi: return False
    x,M=0,H
    for p,e in outside.items():
        if p%4==3:
            r,m=(1 if pow(c,(p-1)//2,p)==1 else -1),p**e
        elif p==2:
            r,m=(1 if c%4==1 else -1),2**(e-1)
        else: continue
        x+=M*((r-x)*pow(M,-1,m)%m)
        M*=m
        assert x%m==r%m
    return lo+(x-lo)%M<=hi


def run(prior,output):
    with prior.open(newline='') as f:
        rank_rows=list(csv.DictReader(f))
    exp={2:1,3:1};N=6;blocks=[1,6,1,1]
    with output.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('n','old_nullity','new_nullity','new_classes','size_after_new_rows',
                    'fourth_unit_and_crt','actual_quartic'))
        for record in rank_rows:
            n=int(record['n'])
            if n>4:
                N*=n
                update_powers(exp,n,blocks)
            dim=int(record['all_nullity'])
            cols=[q for q,e in exp.items() if e%4==2] if dim else []
            rows=[p for p,e in exp.items() if e%2 and p%4==1] if dim else []
            choices=candidates(cols,rows) if dim else [0]
            assert len(choices)==2**dim
            kept=linear_filter(exp,N,cols,choices) if dim else [0]
            assert len(kept).bit_count()==1
            if n<=150:
                for v in choices:
                    used={q for i,q in enumerate(cols) if v>>i&1}
                    c=prod(used)
                    # Check the odd-prime local alternatives directly in F_p.
                    valid=True
                    for p,e in exp.items():
                        if p==2 or e%2:continue
                        A=(-N//p**e)%p
                        u=c//p if p in used else c
                        assigned=(bool(e%4==2)==bool(p in used)) and any((u*u*pow(s,4,p)-A)%p==0 for s in range(1,p))
                        unassigned=p not in used and any((pow(c*s*s,2,p)-1)%p==0 for s in range(1,p))
                        if not (assigned or unassigned):valid=False;break
                    assert valid==(v in kept),(n,v)
            size=crt=0
            for v in kept:
                used={q for i,q in enumerate(cols) if v>>i&1}
                c=prod(used)
                low=prod(q**exp[q] for q in used)
                cap=low*blocks[0]
                if low*(low-1)>N or cap*(cap-1)<N:continue
                size+=1
                if any(coarse_crt(N,c,*h) for h in orientations(N,exp,c,used)):crt+=1
            t=isqrt(isqrt(N))+1
            actual=int(t*t*(t*t-1)==N)
            assert not actual or crt
            w.writerow((n,dim,len(kept).bit_length()-1,len(kept),size,crt,actual))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('prior',type=Path)
    ap.add_argument('output',type=Path)
    a=ap.parse_args()
    run(a.prior,a.output)
