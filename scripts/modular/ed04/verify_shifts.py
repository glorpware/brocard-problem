"""Independent packed-bit verification of all first-witness counts and locations."""
import argparse
import csv
from math import isqrt
from pathlib import Path


def residues_mask(p, sign, limit):
    # Euler's criterion (zero is representable). The C++ generator instead
    # enumerates squares. Bit r means the signed distance r is obstructed.
    valid = [pow((sign*r-1)%p,(p-1)//2,p)==p-1 and
             pow((sign*r+1)%p,(p-1)//2,p)==p-1 for r in range(p)]
    period = bytes(sum(valid[(8*j+k)%p] << k for k in range(8)) for j in range(p))
    size = (limit+8)//8
    return int.from_bytes((period*(size//p+1))[:size],'little')


def verify(path, bound):
    with path.open(newline='') as f:
        table={(r['signed_direction'],int(r['least_obstructing_prime'])):
               tuple(int(r[key]) for key in ('count','first_distance','last_distance'))
               for r in csv.DictReader(f)}
    for sign in (-1,1):
        name='-' if sign==-1 else '+'
        left=(1 << (bound+1))-4
        stop=max(p for s,p in table if s==name)
        for p in range(3,stop+1,2):
            if any(p%j==0 for j in range(3,isqrt(p)+1,2)):
                continue
            rejected=left & residues_mask(p,sign,bound)
            if rejected:
                first=(rejected & -rejected).bit_length()-1
                assert table.pop((name,p))==(rejected.bit_count(),first,rejected.bit_length()-1)
                left ^= rejected
        if sign<0:
            assert left==0
        else:
            known={u*u+d for u in range(1,isqrt(bound+1)+1) for d in (-1,1)
                   if 2<=u*u+d<=bound}
            assert len(known)==left.bit_count()
            # Read one byte at each expected index without shifting a huge integer per test.
            packed=left.to_bytes((bound+8)//8,'little')
            assert all((packed[s//8]>>(s%8))&1 for s in known)
            assert table.pop((name,0))==(len(known),min(known),max(known))
    assert not table
    print(f'Independently verified every signed distance 2..{bound:,} and all first-witness counts.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('table',type=Path,nargs='?',default=Path(__file__).with_name('shift_histogram.csv'))
    parser.add_argument('--through',type=int,default=100000000)
    a=parser.parse_args()
    verify(a.table,a.through)
