"""Certify finite dilation counts by upper/lower fixed-point interval tests."""
from bisect import bisect_right
from csv import writer
from math import factorial, isqrt, prod
from pathlib import Path

from dilation import calculate, joint_eight_nine, primes_through

SCALE = 1<<104
COUNT = 250000
OUT = Path(__file__).resolve().parent


def interval_ends(n, q, pad):
    f=factorial(n)
    s=isqrt(f*SCALE*SCALE)
    lower=isqrt(((2*f+2-q)*SCALE*SCALE)//2)-s
    upper=isqrt(((2*f+2+q)*SCALE*SCALE)//2)-s
    mod=q*SCALE
    iv=[]
    for r in range(q):
        if (r*r-1)%q:
            continue
        for j in (-1,0,1):
            left=max(0,(r+j*q)*SCALE-upper-pad)
            right=min(mod,(r+j*q)*SCALE-lower+pad)
            if left<right:
                iv.append((left,right))
    ends=[]
    for a,b in sorted(iv):
        if ends and a<=ends[-1]:
            ends[-1]=max(b,ends[-1])
        else:
            ends.extend([a,b])
    return ends


def events(n,q):
    # The computed phase can differ from the true one by <COUNT grid units,
    # and each computed interval endpoint differs by <1 grid unit.
    outer=interval_ends(n,q,COUNT+3)
    inner=interval_ends(n,q,-COUNT-3)
    mod=q*SCALE
    step=isqrt(factorial(n)*SCALE*SCALE)%mod
    value=0
    hits=set()
    for j in range(1,COUNT+1):
        value=(value+step)%mod
        in_outer=bisect_right(outer,value)%2
        in_inner=bisect_right(inner,value)%2
        assert in_outer==in_inner, (n,q,j)
        if in_inner:
            hits.add(j)
    return hits


def main():
    theory=calculate(12)
    with (OUT/'dilation_counts.csv').open('w',newline='') as fp:
        table=writer(fp)
        table.writerow(['model','indices','dilations','hits','limiting_frequency'])
        for model in ['spacing','factorial_primes']:
            by_n={}
            for n in [4,5,6,7,8,9,10,11,12]:
                q=1 if model=='spacing' else 4*prod(primes_through(n))
                by_n[n]=events(n,q)
                f=factorial(n)
                assert (1 in by_n[n])==(isqrt(f+1)**2==f+1)
                if n>=8:
                    table.writerow([model,n,COUNT,len(by_n[n]),f'{theory[n,model]:.12E}'])
            for a,b in [(8,9),(8,10),(9,10),(10,11)]:
                joint=joint_eight_nine(1 if model=='spacing' else 840) if b==9 else theory[a,model]*theory[b,model]
                row=[model,f'{a}&{b}',COUNT,len(by_n[a]&by_n[b]),f'{joint:.12E}']
                table.writerow(row)
                print(*row)


if __name__=='__main__':
    main()
