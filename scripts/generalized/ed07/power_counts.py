"""Exact counts of integers representable as m^k, with |m|>=2 in a signed interval."""
import argparse
import csv
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path


def floor_root(x, k):
    if x < 0 or k < 1:
        raise ValueError('Supply a nonnegative radicand and a positive exponent.')
    if k==1 or x<2:
        return x
    if k==2:
        return isqrt(x)
    upper=1<<((x.bit_length()+k-1)//k)
    lower=upper//2
    while upper-lower>1:
        mid=(upper+lower)//2
        if mid**k<=x:
            lower=mid
        else:
            upper=mid
    return lower


def moebius(limit):
    mu=[1]*(limit+1)
    primes=[True]*(limit+1)
    for p in range(2,limit+1):
        if primes[p]:
            for j in range(p,limit+1,p):
                mu[j]=-mu[j]
                primes[j]=False
            for j in range(p*p,limit+1,p*p):
                mu[j]=0
    return mu


def prefix(y, min_exponent=2, negative=False):
    """Count magnitudes 2..y whose chosen sign is a power of an admissible exponent."""
    if min_exponent not in [2,3]:
        raise ValueError('Supported minimum exponents are 2 and 3.')
    if y<2:
        return 0
    limit=y.bit_length()-1
    mu=moebius(limit)
    total=0
    for d in range(2,limit+1):
        if negative and d%2==0:
            continue
        weight=-mu[d]
        if min_exponent==3 and not negative and d%2==0:
            weight-=mu[d//2]
        if weight:
            total+=weight*(floor_root(y,d)-1)
    return total


def interval(lo,hi,min_exponent):
    if hi<lo:
        raise ValueError('The lower endpoint exceeds the upper endpoint.')
    positive=prefix(hi,min_exponent)-prefix(max(1,lo-1),min_exponent)
    negative=prefix(-lo,min_exponent,True)-prefix(max(1,-hi-1),min_exponent,True)
    return positive+negative


def record(n,lo,hi,k):
    f=factorial(n)
    count=interval(f+lo,f+hi,k)
    return [n,lo,hi,k,count,hi-lo+1,str(Fraction(count,hi-lo+1))]


def check():
    bound=120000
    for k0 in [2,3]:
        pos=set()
        neg=set()
        for m in range(2,isqrt(bound)+1):
            k=k0
            while (v:=m**k)<=bound:
                pos.add(v)
                if k%2:
                    neg.add(-v)
                k+=1
        powers=pos|neg
        checks=[(-bound,bound),(64,64),(-64,-64),(-1024,17),(-1,1),(2,5),(9,8+bound//3)]
        checks.extend((a,min(bound,a+103)) for a in range(-10000,10000,193))
        for lo,hi in checks:
            assert interval(lo,hi,k0)==sum(lo<=x<=hi for x in powers),(lo,hi,k0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('parameters',type=int,nargs='*',metavar='N_OR_SHIFT')
    parser.add_argument('--minimum',type=int,choices=[2,3],default=2)
    args=parser.parse_args()
    if args.parameters:
        if len(args.parameters)!=3 or args.parameters[0]<0:
            parser.error('Supply n>=0, lowest shift, highest shift, in that order.')
        values=record(*args.parameters,args.minimum)
        print(f'Successful shifts: {values[4]} out of {values[5]}; exact probability {values[6]}.')
        return
    check()
    path=Path(__file__).with_name('interval_counts.csv')
    with path.open('w',newline='') as out:
        table=csv.writer(out)
        table.writerow(['n','min_shift','max_shift','min_exponent','distinct_shifts','total_shifts','probability'])
        for n in [0,1,2,3,4,5,6,7,8,9,10,12,15,20,30,50,100]:
            f=factorial(n)
            for lo,hi in [(0,f-1),(-n*n,n*n)]:
                for k in [2,3]:
                    table.writerow(record(n,lo,hi,k))
    print('Signed interval counts independently checked against explicit distinct powers.')


if __name__=='__main__':
    main()
