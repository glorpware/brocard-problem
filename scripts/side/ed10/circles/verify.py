"""Exact lattice-point checks and moment data for the two factorial sampling models."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as Q
from math import factorial, gcd, isqrt, lgamma, log, pi
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'divisors'))
from spectrum import sieve, valuations


def check_circle(n, primes):
    f = factorial(n)
    exp = valuations(n,primes)
    expected = {1:4}
    for p,e in exp.items():
        if p%4 != 1:
            continue
        expected = {c*p**j:w*(2 if j else 1)
                    for c,w in expected.items() for j in range(e+1)}
    observed = Counter()
    for x in range(f+1):
        y = isqrt(f*f-x*x)
        if x*x+y*y == f*f:
            observed[f//gcd(x,y)] += (2 if x else 1)*(2 if y else 1)
    assert dict(observed) == expected
    return sum(expected.values())


def rows():
    primes = sieve(100000)
    for n in (20,50,100,500,1000,10000,100000):
        ex = valuations(n,primes)
        log_h = lgamma(n+1)-log(4)
        gcd_mean = sum(log(p)*(e*e//4)/(e+1) for p,e in ex.items())
        mu = var = 0.
        point_count = 4
        for p,e in ex.items():
            if p%4 != 1:
                continue
            ej = Q(e*(e+1),2*e+1)
            mu += float(ej)*log(p)
            var += float(Q(e*(e+1),3) - ej**2)*log(p)**2
            point_count *= 2*e+1
        yield dict(n=n,center_correction=f'{(log_h/4-gcd_mean)/n:.8f}',
                   log_primitive_mean_over_log_factorial=f'{mu/lgamma(n+1):.8f}',
                   primitive_log_variance_over_n_squared=f'{var/(n*n):.8f}',
                   lattice_points_bit_length=point_count.bit_length())


def main(write=False):
    primes = sieve(20)
    totals = [check_circle(n, primes) for n in range(4,11)]
    assert totals == [4,12,12,12,12,12,20]
    for e in range(1,101):
        assert sum(min(j,e-j) for j in range(e+1)) == e*e//4
        assert sum(abs(j) for j in range(-e,e+1)) == e*(e+1)
    data = list(rows())
    file = ROOT/'moments.csv'
    if write:
        with file.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    with file.open(newline='') as f:
        assert list(csv.DictReader(f)) == [{k:str(v) for k,v in r.items()} for r in data]
    print('Integer-point denominator distributions checked through 10!; seven moment rows.')
    print('Limit of scaled center correction:', (log(2)+pi*pi/8-1)/4)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    main(parser.parse_args().write)
