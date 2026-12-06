"""Exact finite bridge and rational constants for the optimal uniform coefficient."""
from csv import writer
from fractions import Fraction as Q
from math import factorial, isqrt, prod
from pathlib import Path

from local_window import witnesses

def cover(lo,hi):
    radix=(119*hi*hi-1)//100
    good,rows=witnesses(lo,hi,radius=radix)
    if good:
        return [(lo,hi,radix,rows)]
    assert lo<hi, (lo,hi)
    mid=(lo+hi)//2
    return cover(lo,mid)+cover(mid+1,hi)

def check_constants():
    primes=[p for p in range(2,1001) if all(p%j for j in range(2,isqrt(p)+1))]
    small=[p for p in primes if p<=17]
    density=prod(1-Q(1,p*p) for p in small)-sum(Q(1,p*p) for p in primes if p>17)-Q(1,1000)
    boundary=2*prod(1+Q(1,p) for p in small)
    assert density>Q(6019,10000)
    assert boundary<Q(6824,1000)
    assert Q(6019,10000)-(Q(6824,1000)+4)/2048 > Q(119,200)
    assert 100*2**45>119*46**4 and 2*46**4>47**4
    assert (130109**2+119)%factorial(10)==0

if __name__=='__main__':
    check_constants()
    intervals=[]
    for lo,hi in [(6,7),(8,15),(16,31),(32,63),(64,127),(128,2047)]:
        intervals.extend(cover(lo,hi))
    assert intervals[0][0]==6 and intervals[-1][1]==2047
    assert all(a[1]+1==b[0] for a,b in zip(intervals,intervals[1:]))
    print('All strict 119/100 windows verified:', [(lo,hi) for lo,hi,_,_ in intervals])
    print('Equality witness: 130109^2 = -119 +', (130109**2+119)//factorial(10), '* 10!')
    with Path(__file__).with_name('sharp_witnesses.csv').open('w',newline='') as f:
        out=writer(f)
        out.writerow(('min_index','max_index','max_abs_offset','prime','modulus','offsets_eliminated'))
        for lo,hi,radix,rows in intervals:
            out.writerows((lo,hi,radix,*r) for r in rows)
