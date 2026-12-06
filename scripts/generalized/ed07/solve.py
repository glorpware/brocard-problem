"""Solve n!+A=m^k for a prescribed shift, n>=0, k>=2 and |m|>=2."""
import argparse
import json
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent/'counts'))
from power_counts import floor_root


def primes(n):
    if n<2:
        return []
    marks=bytearray([1])*(n+1)
    marks[:2]=bytes(2)
    for q in range(2,isqrt(n)+1):
        if marks[q]:
            marks[q*q::q]=bytes((n-q*q)//q+1)
    return [i for i in range(2,n+1) if marks[i]]


def exponent_cap(value):
    """Any exponent divides each nonzero valuation seen in the trial division."""
    rest=value
    cap=0
    for r in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        if rest%r==0:
            e=0
            while rest%r==0:
                e+=1
                rest//=r
            cap=gcd(cap,e)
            if cap==1:
                break
    return cap


def positive_factor(value):
    """Represent value>=2 by its primitive positive base and maximal exponent."""
    cap=exponent_cap(value)
    exponent=1
    base=value
    for r in primes(cap or value.bit_length()-1):
        if r>base.bit_length()-1:
            break
        if cap and cap%r:
            continue
        while True:
            candidate=floor_root(base,r)
            if candidate**r!=base:
                break
            exponent*=r
            base=candidate
            if cap and cap%(exponent*r):
                break
    return base,exponent


def solve(a, square_test_to=None):
    if square_test_to is not None and square_test_to<0:
        raise ValueError('The optional square-search ceiling must be nonnegative.')
    if a==0:
        return dict(shift=0,higher_index_cap=None,square_status='complete',solutions=[])
    higher_cap=2*abs(a)-1
    unresolved=a>0 and isqrt(a)**2==a
    if unresolved:
        square_cap=max(7,higher_cap) if square_test_to is None else square_test_to
    elif a<0:
        square_cap=max(5,isqrt(9*abs(a)//11))
    else:
        square_cap=max(5,isqrt(a//5))
    f=1
    rows=[]
    for n in range(max(higher_cap,square_cap)+1):
        if n:
            f*=n
        value=f+a
        if abs(value)<2:
            continue
        if n<=square_cap and value>0:
            m=isqrt(value)
            if m*m==value:
                rows.extend([[n,-m,2],[n,m,2]])
        if n<=higher_cap:
            b,e=positive_factor(abs(value))
            for k in range(3,e+1):
                if e%k or (value<0 and k%2==0):
                    continue
                mag=b**(e//k)
                if value<0 or k%2==0:
                    rows.append([n,-mag,k])
                if value>0:
                    rows.append([n,mag,k])
    return dict(shift=a,higher_index_cap=higher_cap,square_index_tested_through=square_cap,
                square_status='bounded search only' if unresolved else 'complete',
                solutions=sorted(rows,key=lambda row:(row[0],row[2],row[1])))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('shift',type=int)
    parser.add_argument('--squares-through',type=int,help='optional index ceiling for a positive square shift')
    args=parser.parse_args()
    try:
        result=solve(args.shift,args.squares_through)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result))


if __name__=='__main__':
    main()
