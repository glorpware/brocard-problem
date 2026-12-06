"""Finite certificates for recognition of signed square residues modulo n!."""
from array import array
from math import isqrt
from pathlib import Path
import csv

def witnesses(lower, upper, radius=None):
    # Search all A with |A| <= upper². Each row uses an actual divisor of lower!.
    # The powers used can be capped: a rejection modulo any divisor is conclusive.
    radius=upper*upper if radius is None else radius
    largest_root=isqrt(radius)
    alive=array('i',range(-radius,radius+1))
    rows=[]
    for q in range(2,lower+1):
        if any(q%j==0 for j in range(2,isqrt(q)+1)):
            continue
        power,k,exponent=1,lower,0
        while k:
            k//=q
            exponent+=k
        for _ in range(exponent):
            if power*q>65536:
                break
            power*=q
        squares=bytearray(power)
        for i in range(power):
            squares[i*i%power]=1
        before=len(alive)
        alive=array('i',(a for a in alive if squares[a%power]))
        if len(alive)<before:
            rows.append((q,power,before-len(alive)))
        if len(alive)==largest_root+1:
            break
    good=list(alive)==[t*t for t in range(largest_root+1)]
    return good,rows

def chain(lo,hi):
    good,rows=witnesses(lo,hi)
    if not good:
        assert lo<hi, (lo,hi)
        mid=(lo+hi)//2
        return chain(lo,mid)+chain(mid+1,hi)
    return [(lo,hi,rows)]

if __name__=='__main__':
    intervals=[]
    for low,high in [(6,7),(8,15),(16,31),(32,63),(64,127),(128,2047)]:
        intervals.extend(chain(low,high))
    assert intervals[0][0]==6 and intervals[-1][1]==2047
    assert all(u+1==l for (_,u,_),(l,_,_) in zip(intervals,intervals[1:]))
    print('Certified intervals:',[(l,u) for l,u,_ in intervals])
    with Path(__file__).with_name('local_witnesses.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('min_index','max_index','prime','modulus','offsets_eliminated'))
        for lo,hi,rows in intervals:
            w.writerows((lo,hi,*r) for r in rows)
