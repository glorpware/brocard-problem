"""Exact diagnostics for cosine packing and its abstract sign-model barrier.

No numerical test proves an asymptotic theorem. The actual cosine equality
and the probabilistic existence proof are in the accompanying manuscript.
The step functions below independently test the underlying integral identities.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, isqrt, prod
from random import Random
import json


def require(condition):
    if not condition:
        raise ValueError("exact diagnostic failed")


def profiles(c):
    edges = [c * Q(i, 2) for i in range(-2, 3)]
    for coeff in product(range(3), repeat=4):
        if any(coeff):
            yield [(a, b, Q(v)) for a, b, v in zip(edges, edges[1:], coeff)]


def area_by_rectangles(c, f):
    # Second primitive of |t|, used on each rectangle.
    mass = sum((b - a) * v for a, b, v in f)
    distance = Q(0)
    for a, b, v in f:
        for d, e, w in f:
            distance += v * w * (abs(b-d)**3 - abs(a-d)**3
                                 - abs(b-e)**3 + abs(a-e)**3) / 6
    return c * mass**2 - distance


def area_by_cdf(c, f):
    mass = sum((b - a) * v for a, b, v in f)
    F = Q(0)
    integral = Q(0)
    for a, b, v in f:
        h = b - a
        integral += F*(mass-F)*h + v*(mass-2*F)*h*h/2 - v*v*h**3/3
        F += h*v
    require(F == mass)
    return c * mass**2 - 2*integral


def kernel(c, f, z):
    R = sum(v*w*max(Q(0), min(b, e-z)-max(a, d-z))
            for a, b, v in f for d, e, w in f)
    return (c-abs(z))*R


def square_energy(c, f, xs, ws):
    # Integrate the square of the cut-sign convolution independently of
    # the overlap formula. Between shift breakpoints the inner integral
    # is affine; midpoint integration is exact.
    edges = sorted({x-z for x in xs for a,b,v in f for z in (a,b)})
    total = Q(0)
    for lo, hi in zip(edges, edges[1:]):
        shift = (lo+hi)/2
        us = [x-shift for x in xs]
        amps = [w*sum(v for a,b,v in f if a <= u < b)
                for u,w in zip(us,ws)]
        cuts = sorted({-c,c} | {u for u in us if -c < u < c})
        inner = Q(0)
        for a,b in zip(cuts,cuts[1:]):
            mid = (a+b)/2
            val = sum(v*(1 if u >= mid else -1) for u,v in zip(us,amps))
            inner += (b-a)*val**2
        total += (hi-lo)*inner/2
    return total


def integral_checks():
    areas = energies = periodized = negative = 0
    for c in (Q(1), Q(3,2)):
        for index, f in enumerate(profiles(c)):
            area = area_by_rectangles(c,f)
            require(area == area_by_cdf(c,f))
            norm = sum((b-a)*v*v for a,b,v in f)
            require(area >= 0 and area*Q(22,7)**2 <= 8*c*c*norm)
            areas += 1
            if index % 4 != 0:
                continue
            for xs in combinations(tuple(c*Q(i,2) for i in (-2,-1,0,2,3)),3):
                for ws in ((1,1,1),(1,-2,1)):
                    direct = sum(a*b*kernel(c,f,x-y)
                                 for x,a in zip(xs,ws) for y,b in zip(xs,ws))
                    require(direct == square_energy(c,f,xs,ws) >= 0)
                    energies += 1
                    negative += int(any(kernel(c,f,x-y)<0 for x in xs for y in xs))
                    period = xs[-1]-xs[0]+2*c
                    via_period = sum(a*b*kernel(c,f,x-y+k*period)
                                     for x,a in zip(xs,ws) for y,b in zip(xs,ws)
                                     for k in (-1,0,1))
                    require(via_period == direct and period*direct >= area*sum(ws)**2)
                    periodized += 1
    require(negative > 0)
    return dict(area_checks=areas, signed_energy_checks=energies,
                periodization_checks=periodized, negative_lobe_cases=negative)


def primes_up_to(n):
    sieve = [True]*(n+1)
    sieve[0] = sieve[1] = False
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            for j in range(p*p,n+1,p):
                sieve[j] = False
    return [p for p in range(2,n+1) if sieve[p]]


def blocks(n, primes):
    result = {}
    for p in primes:
        if p > n:
            break
        m,e = n,0
        while m:
            m //= p
            e += m
        result[p] = p**(e-(2 if p == 2 else 0))
    require(prod(result.values()) == factorial(n)//4)
    return result


def make_cluster(t, k, primes, rng):
    q = blocks(t,primes)
    loads = [1]*(k-1)
    labels = {}
    for p in sorted((p for p in q if p != 2), key=q.get, reverse=True):
        j = min(range(k-1), key=loads.__getitem__)
        loads[j] *= q[p]
        labels[p] = j+1
    require(prod(loads) == prod(v for p,v in q.items() if p != 2))
    # Common column flips preserve each within-cluster correlation.
    flip = {p:rng.choice((-1,1)) for p in primes if p != 2}
    return [(t+r, {p: (1 if p==2 else flip[p]*(-1)**((r & labels.get(p,0)).bit_count()%2))
                   for p in primes if p<=t+r}) for r in range(k)]


def check_model(rows, block_map, k):
    within = cross = 0
    for (i,s),(j,t) in combinations(rows,2):
        require(i < j and s[2] == t[2] == 1)
        small,big = block_map[i],block_map[j]
        same = prod(q for p,q in small.items() if s[p]==t[p])
        # Independent exact log-free correlation checks.
        require(same**2 <= 16*prod(big.values()))
        if (j-i) < k:
            require(same**2 <= prod(small.values()))
            within += 1
        else:
            cross += 1
    return within,cross


def model_checks():
    # Modest examples of the *abstract* model, not Brown solutions and not
    # an attempt to evaluate the asymptotic construction's onset.
    shells = []
    all_rows = []
    block_map = {}
    total_within = total_cross = 0
    for n in (64,256,1024,4096):
        k = 4
        primes = primes_up_to(2*n)
        starts = [n, n + 3*n//4]
        for t in starts:
            for i in range(t,t+k):
                block_map[i] = blocks(i,primes)
        rng = Random(n)
        for attempt in range(1,1001):
            rows = [r for t in starts for r in make_cluster(t,k,primes,rng)]
            try:
                within,cross = check_model(rows,block_map,k)
            except ValueError:
                continue
            break
        else:
            raise ValueError("no small model found")
        all_rows.extend(rows)
        total_within += within
        total_cross += cross
        shells.append(dict(anchor=n, clusters=len(starts), rows=len(rows), attempts=attempt,
                           within=within, cross=cross))
    within,cross = check_model(all_rows,block_map,4)
    require(within == total_within and cross >= total_cross)
    return dict(shells=shells, within_pairs=within,
                cross_shell_pairs=cross-total_cross, within_shell_cross_pairs=total_cross,
                total_pairs=within+cross)


if __name__ == '__main__':
    print(json.dumps(dict(integrals=integral_checks(), model=model_checks()), sort_keys=True))
