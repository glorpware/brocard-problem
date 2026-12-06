"""Recheck the signed near-square profiles, moving square shifts and analytic parameters."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
EDGES = (1, 20000, 29000, 35300, 40700, 45500, 50000)
SPECS = {
    'S': ('square_shift_hits.csv', ('n', 'steps_above_floor_root', 'a', 'positive_m')),
    'D': ('near_square_hits.csv', ('n', 'reciprocal_exponent', 'sign_of_displacement', 'absolute_displacement')),
    'TOTAL': ('checkpoints.csv', ('start', 'end', 'candidate_roots', 'survive_modular_sieve')),
}


def paderates():
    for theta, e, eta, chi in (
        (Q(1,34),Q(7,12),Q(1,10000),Q(3349,3350)),
        (Q(1,50),Q(1,2),Q(1,20),Q(23,26)),
        (Q(1,1000),Q(1,5),Q(1,5),Q(2563,4430)),
    ):
        threshold=e*(1-e)/((3-e)*(4-e))
        assert Q(1,1000) <= theta <= Q(1,20) and theta < threshold
        assert chi == (1+theta*(2-e)*(3-e)/e)/(2-e-2*theta*(3-e)/e)
        assert 1 + chi < 2*(1-eta)


def check_small(data):
    expected = []
    nearby = []
    for n in range(2,401):
        f=factorial(n)
        s=isqrt(f)
        for j in range(1,n+1):
            m=s+j
            a=isqrt(m*m-f)
            if a*a==m*m-f:
                expected.append((n,j,a,m))
        # Direct binary comparison using a tiny root for the very large exponent.
        for sign, m in ((-1,s),(1,s+1)):
            gap=abs(f-m*m)
            for r in (5,20,10000):
                if (gap.bit_length()-1)*r < f.bit_length() and gap**r<=f:
                    nearby.append((n,r,sign,gap))
    assert expected == sorted(r for r in data['S'] if r[0]<=400)
    assert sorted(nearby) == sorted(r for r in data['D'] if r[0]<=400)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--quick',action='store_true',help='check tables and first 400 indices only')
    ap.add_argument('--jobs',type=int,default=4)
    args=ap.parse_args()
    if args.jobs<1: ap.error('jobs must be positive')
    data={}
    for key,(name,columns) in SPECS.items():
        with (HERE/name).open(newline='') as stream:
            rows=csv.reader(stream)
            assert tuple(next(rows))==columns
            data[key]=[tuple(map(int,r)) for r in rows]
    assert len(data['S']) == 33 and max(r[0] for r in data['S']) == 18
    for n,j,a,m in data['S']:
        f=factorial(n)
        assert 1<=j<=n and isqrt(f)+j==m and f+a*a==m*m
    assert all({(n,s) for n,k,s,v in data['D'] if k==r} ==
               {(2,-1),(4,1),(5,1),(7,1)} for r in (5,20,10000))
    assert len(data['D'])==12 and {r[3] for r in data['D']} == {1}
    assert sum(r[2] for r in data['TOTAL'])==1250024999
    assert sum(r[3] for r in data['TOTAL'])==187
    check_small(data)
    paderates()
    if not args.quick:
        with TemporaryDirectory() as tmp:
            exe=Path(tmp)/'scan'
            run(['c++','-O3','-std=c++17',str(HERE/'scan.cpp'),'-lgmpxx','-lgmp','-o',str(exe)],check=True)
            def part(bounds):
                lo,hi=bounds
                return check_output([str(exe),str(lo+1),str(hi)],text=True)
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                pieces=list(pool.map(part,zip(EDGES,EDGES[1:])))
        actual={key:[] for key in SPECS}
        for piece in pieces:
            for row in csv.reader(piece.splitlines()):
                actual[row[0]].append(tuple(map(int,row[1:])))
        for key in actual:
            assert sorted(actual[key])==sorted(data[key]),key
    print('Square-root windows: 33 positive-base hits, last at n=18. Three analytic rate pairs checked.')
    if not args.quick:
        print('Replayed all 1,250,024,999 candidate root pairs through n=50,000.')


if __name__=='__main__':
    main()
