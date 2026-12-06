"""All positive-shift repeated powers, with arbitrary bases supported on primes <= B."""
import argparse
import csv
from functools import reduce
from math import factorial, gcd, isqrt, prod
from pathlib import Path


def primes(n):
    return [p for p in range(2, n+1) if all(p % t for t in range(2, isqrt(p)+1))]


def vp(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def collect(bound):
    support = primes(bound)
    B = support[-1]
    q = next(t for t in primes(2*B) if t > B)
    coarse = 4*B*q
    # Beyond this point even the massive coarse upper bound for R is too small.
    f = rough = 1
    n = 0
    while rough < (coarse+B)**B:
        n += 1
        f *= n
        leftover = n
        for r in support:
            while leftover % r == 0:
                leftover //= r
        rough *= leftover
    finite_stop = min(n,coarse)
    hits = []
    f = 1
    for n in range(1,finite_stop):
        f *= n
        fvals = [vp(f,r) for r in support]
        R = 1
        for gap in range(1,B):
            R *= n+gap
            if not any((R-1) % q == 0 for q in support if q > gap):
                continue
            D = f * (R-1)
            factors = []
            for r,u in zip(support,fvals):
                t = u + vp(R-1,r)
                if t:
                    factors.append((r,t,r**t))
            full = prod(a for r,t,a in factors)
            if full <= f:
                continue
            # X must contain either a whole primary factor, or none.
            # Every choice of its support is enumerated with a size prune.
            def visit(j, x, chosen):
                if x <= f:
                    return
                if j < len(factors):
                    r,t,a = factors[j]
                    visit(j+1,x,chosen+[(r,t)])
                    visit(j+1,x//a,chosen)
                    return
                g = reduce(gcd,(t for _,t in chosen))
                c = prod(r**(t//g) for r,t in chosen)
                ratio = D//x + 1
                delta = vp(ratio,c)
                if c**delta != ratio:
                    return
                for h in range(1,gcd(g,delta)+1):
                    if g % h == 0 and delta % h == 0:
                        b,i,jj = c**h,g//h,(g+delta)//h
                        assert b**i == f + (x-f) and b**jj == f*R + (x-f)
                        hits.append((b,x-f,n,n+gap,i,jj))
            visit(0,full,[])
    return sorted(hits), finite_stop, coarse


def direct_base_check(b, stop):
    target = {}
    f = 1
    results = []
    # With 1<=n<stop and gap<b, b^i divides m!-n!, so (stop+b)! bounds every first power.
    # At a second index, p < (stop+b)! and m! <= (stop+b)!, bounding its power as well.
    max_power = 2*factorial(stop+b)
    powers=[]
    z=b
    while z <= max_power:
        powers.append(z)
        z *= b
    for n in range(1,stop+b):
        f *= n
        for i,z in enumerate(powers,1):
            if z <= f:
                continue
            shift=z-f
            for old_n,old_i in target.get(shift,[]):
                if old_n < stop:
                    results.append((b,shift,old_n,n,old_i,i))
            if n < stop:
                target.setdefault(shift,[]).append((n,i))
    return sorted(results)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--smooth',type=int,default=100)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    if not 2<=args.smooth<=100:
        parser.error('choose a prime bound in [2,100]')
    hits,stop,coarse=collect(args.smooth)
    if args.smooth>=7:
        for b in range(2,11):
            local_stop=collect(max(q for q in primes(b) if b%q==0))[1]
            expected=[r for r in hits if r[0]==b]
            assert expected==direct_base_check(b,local_stop),(b,expected)
    if args.smooth==100:
        path=Path(__file__).with_name('smooth_collisions.csv')
        if args.write:
            with path.open('w',newline='') as out:
                writer=csv.writer(out)
                writer.writerow(('base','shift','first_n','second_n','first_exponent','second_exponent'))
                writer.writerows(hits)
        else:
            with path.open(newline='') as fp:
                reader=csv.reader(fp)
                next(reader)
                assert [tuple(map(int,row)) for row in reader]==hits
    print('smoothness bound',args.smooth,'first-index exclusive bounds',stop,coarse,'collisions',len(hits))
    print('maxima b, n, m, exponents:',tuple(max(row[i] for row in hits) for i in (0,2,3,4,5)))
    print('base 2:',[r for r in hits if r[0]==2])
    print('both exponents >=2:', [r for r in hits if r[4]>=2])
    print('both exponents >=3:', [r for r in hits if r[4]>=3])


if __name__=='__main__':
    main()
