"""Certificates for near-power neighbors; only integer arithmetic affects decisions."""
import argparse
import csv
from math import gcd, isqrt
from pathlib import Path

DEGREES=(3,5,7,11,13)
CAP=30
SMALL=5000
DEFAULT_BITS=256

def coefficients(q):
    return {c for c in range(1,CAP+1) if c!=2 and
            not any(c%(j**q)==0 for j in range(2,CAP+1) if j**q<=c)}

def trial_prime(p):
    return p>=2 and (p==2 or p%2 and all(p%j for j in range(3,isqrt(p)+1,2)))

def candidates(a,b,q):
    if a<2**25:
        p=a-(a-1)%(2*q)
        while 2*p>b:
            if trial_prime(p):
                yield p,0
            p-=2*q
        return
    m=(a.bit_length()+1)//2
    two=1<<m
    k=(a-1)//two
    k-= (k-q)%(2*q)
    while k>0 and 2*(k*two+1)>b:
        p=k*two+1
        if all(p%j for j in (3,5,7,11,13,17,19,23,29,31,37,41)) and pow(2,p-1,p)==1:
            for w in range(3,128):
                if pow(w,(p-1)//2,p)==p-1:
                    yield p,w
                    break
        k-=2*q

def generate(path,bits):
    a=SMALL+1
    all_pairs={(q,c) for q in DEGREES for c in coefficients(q)}
    count=rows=0
    with path.open('w',newline='') as h:
        w=csv.writer(h)
        w.writerow(['n_min','n_max','prime','proth_base','new_targets'])
        while a<=1<<bits:
            b=min(3*a//2,1<<bits)
            left=set(all_pairs)
            for q in DEGREES:
                if not any(t[0]==q for t in left):continue
                for p,base in candidates(a,b,q):
                    hit={(d,c) for d,c in left if (p-1)%d==0 and
                         pow(2*pow(c,-1,p)%p,(p-1)//d,p)!=1}
                    if hit:
                        w.writerow([a,b,p,base,len(hit)])
                        left-=hit
                        rows+=1
                    if not any(t[0]==q for t in left):break
            assert not left,(a,b,left)
            count+=1
            a=b+1
    print(f'{len(all_pairs)} degree/coefficient pairs, {count} windows, {rows} prime certificates')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('output',type=Path)
    ap.add_argument('--bits',type=int,default=DEFAULT_BITS)
    args=ap.parse_args();generate(args.output,args.bits)
